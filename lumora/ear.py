import speech_recognition as sr

def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎧 Listening...")
        audio = recognizer.listen(source)

    try:
        command = recognizer.recognize_google(audio).lower()
        print(f"👉 You said: {command}")
        return command
    except sr.UnknownValueError:
        return ""
    except sr.RequestError:
        return ""
