import sys
import speech_recognition as sr
import pyttsx3
import wikipedia
import webbrowser
import os
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout
from PyQt5.QtCore import QTimer
import openai
from config import OPENAI_API_KEY

# ----- SETUP -----
openai.api_key = OPENAI_API_KEY
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source)
        print("Listening...")
        audio = r.listen(source)
    try:
        command = r.recognize_google(audio)
        print(f"You said: {command}")
        return command.lower()
    except:
        return ""

def ai_response(prompt):
    try:
        response = openai.Completion.create(
            model="text-davinci-003",
            prompt=prompt,
            max_tokens=100
        )
        return response.choices[0].text.strip()
    except:
        return "Sorry, I cannot respond right now."

def process_command(command):
    if "open youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")
    elif "open google" in command:
        speak("Opening Google")
        webbrowser.open("https://www.google.com")
    elif "wikipedia" in command:
        speak("Searching Wikipedia")
        command = command.replace("wikipedia", "")
        result = wikipedia.summary(command, sentences=2)
        speak(result)
    elif "open notepad" in command:
        speak("Opening Notepad")
        os.system("notepad")
    elif "quit" in command or "exit" in command:
        speak("Goodbye!")
        sys.exit()
    else:
        response = ai_response(command)
        speak(response)

# ----- GUI -----
class JarvisGUI(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("J.A.R.V.I.S.")
        self.setGeometry(100, 100, 400, 200)
        layout = QVBoxLayout()
        self.label = QLabel("Hello! I am J.A.R.V.I.S. Listening...")
        layout.addWidget(self.label)
        self.setLayout(layout)

        self.timer = QTimer()
        self.timer.timeout.connect(self.update)
        self.timer.start(1000)

    def update(self):
        command = listen()
        if command:
            self.label.setText(f"You said: {command}")
            process_command(command)
            self.label.setText("Listening...")

# ----- MAIN -----
app = QApplication(sys.argv)
window = JarvisGUI()
window.show()
speak("Hello! I am J.A.R.V.I.S. How can I assist you?")
sys.exit(app.exec_())