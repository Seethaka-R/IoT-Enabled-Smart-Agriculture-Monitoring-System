# IoT-Enabled Smart Agriculture Monitoring System

## Project Report

## 1. Project Title

**IoT-Enabled Smart Agriculture Monitoring System**

## 2. Project Overview

The IoT-Enabled Smart Agriculture Monitoring System is an intermediate-level IoT project designed to monitor important agricultural field parameters and automate irrigation decisions. The system collects environmental and soil data such as soil moisture, temperature, humidity, light intensity, and water tank level. Based on configurable threshold values, it decides whether irrigation is required and controls a water pump accordingly.

This project is designed for students who may or may not have access to physical IoT hardware. It supports three practical implementation paths:

- ESP32/Arduino-based hardware implementation
- Wokwi-based circuit simulation
- Python-based sensor simulation with dashboard visualization

The project follows modular software engineering practices so that each major responsibility, such as sensor simulation, irrigation control, alert generation, data logging, and dashboard visualization, is separated into its own module.

## 3. Problem Statement

Traditional farming often depends on manual observation for irrigation decisions. This can lead to over-irrigation, under-irrigation, water wastage, poor crop health, and inefficient resource usage. Farmers may not always have real-time information about soil condition, temperature, humidity, light availability, or water tank level.

The goal of this project is to build a smart agriculture monitoring system that can:

- Continuously monitor farm-related sensor values
- Detect dry soil and unsafe environmental conditions
- Automatically decide when irrigation is required
- Prevent pump operation when water level is too low
- Generate alerts for abnormal conditions
- Store sensor data for future analysis
- Display live farm status through an interactive dashboard

## 4. Objectives

The main objectives of this project are:

- To design an IoT-based smart agriculture monitoring architecture
- To integrate soil moisture, DHT22, LDR, and water level sensors
- To implement threshold-based irrigation control logic
- To simulate sensor values without requiring physical hardware
- To control a relay/pump based on soil and environmental conditions
- To generate alerts for critical and warning conditions
- To log sensor readings into a CSV file
- To visualize live and historical sensor data using a Streamlit dashboard
- To provide Arduino/ESP32 code for hardware or Wokwi simulation

## 5. Scope of the Project

This project focuses on monitoring and decision-making for a small smart agriculture setup. It is suitable for academic IoT coursework, internship portfolio projects, and GitHub proof-of-work.

The system includes:

- Soil moisture monitoring
- Temperature and humidity monitoring
- Light intensity monitoring
- Water level monitoring
- Pump control logic
- Alert generation
- CSV data logging
- Streamlit dashboard
- ESP32 Arduino sketch
- Wokwi circuit simulation files

The current version does not include cloud deployment, mobile app integration, database storage, or machine learning-based crop prediction. These can be added as future enhancements.

## 6. Technologies Used

## Hardware and Simulation

- ESP32 development board
- Soil moisture sensor
- DHT22 temperature and humidity sensor
- LDR sensor
- Water level sensor
- Relay module
- DC water pump or pump indicator LED
- Wokwi simulator

## Software

- Arduino IDE or Wokwi editor
- Python
- Streamlit
- Pandas
- Plotly
- CSV-based logging

## Programming Languages

- C/C++ for ESP32 Arduino code
- Python for simulation, data logging, alert management, and dashboard

## 7. Project Folder Structure

```text
IoT-Enabled-Smart-Agriculture-Monitoring-System/
│
├── arduino/
│   └── esp32_smart_agriculture/
│       └── esp32_smart_agriculture.ino
│
├── dashboard/
│   └── app.py
│
├── data/
│   ├── .gitkeep
│   └── sensor_readings.csv
│
├── logs/
│   └── .gitkeep
│
├── python_simulation/
│   ├── __init__.py
│   ├── config.py
│   ├── main.py
│   │
│   ├── alerts/
│   │   ├── __init__.py
│   │   └── alert_manager.py
│   │
│   ├── controllers/
│   │   ├── __init__.py
│   │   └── irrigation_controller.py
│   │
│   ├── logger/
│   │   ├── __init__.py
│   │   └── data_logger.py
│   │
│   ├── sensors/
│   │   ├── __init__.py
│   │   └── sensor_simulator.py
│   │
│   └── utils/
│       ├── __init__.py
│       └── time_utils.py
│
├── simulation/
│   └── wokwi/
│       ├── diagram.json
│       └── libraries.txt
│
├── .gitignore
├── README.md
└── requirements.txt
```

