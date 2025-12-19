from gtts import gTTS
import os

def speak(text):
    tts = gTTS(text=text, lang="te")
    tts.save("output.mp3")
    os.system("start output.mp3")  # Windows
