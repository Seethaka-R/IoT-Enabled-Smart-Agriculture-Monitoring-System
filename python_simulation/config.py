from dataclasses import dataclass
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"
LOG_DIR = BASE_DIR / "logs"
SENSOR_LOG_PATH = DATA_DIR / "sensor_readings.csv"


@dataclass(frozen=True)
class SensorThresholds:
    soil_moisture_dry_percent: float = 35.0
    soil_moisture_critical_percent: float = 20.0
    soil_moisture_target_percent: float = 58.0
    temperature_high_c: float = 34.0
    temperature_low_c: float = 12.0
    humidity_low_percent: float = 35.0
    humidity_high_percent: float = 85.0
    light_low_lux: float = 250.0
    water_level_low_percent: float = 25.0


@dataclass(frozen=True)
class PumpSettings:
    relay_active_high: bool = True
    max_runtime_seconds: int = 20
    min_rest_seconds: int = 10
    watering_boost_per_cycle: float = 2.6
    water_usage_per_cycle: float = 0.7


@dataclass(frozen=True)
class MonitoringSettings:
    interval_seconds: float = 2.0
    dashboard_refresh_ms: int = 5000
    serial_baud_rate: int = 115200
    simulation_seed: int = 42


@dataclass(frozen=True)
class LoggingSettings:
    csv_path: Path = SENSOR_LOG_PATH
    max_dashboard_rows: int = 500


THRESHOLDS = SensorThresholds()
PUMP = PumpSettings()
MONITORING = MonitoringSettings()
LOGGING = LoggingSettings()


def ensure_project_directories() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    LOG_DIR.mkdir(parents=True, exist_ok=True)

