import os, socket, time
import streamlit as st

st.set_page_config(page_title="Gorics probe", page_icon="✅")
st.title("Gorics Streamlit probe")
st.write({"ok": True, "service": "gorics-streamlit-probe", "host": socket.gethostname(), "ts": int(time.time())})
st.code("GET /_stcore/health -> ok")
