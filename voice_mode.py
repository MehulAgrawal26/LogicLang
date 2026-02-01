from simple_lang_interpreter import SimpleLangInterpreter
import speech_recognition as sr

def start_voice_mode():
    # Initialize components
    interpreter = SimpleLangInterpreter()
    recognizer = sr.Recognizer()
    
    # Corrections dictionary for common speech errors
    corrections = {
        'vary able': 'variable',
        'where able': 'variable',
        'set 2': 'set to',
        'show me': 'show me',
        'check if': 'check if'
    }
    
    print("Voice Mode Started! Speak your commands...")
    
    try:
        # Initialize microphone
        with sr.Microphone() as source:
            print("Listening...")
            
            # Adjust for ambient noise
            recognizer.adjust_for_ambient_noise(source, duration=1)
            
            # Listen for audio
            audio = recognizer.listen(source, timeout=5)
            
            # Convert to text using Google Recognizer
            text = recognizer.recognize_google(audio)
            print(f"You said: {text}")
            
            # Apply corrections
            corrected_text = text.lower()
            for error, correction in corrections.items():
                corrected_text = corrected_text.replace(error, correction)
            
            if corrected_text != text.lower():
                print(f"Corrected to: {corrected_text}")
            
            # Pass to interpreter
            interpreter.execute_block(corrected_text)
            
    except sr.UnknownValueError:
        print("Could not understand audio")
    except sr.RequestError as e:
        print(f"Could not request results; {e}")
    except sr.WaitTimeoutError:
        print("No speech detected")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    start_voice_mode()
