from __future__ import annotations

from dataclasses import asdict, dataclass
from datetime import datetime, timezone
import math
import random

from python_simulation.config import MONITORING, PUMP


def _clamp(value: float, minimum: float, maximum: float) -> float:
    return max(minimum, min(maximum, value))


@dataclass(frozen=True)
class SensorSnapshot:
    timestamp: str
    soil_moisture_percent: float
    temperature_c: float
    humidity_percent: float
    light_lux: float
    water_level_percent: float

    def as_dict(self) -> dict[str, float | str]:
        return asdict(self)


class SmartFarmSensorSimulator:
    """Stateful sensor simulator with slow environmental drift and pump feedback."""

    def __init__(self, seed: int | None = MONITORING.simulation_seed) -> None:
        self.random = random.Random(seed)
        self.cycle = 0
        self.soil_moisture = self.random.uniform(42.0, 55.0)
        self.temperature = self.random.uniform(24.0, 29.0)
        self.humidity = self.random.uniform(48.0, 65.0)
        self.water_level = self.random.uniform(72.0, 95.0)

    def read_sensors(self, pump_on: bool = False) -> SensorSnapshot:
        self.cycle += 1
        light_lux = self._simulate_light()
        heat_factor = _clamp((light_lux - 250.0) / 750.0, 0.0, 1.0)

        if pump_on:
            self.soil_moisture += self.random.uniform(1.8, PUMP.watering_boost_per_cycle)
            self.water_level -= self.random.uniform(0.35, PUMP.water_usage_per_cycle)
        else:
            dry_down = self.random.uniform(0.12, 0.48) + (heat_factor * 0.38)
            self.soil_moisture -= dry_down
            self.water_level -= self.random.uniform(0.01, 0.05)

        day_wave = math.sin(self.cycle / 20.0)
        self.temperature += (heat_factor * 0.45) + (day_wave * 0.08) + self.random.uniform(-0.35, 0.25)
        self.humidity += ((50.0 - self.temperature) * 0.015) - (heat_factor * 0.25) + self.random.uniform(-0.6, 0.6)

        self.soil_moisture = _clamp(self.soil_moisture, 5.0, 100.0)
        self.temperature = _clamp(self.temperature, 8.0, 45.0)
        self.humidity = _clamp(self.humidity, 18.0, 98.0)
        self.water_level = _clamp(self.water_level, 0.0, 100.0)

        return SensorSnapshot(
            timestamp=datetime.now(timezone.utc).isoformat(timespec="seconds"),
            soil_moisture_percent=round(self.soil_moisture + self.random.uniform(-0.6, 0.6), 2),
            temperature_c=round(self.temperature + self.random.uniform(-0.2, 0.2), 2),
            humidity_percent=round(self.humidity + self.random.uniform(-0.5, 0.5), 2),
            light_lux=round(light_lux, 2),
            water_level_percent=round(self.water_level + self.random.uniform(-0.25, 0.25), 2),
        )

    def _simulate_light(self) -> float:
        normalized_daylight = (math.sin((self.cycle / 28.0) - 1.4) + 1.0) / 2.0
        cloud_cover = self.random.uniform(0.72, 1.0)
        return _clamp((normalized_daylight * 950.0 * cloud_cover) + self.random.uniform(8.0, 45.0), 0.0, 1000.0)