## 8. Folder and File Description

## arduino/

Contains ESP32/Arduino implementation files.

## arduino/esp32_smart_agriculture/esp32_smart_agriculture.ino

This file contains the ESP32 firmware. It reads values from the soil moisture sensor, DHT22 sensor, LDR sensor, and water level sensor. It evaluates irrigation conditions and controls a relay connected to a water pump. It also prints sensor readings and pump status as JSON over the Serial Monitor.

## python_simulation/

Contains the complete Python-based simulation system. This allows the project to run without any physical IoT hardware.

## python_simulation/config.py

Stores all configurable system values, including:

- Sensor thresholds
- Pump runtime settings
- Monitoring interval
- Dashboard refresh interval
- CSV log path

Keeping configuration in a separate file makes the system easier to tune and maintain.

## python_simulation/main.py

The main entry point for the Python simulation. It continuously performs the monitoring loop:

1. Reads simulated sensor values
2. Evaluates irrigation decision
3. Generates alerts
4. Logs data into CSV
5. Prints the current system state as JSON

## python_simulation/sensors/sensor_simulator.py

Simulates realistic sensor readings for:

- Soil moisture
- Temperature
- Humidity
- Light intensity
- Water level

The simulator includes environmental drift and pump feedback. For example, when the pump is on, soil moisture increases and water tank level decreases.

## python_simulation/controllers/irrigation_controller.py

Contains the irrigation decision engine. It decides whether to start, stop, or keep the pump off based on:

- Soil moisture level
- Temperature
- Water level
- Pump runtime limit
- Pump cooldown time

## python_simulation/alerts/alert_manager.py

Evaluates sensor readings and irrigation decisions to generate alerts. Alerts are classified as:

- INFO
- WARNING
- CRITICAL

Examples include low soil moisture, high temperature, low water level, and pump safety stop.

## python_simulation/logger/data_logger.py

Handles CSV logging. It stores every monitoring cycle with:

- Timestamp
- Sensor values
- Pump status
- Pump action
- Decision reason
- Alert count
- Alert messages

## python_simulation/utils/time_utils.py

Contains utility functionality for controlled sleeping between monitoring cycles.

## dashboard/app.py

Streamlit dashboard for visualizing the monitoring system. It shows:

- Live sensor metrics
- Pump status
- Active alerts
- Sensor trend charts
- Pump ON/OFF timeline
- Latest log entries
- CSV download option

## simulation/wokwi/

Contains Wokwi simulation files for the ESP32 circuit.

## simulation/wokwi/diagram.json

Defines the virtual Wokwi circuit containing ESP32, DHT22, potentiometer-based soil sensor, potentiometer-based water level sensor, LDR sensor, relay module, and pump indicator LED.

## simulation/wokwi/libraries.txt

Lists required Arduino libraries for the Wokwi simulation.

## requirements.txt

Lists Python dependencies required to run the simulation and dashboard.

## 9. System Architecture

The project uses a modular architecture where each component has a separate responsibility.

