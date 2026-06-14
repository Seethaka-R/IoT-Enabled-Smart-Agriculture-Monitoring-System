from __future__ import annotations

from dataclasses import asdict, dataclass
from datetime import datetime, timezone

from python_simulation.config import PUMP, THRESHOLDS
from python_simulation.sensors.sensor_simulator import SensorSnapshot


@dataclass(frozen=True)
class IrrigationDecision:
    pump_on: bool
    action: str
    reason: str
    should_irrigate: bool
    runtime_seconds: float
    cooldown_remaining_seconds: float

    def as_dict(self) -> dict[str, bool | float | str]:
        return asdict(self)


class IrrigationController:
    def __init__(self) -> None:
        self._pump_on = False
        self._pump_started_at: datetime | None = None
        self._last_stopped_at: datetime | None = None

    @property
    def is_pump_on(self) -> bool:
        return self._pump_on

    def evaluate(self, snapshot: SensorSnapshot, now: datetime | None = None) -> IrrigationDecision:
        now = now or datetime.now(timezone.utc)
        runtime = self._runtime_seconds(now)
        cooldown_remaining = self._cooldown_remaining_seconds(now)

        if snapshot.water_level_percent <= THRESHOLDS.water_level_low_percent:
            return self._stop(now, "SAFETY_STOP", "Water level below safe pump threshold", False)

        if self._pump_on and runtime >= PUMP.max_runtime_seconds:
            return self._stop(now, "STOP", "Maximum pump runtime reached", False)

        if self._pump_on and snapshot.soil_moisture_percent >= THRESHOLDS.soil_moisture_target_percent:
            return self._stop(now, "STOP", "Target soil moisture reached", False)

        if self._pump_on:
            return IrrigationDecision(True, "KEEP_ON", "Irrigation in progress", True, runtime, 0.0)

        needs_water = snapshot.soil_moisture_percent <= THRESHOLDS.soil_moisture_dry_percent
        heat_stress = (
            snapshot.temperature_c >= THRESHOLDS.temperature_high_c
            and snapshot.soil_moisture_percent < THRESHOLDS.soil_moisture_target_percent - 6.0
        )

        if cooldown_remaining > 0:
            return IrrigationDecision(False, "KEEP_OFF", "Pump cooldown active", needs_water, 0.0, cooldown_remaining)

        if needs_water or heat_stress:
            self._pump_on = True
            self._pump_started_at = now
            reason = "Soil moisture below threshold" if needs_water else "Heat stress and soil below target"
            return IrrigationDecision(True, "START", reason, True, 0.0, 0.0)

        return IrrigationDecision(False, "KEEP_OFF", "Sensor values within safe range", False, 0.0, 0.0)

    def _stop(self, now: datetime, action: str, reason: str, should_irrigate: bool) -> IrrigationDecision:
        runtime = self._runtime_seconds(now)
        self._pump_on = False
        self._pump_started_at = None
        self._last_stopped_at = now
        return IrrigationDecision(False, action, reason, should_irrigate, runtime, float(PUMP.min_rest_seconds))

    def _runtime_seconds(self, now: datetime) -> float:
        if not self._pump_on or self._pump_started_at is None:
            return 0.0
        return round((now - self._pump_started_at).total_seconds(), 2)

    def _cooldown_remaining_seconds(self, now: datetime) -> float:
        if self._last_stopped_at is None:
            return 0.0
        elapsed = (now - self._last_stopped_at).total_seconds()
        return round(max(0.0, PUMP.min_rest_seconds - elapsed), 2)

