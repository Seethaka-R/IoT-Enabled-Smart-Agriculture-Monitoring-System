from __future__ import annotations

import csv
from pathlib import Path
from typing import Iterable

from python_simulation.alerts.alert_manager import Alert, AlertManager
from python_simulation.config import LOGGING, ensure_project_directories
from python_simulation.controllers.irrigation_controller import IrrigationDecision
from python_simulation.sensors.sensor_simulator import SensorSnapshot


class DataLogger:
    FIELDNAMES = [
        "timestamp",
        "soil_moisture_percent",
        "temperature_c",
        "humidity_percent",
        "light_lux",
        "water_level_percent",
        "pump_on",
        "pump_action",
        "decision_reason",
        "runtime_seconds",
        "cooldown_remaining_seconds",
        "alert_count",
        "alerts",
    ]

    def __init__(self, csv_path: Path = LOGGING.csv_path) -> None:
        ensure_project_directories()
        self.csv_path = Path(csv_path)
        self.csv_path.parent.mkdir(parents=True, exist_ok=True)
        self._ensure_header()

    def append(self, snapshot: SensorSnapshot, decision: IrrigationDecision, alerts: Iterable[Alert]) -> None:
        alert_list = list(alerts)
        row = {
            **snapshot.as_dict(),
            "pump_on": int(decision.pump_on),
            "pump_action": decision.action,
            "decision_reason": decision.reason,
            "runtime_seconds": decision.runtime_seconds,
            "cooldown_remaining_seconds": decision.cooldown_remaining_seconds,
            "alert_count": len(alert_list),
            "alerts": AlertManager.summarize(alert_list),
        }

        with self.csv_path.open("a", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=self.FIELDNAMES)
            writer.writerow(row)

    def read_recent(self, limit: int = 100) -> list[dict[str, str]]:
        if not self.csv_path.exists():
            return []

        with self.csv_path.open("r", newline="", encoding="utf-8") as file:
            rows = list(csv.DictReader(file))
        return rows[-limit:]

    def _ensure_header(self) -> None:
        if self.csv_path.exists() and self.csv_path.stat().st_size > 0:
            return
        with self.csv_path.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=self.FIELDNAMES)
            writer.writeheader()

