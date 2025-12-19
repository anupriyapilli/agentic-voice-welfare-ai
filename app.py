from agent.memory import Memory
from agent.planner import plan
from agent.executor import execute
from tts.tts import speak
import sys
import os

from agent.memory import Memory
from agent.planner import plan
from agent.executor import execute
from tts.tts import speak



memory = Memory()

def get_user_input(question):
    print(question)
    answer = input("User (type for now): ")
    return answer

while True:
    action = plan(memory)

    if action == "ASK_AGE":
        speak("మీ వయస్సు చెప్పగలరా?")
        age = get_user_input("Age?")
        memory.update("age", int(age))

    elif action == "ASK_INCOME":
        speak("మీ వార్షిక ఆదాయం ఎంత?")
        income = get_user_input("Income?")
        memory.update("income", int(income))

    elif action == "ASK_INTENT":
        speak("మీకు ఏ రకమైన సహాయం కావాలి?")
        intent = get_user_input("Intent?")
        memory.update("intent", intent)

    elif action == "CHECK_ELIGIBILITY":
        schemes = execute(action, memory)
        response = "మీకు అర్హత ఉన్న పథకాలు: " + ", ".join(schemes)
        speak(response)
        break
st.rerun()