```text
                +----------------------------+
                |      Sensor Layer          |
                |----------------------------|
                | Soil Moisture Sensor       |
                | DHT22 Temperature Sensor   |
                | DHT22 Humidity Sensor      |
                | LDR Light Sensor           |
                | Water Level Sensor         |
                +-------------+--------------+
                              |
                              v
                +----------------------------+
                |   Sensor Data Processing   |
                |----------------------------|
                | Read values                |
                | Convert raw readings       |
                | Normalize percentages      |
                +-------------+--------------+
                              |
                              v
                +----------------------------+
                | Threshold Evaluation       |
                |----------------------------|
                | Soil dry check             |
                | High temperature check     |
                | Low humidity check         |
                | Low water level check      |
                +-------------+--------------+
                              |
                              v
                +----------------------------+
                | Irrigation Decision Engine |
                |----------------------------|
                | Start pump                 |
                | Stop pump                  |
                | Keep pump on/off           |
                | Safety stop                |
                +-------------+--------------+
                              |
              +---------------+----------------+
              |                                |
              v                                v
+----------------------------+    +----------------------------+
| Alert Manager              |    | Data Logger                |
|----------------------------|    |----------------------------|
| Generate active alerts     |    | Write readings to CSV      |
| Classify severity          |    | Store pump decisions       |
+-------------+--------------+    +-------------+--------------+
              |                                |
              +---------------+----------------+
                              |
                              v
                +----------------------------+
                | Streamlit Dashboard        |
                |----------------------------|
                | Live metrics               |
                | Alert display              |
                | Trend charts               |
                | CSV download               |
                +----------------------------+
```

## 10. Data Flow

The data flow of the system is:

```text
Sensors / Simulator
        |
        v
Sensor Snapshot
        |
        v
Irrigation Controller
        |
        v
Pump Decision
        |
        v
Alert Manager
        |
        v
CSV Data Logger
        |
        v
Streamlit Dashboard
```

In the hardware version, ESP32 reads physical sensor values and controls the pump relay. In the Python simulation version, virtual sensor readings are generated and passed through the same type of decision-making workflow.

## 11. Module Interaction Flow

```text
main.py
  |
  |-- SmartFarmSensorSimulator.read_sensors()
  |
  |-- IrrigationController.evaluate()
  |
  |-- AlertManager.evaluate()
  |
  |-- DataLogger.append()
  |
  |-- dashboard/app.py reads sensor_readings.csv
```

## 12. Sensor Details

## Soil Moisture Sensor

The soil moisture sensor measures the water content in soil. In this project, soil moisture is represented as a percentage.

Important thresholds:

- Dry soil threshold: 35%
- Critical soil threshold: 20%
- Target moisture after irrigation: 58%

If soil moisture falls below the dry threshold, the irrigation controller starts the pump, provided the water level is safe.

## DHT22 Temperature and Humidity Sensor

The DHT22 sensor measures temperature and humidity. These values help detect heat stress and uncomfortable crop conditions.

Temperature thresholds:

- High temperature: 34 degrees Celsius
- Low temperature: 12 degrees Celsius

Humidity thresholds:

- Low humidity: 35%
- High humidity: 85%

## LDR Sensor

The LDR sensor measures light intensity. In the Python simulation, light is represented in approximate lux values. Low light conditions generate informational alerts.

## Water Level Sensor

The water level sensor monitors the water tank level. If the water level is too low, the system prevents the pump from running.

Water safety threshold:

- Low water level: 25%

This protects the pump from dry running.

## 13. Irrigation Decision Logic

The irrigation controller follows these rules:

1. If water level is below the safe threshold, stop the pump immediately.
2. If the pump has exceeded the maximum runtime, stop the pump.
3. If soil moisture has reached the target level, stop the pump.
4. If the pump is already running and no stop condition is met, keep it on.
5. If pump cooldown is active, keep the pump off.
6. If soil moisture is below the dry threshold, start the pump.
7. If temperature is high and soil moisture is below target, start the pump.
8. Otherwise, keep the pump off.

This logic prevents unnecessary irrigation and protects the pump from unsafe operation.

## 14. Alert Logic

The alert manager generates alerts based on configured thresholds.

Examples:

| Condition | Severity | Alert Code |
|---|---|---|
| Soil moisture below critical level | CRITICAL | SOIL_CRITICAL |
| Soil moisture below dry threshold | WARNING | SOIL_DRY |
| Water level below safe level | CRITICAL | LOW_WATER |
| High temperature | WARNING | HIGH_TEMP |
| Low temperature | WARNING | LOW_TEMP |
| Low humidity | WARNING | LOW_HUMIDITY |
| High humidity | INFO | HIGH_HUMIDITY |
| Low light | INFO | LOW_LIGHT |
| Pump safety stop | CRITICAL | PUMP_SAFETY_STOP |

