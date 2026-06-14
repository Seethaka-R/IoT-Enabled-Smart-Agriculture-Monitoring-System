from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys


PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from python_simulation.alerts.alert_manager import AlertManager
from python_simulation.config import MONITORING, ensure_project_directories
from python_simulation.controllers.irrigation_controller import IrrigationController
from python_simulation.logger.data_logger import DataLogger
from python_simulation.sensors.sensor_simulator import SmartFarmSensorSimulator
from python_simulation.utils.time_utils import sleep_with_interrupt


def run_monitoring_loop(iterations: int | None = None, interval: float = MONITORING.interval_seconds) -> None:
    ensure_project_directories()
    simulator = SmartFarmSensorSimulator()
    controller = IrrigationController()
    alert_manager = AlertManager()
    logger = DataLogger()

    completed = 0
    while iterations is None or completed < iterations:
        snapshot = simulator.read_sensors(pump_on=controller.is_pump_on)
        decision = controller.evaluate(snapshot)
        alerts = alert_manager.evaluate(snapshot, decision)
        logger.append(snapshot, decision, alerts)

        print(
            json.dumps(
                {
                    "snapshot": snapshot.as_dict(),
                    "decision": decision.as_dict(),
                    "alerts": [alert.as_dict() for alert in alerts],
                },
                ensure_ascii=True,
            ),
            flush=True,
        )

        completed += 1
        if iterations is None or completed < iterations:
            sleep_with_interrupt(interval)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run the smart agriculture Python simulation.")
    parser.add_argument("--iterations", type=int, default=None, help="Number of monitoring cycles to run.")
    parser.add_argument("--interval", type=float, default=MONITORING.interval_seconds, help="Seconds between cycles.")
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    try:
        run_monitoring_loop(iterations=args.iterations, interval=args.interval)
    except KeyboardInterrupt:
        print("Monitoring stopped by user.")
