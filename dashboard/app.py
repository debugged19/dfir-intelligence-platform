import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st
from backend.analysis.incident_intelligence import IncidentIntelligence

st.write("DASHBOARD LOADED")
st.caption("Prototype SOC Dashboard (Demo View)")

events = [
    {"timestamp": "10:00", "event_type": "admin_login"},
    {"timestamp": "10:05", "event_type": "suspicious_process"},
    {"timestamp": "10:10", "event_type": "external_connection"}
]

ii = IncidentIntelligence()
result = ii.analyze(events)

st.title("DFIR Incident Dashboard")

st.subheader("Incident Severity")
st.metric("Severity Level", result["severity"]["level"])
st.metric("Severity Score", result["severity"]["score"])

st.subheader("Explanation")
st.write(result["explanation"])

st.subheader("Attack Timeline")
st.table(result["timeline"])
