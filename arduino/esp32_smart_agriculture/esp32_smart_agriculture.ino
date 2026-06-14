#include <DHT.h>

#define DHT_PIN 4
#define DHT_TYPE DHT22
#define SOIL_PIN 34
#define LDR_PIN 35
#define WATER_LEVEL_PIN 32
#define RELAY_PIN 26

const int SERIAL_BAUD_RATE = 115200;
const unsigned long MONITOR_INTERVAL_MS = 2000;
const unsigned long MAX_PUMP_RUNTIME_MS = 20000;
const unsigned long MIN_PUMP_REST_MS = 10000;

const float SOIL_DRY_PERCENT = 35.0;
const float SOIL_TARGET_PERCENT = 58.0;
const float TEMP_HIGH_C = 34.0;
const float WATER_LOW_PERCENT = 25.0;

const bool RELAY_ACTIVE_HIGH = true;

DHT dht(DHT_PIN, DHT_TYPE);

bool pumpOn = false;
unsigned long pumpStartedAt = 0;
unsigned long lastPumpStoppedAt = 0;
unsigned long lastReadAt = 0;

float adcToPercent(int value, bool invert) {
  float percent = (value / 4095.0) * 100.0;
  if (invert) {
    percent = 100.0 - percent;
  }
  return constrain(percent, 0.0, 100.0);
}

void setPump(bool enabled) {
  pumpOn = enabled;
  digitalWrite(RELAY_PIN, enabled == RELAY_ACTIVE_HIGH ? HIGH : LOW);
  if (enabled) {
    pumpStartedAt = millis();
  } else {
    lastPumpStoppedAt = millis();
  }
}

void setup() {
  Serial.begin(SERIAL_BAUD_RATE);
  dht.begin();
  pinMode(RELAY_PIN, OUTPUT);
  setPump(false);
  delay(1000);
}

void loop() {
  unsigned long now = millis();
  if (now - lastReadAt < MONITOR_INTERVAL_MS) {
    return;
  }
  lastReadAt = now;

  int rawSoil = analogRead(SOIL_PIN);
  int rawLdr = analogRead(LDR_PIN);
  int rawWater = analogRead(WATER_LEVEL_PIN);

  float soilPercent = adcToPercent(rawSoil, true);
  float lightLuxApprox = (analogRead(LDR_PIN) / 4095.0) * 1000.0;
  float waterPercent = adcToPercent(rawWater, false);
  float temperature = dht.readTemperature();
  float humidity = dht.readHumidity();

  if (isnan(temperature) || isnan(humidity)) {
    temperature = -999.0;
    humidity = -999.0;
  }

  String action = "KEEP_OFF";
  String reason = "Sensor values within safe range";

  unsigned long runtime = pumpOn ? now - pumpStartedAt : 0;
  unsigned long restTime = now - lastPumpStoppedAt;

  if (waterPercent <= WATER_LOW_PERCENT) {
    if (pumpOn) {
      setPump(false);
    }
    action = "SAFETY_STOP";
    reason = "Water level below safe pump threshold";
  } else if (pumpOn && runtime >= MAX_PUMP_RUNTIME_MS) {
    setPump(false);
    action = "STOP";
    reason = "Maximum pump runtime reached";
  } else if (pumpOn && soilPercent >= SOIL_TARGET_PERCENT) {
    setPump(false);
    action = "STOP";
    reason = "Target soil moisture reached";
  } else if (pumpOn) {
    action = "KEEP_ON";
    reason = "Irrigation in progress";
  } else if (restTime < MIN_PUMP_REST_MS) {
    action = "KEEP_OFF";
    reason = "Pump cooldown active";
  } else if (soilPercent <= SOIL_DRY_PERCENT || (temperature >= TEMP_HIGH_C && soilPercent < SOIL_TARGET_PERCENT - 6.0)) {
    setPump(true);
    action = "START";
    reason = soilPercent <= SOIL_DRY_PERCENT ? "Soil moisture below threshold" : "Heat stress and soil below target";
  }

  Serial.print("{\"soil_moisture_percent\":");
  Serial.print(soilPercent, 2);
  Serial.print(",\"temperature_c\":");
  Serial.print(temperature, 2);
  Serial.print(",\"humidity_percent\":");
  Serial.print(humidity, 2);
  Serial.print(",\"light_lux\":");
  Serial.print(lightLuxApprox, 2);
  Serial.print(",\"water_level_percent\":");
  Serial.print(waterPercent, 2);
  Serial.print(",\"pump_on\":");
  Serial.print(pumpOn ? "true" : "false");
  Serial.print(",\"pump_action\":\"");
  Serial.print(action);
  Serial.print("\",\"reason\":\"");
  Serial.print(reason);
  Serial.println("\"}");
}

