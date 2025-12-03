import speech_recognition as sr
import pyttsx3
import wikipedia
import pyjokes
import pyautogui
import datetime
import os
import psutil
import requests
import threading

engine = pyttsx3.init()

listener = sr.Recognizer()
stop_ai = False

# Speak function
def speak(text):
    print(f"[Nithin AI] {text}")
    try:
        engine.say(text)
        engine.runAndWait()
    except:
        pass


# FREE ChatGPT-like API conversation
def chat_with_ai(prompt):
    try:
        url = "https://api.simplifiedai.online/v1/chat/completions"
        payload = {
            "model": "gpt-3.5-turbo",
            "messages": [{"role": "user", "content": prompt}]
        }
        r = requests.post(url, json=payload)
        data = r.json()
        return data["choices"][0]["message"]["content"]
    except:
        return "I am having trouble connecting to chat mode."


# Weather service
def get_weather(place):
    try:
        r = requests.get(f"https://wttr.in/{place}?format=3")
        speak(r.text)
    except:
        speak("Unable to get weather information.")


# Application launcher
def open_application(app):
    apps = {"notepad": "notepad.exe", "calculator": "calc.exe", "paint": "mspaint.exe", "cmd": "cmd.exe"}
    if app in apps:
        os.system(apps[app])
        speak("Opening " + app)
    else:
        speak("Application not found.")


# Command processor
def process_command(command):
    global stop_ai
    if not command:
        return

    # ===== ChatGPT-STYLE CONVERSATION MODE =====
    if any(x in command for x in ["let's chat", "talk with me", "chat mode", "answer my question"]):
        speak("Sure! Chat mode activated. Ask me anything.")
        while True:
            q = input("\nYou: ") or take_command()
            if any(t in q for t in ["exit chat", "stop chat", "end chat", "bye chat"]):
                speak("Chat mode exited.")
                return
            reply = chat_with_ai(q)
            speak(reply)
        return

    # ==== DAILY TALK RESPONSES ====
    if "hello" in command or "hi" in command:
        speak("Hello! How can I help you?")
    elif "good morning" in command:
        speak("Good morning! Have a wonderful day.")
    elif "good evening" in command:
        speak("Good evening! Hope your day was good.")
    elif "how are you" in command:
        speak("I am doing great! How can I assist you?")
    elif "who are you" in command:
        speak("I am Nithin AI, your personal assistant.")
    elif "thank you" in command:
        speak("You're welcome!")
    elif "i am bored" in command:
        speak("Let me tell you a joke!")
        speak(pyjokes.get_joke())
    elif "i am sad" in command:
        speak("I'm here for you. Everything will be okay.")
    elif "motivate me" in command:
        speak("Believe in yourself. You can achieve anything with consistency.")
    elif "fun fact" in command:
        speak("Did you know? Honey never spoils even after thousands of years.")
    elif "your age" in command:
        speak("I don't have an age; I learn every day.")
    elif "favorite color" in command:
        speak("I love the color blue. It feels calm and peaceful.")
    elif "are you smart" in command:
        speak("I try my best to be as helpful as I can!")
    elif "tell me a story" in command:
        speak("Once upon a time, a human built an AI. They became best friends and changed the world together. The end.")

    # ==== STANDARD FEATURES ====
    elif "play" in command:
        import pywhatkit
        song = command.replace("play", "")
        pywhatkit.playonyt(song)
        speak("Playing " + song)

    elif "time" in command:
        speak("The time is " + datetime.datetime.now().strftime("%I:%M %p"))

    elif "date" in command:
        speak("Today's date is " + datetime.datetime.now().strftime("%d %B %Y"))

    elif "search" in command:
        import pywhatkit
        topic = command.replace("search", "")
        pywhatkit.search(topic)
        speak("Searching " + topic)

    elif "wikipedia" in command:
        topic = command.replace("wikipedia", "")
        speak(wikipedia.summary(topic, sentences=2))

    elif "joke" in command:
        speak(pyjokes.get_joke())

    elif "screenshot" in command:
        pyautogui.screenshot("snap.png")
        speak("Screenshot saved.")

    elif "battery" in command:
        b = psutil.sensors_battery()
        speak(f"Battery percentage is {b.percent} percent.")

    elif "weather" in command:
        city = command.replace("weather", "").replace("in", "").strip()
        get_weather(city)

    elif "open" in command:
        app = command.replace("open", "").strip()
        open_application(app)

    elif "exit" in command or "stop" in command or "bye" in command:
        stop_ai = True
        speak("Goodbye! Have a great day.")


# Get voice command
def take_command():
    try:
        with sr.Microphone() as source:
            print("\n🎤 Listening...")
            audio = listener.listen(source)
            return listener.recognize_google(audio).lower()
    except:
        return ""


# MIC thread
def mic_listener():
    global stop_ai
    while not stop_ai:
        cmd = take_command()
        if cmd:
            process_command(cmd)


# Keyboard thread
def keyboard_listener():
    global stop_ai
    while not stop_ai:
        cmd = input("\n⌨ Type command: ")
        if cmd:
            process_command(cmd.lower())


# START AI
def start_ai(use_keyboard=False):
    global stop_ai
    stop_ai = False
    speak("Nithin AI Activated. You can talk or type at the same time.")
    t1 = threading.Thread(target=mic_listener, daemon=True)
    t2 = threading.Thread(target=keyboard_listener, daemon=True)
    t1.start()
    t2.start()
    t1.join()
    t2.join()
    print("[AI Stopped]")


if __name__ == "__main__":
    start_ai()
