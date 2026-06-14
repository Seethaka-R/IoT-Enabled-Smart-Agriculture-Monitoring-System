from __future__ import annotations

from pathlib import Path
import sys

import pandas as pd
import streamlit as st

try:
    import plotly.express as px
except ImportError:
    px = None

try:
    from streamlit_autorefresh import st_autorefresh
except ImportError:
    st_autorefresh = None


PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from python_simulation.config import LOGGING, MONITORING  # noqa: E402


st.set_page_config(page_title="Smart Agriculture Monitoring", layout="wide")
if st_autorefresh is not None:
    st_autorefresh(interval=MONITORING.dashboard_refresh_ms, key="smart_agriculture_refresh")
else:
    refresh_seconds = max(1, int(MONITORING.dashboard_refresh_ms / 1000))
    st.markdown(f"<meta http-equiv='refresh' content='{refresh_seconds}'>", unsafe_allow_html=True)


@st.cache_data(ttl=2)
def load_sensor_log(csv_path: str) -> pd.DataFrame:
    path = Path(csv_path)
    if not path.exists() or path.stat().st_size == 0:
        return pd.DataFrame()

    df = pd.read_csv(path)
    if df.empty:
        return df

    df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")
    numeric_columns = [
        "soil_moisture_percent",
        "temperature_c",
        "humidity_percent",
        "light_lux",
        "water_level_percent",
        "pump_on",
        "runtime_seconds",
        "cooldown_remaining_seconds",
        "alert_count",
    ]
    for column in numeric_columns:
        if column in df.columns:
            df[column] = pd.to_numeric(df[column], errors="coerce")
    return df.tail(LOGGING.max_dashboard_rows)


def status_badge(label: str, active: bool) -> None:
    color = "#0f9d58" if active else "#6b7280"
    st.markdown(
        f"<span style='display:inline-block;padding:6px 10px;border-radius:8px;"
        f"background:{color};color:white;font-weight:600'>{label}</span>",
        unsafe_allow_html=True,
    )


st.title("IoT-Enabled Smart Agriculture Monitoring System")

data = load_sensor_log(str(LOGGING.csv_path))

if data.empty:
    st.warning("No sensor data available. Run: python -m python_simulation.main")
    st.stop()

latest = data.iloc[-1]

metric_cols = st.columns(5)
metric_cols[0].metric("Soil Moisture", f"{latest['soil_moisture_percent']:.1f}%")
metric_cols[1].metric("Temperature", f"{latest['temperature_c']:.1f} C")
metric_cols[2].metric("Humidity", f"{latest['humidity_percent']:.1f}%")
metric_cols[3].metric("Light", f"{latest['light_lux']:.0f} lux")
metric_cols[4].metric("Water Level", f"{latest['water_level_percent']:.1f}%")

left, right = st.columns([1, 2])

with left:
    st.subheader("Pump Status")
    status_badge("PUMP ON" if int(latest["pump_on"]) else "PUMP OFF", bool(int(latest["pump_on"])))
    st.write(f"Action: {latest['pump_action']}")
    st.write(f"Reason: {latest['decision_reason']}")
    st.write(f"Runtime: {latest['runtime_seconds']:.1f} seconds")

    st.subheader("Active Alerts")
    alerts_text = str(latest.get("alerts", "")).strip()
    if alerts_text and alerts_text.lower() != "nan":
        for alert in alerts_text.split("; "):
            if alert.startswith("CRITICAL"):
                st.error(alert)
            elif alert.startswith("WARNING"):
                st.warning(alert)
            else:
                st.info(alert)
    else:
        st.success("No active alerts")

    st.download_button(
        "Download CSV Log",
        data.to_csv(index=False).encode("utf-8"),
        file_name="smart_agriculture_sensor_log.csv",
        mime="text/csv",
    )

with right:
    st.subheader("Sensor Trends")
    trend_columns = [
        "soil_moisture_percent",
        "temperature_c",
        "humidity_percent",
        "water_level_percent",
    ]
    if px is not None:
        trend_data = data.melt(
            id_vars=["timestamp"],
            value_vars=trend_columns,
            var_name="metric",
            value_name="value",
        )
        fig = px.line(trend_data, x="timestamp", y="value", color="metric", markers=True)
        fig.update_layout(height=420, margin=dict(l=20, r=20, t=20, b=20), legend_title_text="")
        st.plotly_chart(fig, width="stretch")
    else:
        st.line_chart(data.set_index("timestamp")[trend_columns])

st.subheader("Light and Pump Timeline")
timeline_cols = st.columns(2)
if px is not None:
    light_fig = px.area(data, x="timestamp", y="light_lux")
    light_fig.update_layout(height=300, margin=dict(l=20, r=20, t=20, b=20))
    timeline_cols[0].plotly_chart(light_fig, width="stretch")

    pump_fig = px.line(data, x="timestamp", y="pump_on", markers=True, line_shape="hv")
    pump_fig.update_yaxes(tickvals=[0, 1], ticktext=["OFF", "ON"])
    pump_fig.update_layout(height=300, margin=dict(l=20, r=20, t=20, b=20))
    timeline_cols[1].plotly_chart(pump_fig, width="stretch")
else:
    timeline_cols[0].area_chart(data.set_index("timestamp")["light_lux"])
    timeline_cols[1].line_chart(data.set_index("timestamp")["pump_on"])

st.subheader("Latest Log Entries")
st.dataframe(data.tail(20).sort_values("timestamp", ascending=False), width="stretch", hide_index=True)