## 15. Python Simulation Workflow

The Python simulation allows the complete project to run without hardware.

Workflow:

1. The simulator generates realistic sensor values.
2. The irrigation controller evaluates the values.
3. The alert manager checks for abnormal conditions.
4. The data logger writes the full state to CSV.
5. The dashboard reads the CSV and displays live visualizations.

Run the simulation:

```powershell
cd "D:\Data science projects\IoT-Enabled-Smart-Agriculture-Monitoring-System"
python -m python_simulation.main
```

Run a fixed number of cycles:

```powershell
python -m python_simulation.main --iterations 20 --interval 1
```

## 16. Dashboard Workflow

The dashboard reads the CSV log generated by the simulation. It updates automatically and displays the current system status.

Run the dashboard:

```powershell
cd "D:\Data science projects\IoT-Enabled-Smart-Agriculture-Monitoring-System"
streamlit run dashboard/app.py
```

Dashboard features:

- Soil moisture metric
- Temperature metric
- Humidity metric
- Light intensity metric
- Water level metric
- Pump ON/OFF status
- Current pump action
- Decision reason
- Active alerts
- Sensor trend charts
- Pump timeline chart
- Recent log table
- CSV download button

## 17. Arduino/ESP32 Implementation

The ESP32 implementation reads sensor values from analog and digital pins.

Pin mapping:

| Component | ESP32 Pin |
|---|---|
| DHT22 Data | GPIO 4 |
| Soil Moisture Sensor | GPIO 34 |
| LDR Sensor | GPIO 35 |
| Water Level Sensor | GPIO 32 |
| Relay Module | GPIO 26 |

The ESP32 sketch performs:

- Sensor reading
- Analog-to-percentage conversion
- DHT22 temperature and humidity reading
- Pump decision logic
- Relay control
- Serial JSON output

The Serial Monitor output can be used for debugging or future integration with Python serial readers, MQTT, or cloud APIs.

## 18. Wokwi Simulation

The Wokwi simulation uses virtual components to test the ESP32 logic without hardware.

Components used:

- ESP32 development board
- DHT22 sensor
- Potentiometer as soil moisture sensor
- Potentiometer as water level sensor
- Photoresistor sensor as LDR
- Relay module
- LED as pump indicator

The potentiometers allow manual adjustment of soil moisture and water level values during simulation.

## 19. CSV Logging Format

The system logs data into:

```text
data/sensor_readings.csv
```

Columns:

| Column | Description |
|---|---|
| timestamp | UTC timestamp of reading |
| soil_moisture_percent | Soil moisture percentage |
| temperature_c | Temperature in Celsius |
| humidity_percent | Humidity percentage |
| light_lux | Light intensity |
| water_level_percent | Water tank level percentage |
| pump_on | Pump state, 1 for ON and 0 for OFF |
| pump_action | START, STOP, KEEP_ON, KEEP_OFF, or SAFETY_STOP |
| decision_reason | Reason behind pump decision |
| runtime_seconds | Current pump runtime |
| cooldown_remaining_seconds | Remaining pump cooldown time |
| alert_count | Number of active alerts |
| alerts | Alert messages |

## 20. Configuration

All major configuration values are stored in:

```text
python_simulation/config.py
```

Important configuration sections:

- `SensorThresholds`
- `PumpSettings`
- `MonitoringSettings`
- `LoggingSettings`

Example configurable values:

```python
soil_moisture_dry_percent = 35.0
soil_moisture_critical_percent = 20.0
soil_moisture_target_percent = 58.0
temperature_high_c = 34.0
water_level_low_percent = 25.0
max_runtime_seconds = 20
min_rest_seconds = 10
interval_seconds = 2.0
dashboard_refresh_ms = 5000
```

## 21. Requirements

Install dependencies:

```powershell
pip install -r requirements.txt
```

The main dependencies are:

- Streamlit
- streamlit-autorefresh
- Pandas
- Plotly

The dashboard includes fallback behavior for some optional dashboard features, but installing all dependencies from `requirements.txt` is recommended.

