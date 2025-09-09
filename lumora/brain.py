from lumora.commands.data_manager import load_and_clean
from lumora.mouth import speak

def process_command(command):
    if "clean the data" in command:
        speak("Okay, I will clean your data.")
        result = load_and_clean()
        speak(result)
    else:
        speak("I didn’t understand that command.")
