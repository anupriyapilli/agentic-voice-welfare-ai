import streamlit as st
from agent.memory import Memory
from agent.planner import plan
from agent.executor import execute
from tts.tts import speak

# ---------------- PAGE SETUP ----------------
st.set_page_config(page_title="Telugu Welfare Agent")
st.title("🎤 Telugu Voice-Based Welfare Agent")

# ---------------- SESSION STATE ----------------
if "memory" not in st.session_state:
    st.session_state.memory = Memory()

if "step" not in st.session_state:
    st.session_state.step = None

memory = st.session_state.memory

st.write("Voice-first agent to help identify welfare schemes")

# ---------------- START BUTTON ----------------
if st.button("🎙 Start Interaction"):
    st.session_state.step = plan(memory)

# ---------------- AGENT FLOW ----------------
if st.session_state.step == "ASK_AGE":
    age = st.text_input("మీ వయస్సు నమోదు చేయండి")
    if age:
        memory.update("age", int(age))
        st.session_state.step = None
        st.rerun()

elif st.session_state.step == "ASK_INCOME":
    income = st.text_input("మీ వార్షిక ఆదాయం నమోదు చేయండి")
    if income:
        memory.update("income", int(income))
        st.session_state.step = None
        st.rerun()

elif st.session_state.step == "ASK_INTENT":
    intent = st.text_input("మీకు ఏ రకమైన సహాయం కావాలి?")
    if intent:
        memory.update("intent", intent)
        st.session_state.step = None
        st.rerun()

elif st.session_state.step == "CHECK_ELIGIBILITY":
    schemes = execute("CHECK_ELIGIBILITY", memory)
    response = "మీకు అర్హత ఉన్న పథకాలు: " + ", ".join(schemes)
    st.success(response)
    speak(response)
    st.session_state.step = None
