from lumora.ear import listen
from lumora.brain import process_command
from lumora.mouth import speak

def run_lumora():
    speak("Hello, I am Lumora, your personal assistant.")
    while True:
        command = listen()
        if "exit" in command or "quit" in command:
            speak("Goodbye!")
            break
        if command:
            process_command(command)

if __name__ == "__main__":
    run_lumora()
