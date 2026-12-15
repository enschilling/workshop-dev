"""Asterion adapter for the WMS 12107 Streamlit chat renderer."""
import sys
from pathlib import Path

import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from advanced_track.client import Gateway
from advanced_track.lab1 import CASES, chart, request_case

sys.path.insert(0, str(Path(__file__).resolve().parent / "reference"))
from chat_rendering import render_chat

st.set_page_config(page_title="Asterion Design Review")
st.title("Asterion Design Review")
mode = st.radio("Gateway route", ["baseline", "policy"], horizontal=True)
case = st.selectbox("Request", list(CASES), format_func=CASES.__getitem__)
if case == "chart":
    st.image(chart(), caption="PUMP-L46")
if st.button("Send", type="primary"):
    with st.spinner("Waiting for the gateway"):
        result = request_case(Gateway(), case, mode)
    st.session_state.setdefault("runs", {})[(mode, case)] = result

for mode_label in ("baseline", "policy"):
    result = st.session_state.get("runs", {}).get((mode_label, case))
    if result:
        trace = result["trace"]
        with st.container(border=True):
            st.subheader(mode_label.title())
            render_chat([{"role": "user", "content": CASES[case]}, {"role": "assistant", "content": result["answer"]}])
            latency, cost, revision = st.columns(3)
            latency.metric("Client latency", f"{result['client_ms']} ms")
            estimate = trace["estimated_usd"]
            cost.metric("Estimated inference cost", f"${estimate:.6f}" if estimate is not None else "Unknown")
            revision.metric("Policy revision", trace["policy_revision"])
            st.write(trace["serving_model"])
            with st.expander("Gateway trace"):
                st.json(trace)