## 22. How to Run the Complete Project

Step 1: Open terminal in the project directory.

```powershell
cd "D:\Data science projects\IoT-Enabled-Smart-Agriculture-Monitoring-System"
```

Step 2: Install requirements.

```powershell
pip install -r requirements.txt
```

Step 3: Start the Python simulation.

```powershell
python -m python_simulation.main
```

Step 4: Open another terminal and start the dashboard.

```powershell
streamlit run dashboard/app.py
```

Step 5: View the dashboard in the browser.

```text
http://localhost:8501
```

## 23. Sample Runtime Output

The Python simulation prints JSON output for every monitoring cycle:

```json
{
  "snapshot": {
    "timestamp": "2026-06-14T12:40:59+00:00",
    "soil_moisture_percent": 49.53,
    "temperature_c": 24.03,
    "humidity_percent": 52.03,
    "light_lux": 42.39,
    "water_level_percent": 76.97
  },
  "decision": {
    "pump_on": false,
    "action": "KEEP_OFF",
    "reason": "Sensor values within safe range",
    "should_irrigate": false,
    "runtime_seconds": 0.0,
    "cooldown_remaining_seconds": 0.0
  },
  "alerts": [
    {
      "severity": "INFO",
      "code": "LOW_LIGHT",
      "message": "Low light condition detected"
    }
  ]
}
```

## 24. Testing and Verification

The Python source files can be syntax-checked using:

```powershell
python -B -c "import ast, pathlib; files=[p for p in pathlib.Path('.').glob('**/*.py') if '__pycache__' not in p.parts]; [ast.parse(p.read_text(encoding='utf-8'), filename=str(p)) for p in files]; print('Parsed', len(files), 'Python source files successfully')"
```

Run one simulation cycle:

```powershell
python -B python_simulation\main.py --iterations 1 --interval 0
```

Expected result:

- Sensor values are printed in JSON format
- CSV file is created or updated
- Pump decision is included
- Alerts are generated if thresholds are crossed

## 25. Common Errors and Fixes

| Error | Cause | Fix |
|---|---|---|
| No sensor data available on dashboard | Simulation is not running or CSV is empty | Run `python -m python_simulation.main` |
| ModuleNotFoundError | Running command from wrong folder | Run commands from project root |
| Streamlit command not found | Streamlit not installed | Run `pip install -r requirements.txt` |
| Dashboard chart error | Plotly version issue | Upgrade Plotly using `pip install --upgrade plotly` |
| Pump never starts | Soil moisture is above dry threshold | Let simulation run longer or adjust threshold |
| Pump safety stop occurs | Water level is below threshold | Increase simulated water level or change config |

## 26. Limitations

Current limitations:

- No real cloud database integration
- No MQTT communication
- No mobile app
- No authentication system
- No crop-specific recommendation engine
- No machine learning prediction model
- CSV storage is suitable for coursework and small demos, not production-scale deployments

## 27. Future Enhancements

Possible improvements:

- Add MQTT support using Mosquitto or HiveMQ
- Store data in Firebase, MongoDB, or PostgreSQL
- Add crop-specific threshold profiles
- Add weather API integration
- Add mobile notifications
- Add email or SMS alerting
- Add machine learning-based irrigation prediction
- Add solar power monitoring
- Add multi-zone irrigation support
- Add ESP32 Wi-Fi dashboard communication

## 28. Conclusion

The IoT-Enabled Smart Agriculture Monitoring System demonstrates how IoT, embedded systems, Python simulation, and dashboard development can be combined to solve a real agricultural problem. The project monitors key environmental and soil parameters, makes automated irrigation decisions, generates alerts, logs data, and visualizes farm conditions in a live dashboard.

The project is useful as an academic IoT course project because it supports both hardware and no-hardware execution. The ESP32 code provides a practical embedded implementation, while the Python simulation and Streamlit dashboard make the system fully executable on a normal computer.

By using modular software design, the project can be extended easily with cloud storage, MQTT communication, mobile alerts, or machine learning-based recommendations.

