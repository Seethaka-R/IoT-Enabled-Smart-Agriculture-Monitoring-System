from __future__ import annotations

from dataclasses import asdict, dataclass
from datetime import datetime, timezone

from python_simulation.config import THRESHOLDS
from python_simulation.controllers.irrigation_controller import IrrigationDecision
from python_simulation.sensors.sensor_simulator import SensorSnapshot


@dataclass(frozen=True)
class Alert:
    timestamp: str
    severity: str
    code: str
    message: str

    def as_dict(self) -> dict[str, str]:
        return asdict(self)


class AlertManager:
    def __init__(self) -> None:
        self.history: list[Alert] = []
        self.active_alerts: list[Alert] = []

    def evaluate(self, snapshot: SensorSnapshot, decision: IrrigationDecision) -> list[Alert]:
        timestamp = datetime.now(timezone.utc).isoformat(timespec="seconds")
        alerts: list[Alert] = []

        if snapshot.soil_moisture_percent <= THRESHOLDS.soil_moisture_critical_percent:
            alerts.append(Alert(timestamp, "CRITICAL", "SOIL_CRITICAL", "Soil moisture is critically low"))
        elif snapshot.soil_moisture_percent <= THRESHOLDS.soil_moisture_dry_percent:
            alerts.append(Alert(timestamp, "WARNING", "SOIL_DRY", "Soil moisture is below irrigation threshold"))

        if snapshot.water_level_percent <= THRESHOLDS.water_level_low_percent:
            alerts.append(Alert(timestamp, "CRITICAL", "LOW_WATER", "Water tank level is too low for safe pumping"))

        if snapshot.temperature_c >= THRESHOLDS.temperature_high_c:
            alerts.append(Alert(timestamp, "WARNING", "HIGH_TEMP", "Temperature is above crop comfort threshold"))
        elif snapshot.temperature_c <= THRESHOLDS.temperature_low_c:
            alerts.append(Alert(timestamp, "WARNING", "LOW_TEMP", "Temperature is below crop comfort threshold"))

        if snapshot.humidity_percent <= THRESHOLDS.humidity_low_percent:
            alerts.append(Alert(timestamp, "WARNING", "LOW_HUMIDITY", "Humidity is below configured threshold"))
        elif snapshot.humidity_percent >= THRESHOLDS.humidity_high_percent:
            alerts.append(Alert(timestamp, "INFO", "HIGH_HUMIDITY", "Humidity is above configured threshold"))

        if snapshot.light_lux <= THRESHOLDS.light_low_lux:
            alerts.append(Alert(timestamp, "INFO", "LOW_LIGHT", "Low light condition detected"))

        if decision.action == "SAFETY_STOP":
            alerts.append(Alert(timestamp, "CRITICAL", "PUMP_SAFETY_STOP", decision.reason))

        self.active_alerts = alerts
        self.history.extend(alerts)
        return alerts

    @staticmethod
    def summarize(alerts: list[Alert]) -> str:
        return "; ".join(f"{alert.severity}:{alert.code}:{alert.message}" for alert in alerts)

