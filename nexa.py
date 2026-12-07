import datetime
import webbrowser

import pyttsx3
import speech_recognition as sr

engine = pyttsx3.init()
recognizer = sr.Recognizer()


def speak(text):
    print("NEXA:", text)
    engine.say(text)
    engine.runAndWait()


def listen():
    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        print("Listening...")
        try:
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=6)
            text = recognizer.recognize_google(audio, language="en-IN")
        except (sr.WaitTimeoutError, sr.UnknownValueError):
            return ""
        except sr.RequestError:
            speak("Please check your internet connection")
            return ""
    print("You:", text)
    return text.lower()


speak("Hello, I am Nexa")

while True:
    command = listen()
    if "time" in command:
        speak(datetime.datetime.now().strftime("It is %I:%M %p"))
    elif "youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")
    elif "google" in command:
        speak("Opening Google")
        webbrowser.open("https://www.google.com")
    elif "stop" in command or "bye" in command:
        speak("Bye")
        break
    elif command:
        speak("I have not learned that yet")
