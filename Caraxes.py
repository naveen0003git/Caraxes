
import pyttsx3
import speech_recognition as sr
import pywhatkit
import wikipedia
import pyjokes
import datetime
import webbrowser
import sys

# 1. Initialize text-to-speech engine [4]
engine = pyttsx3.init()

# Get and set voices (male or female) [4]
voices = engine.getProperty('voices')
# Typically: voices[0] is male, voices[1] is female. Let's use female or male as standard,
# but the script will have comments so the user knows they can change it.
engine.setProperty('voice', voices[0].id if len(voices) > 1 else voices[0].id)

# Set speed rate (speech rate) [4]
engine.setProperty('rate', 150) # 150 words per minute (normal/slightly slow for clarity)

# speak(text) function [4]
def speak(text):
    print(f"caraxes: {text}")
    engine.say(text)
    engine.runAndWait()

# 2. take_command() function - listens and converts voice to text [4]
def take_command():
    recognizer = sr.Recognizer() # Create recognizer object [4]
    with sr.Microphone() as source: # Open microphone [4]
        print("Listening...")
        # Adjust for ambient noise [4]
        recognizer.adjust_for_ambient_noise(source, duration=1)
        try:
            # Listen to voice with a timeout [4]
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=8)
            print("Recognizing...")
            # Convert voice to text using Google Speech Recognition [4]
            query = recognizer.recognize_google(audio, language='en-in')
            print(f"User said: {query}\n")
            return query.lower()
        except sr.WaitTimeoutError:
            # Handle timeout error if user says nothing [4, 5]
            print("Listening timed out. No speech detected.")
            return "none"
        except sr.UnknownValueError:
            # Handle unknown value error if audio is not clear [4, 5]
            print("Could not understand audio.")
            return "none"
        except Exception as e:
            # Handle general exceptions to prevent crashing [5]
            print(f"Error: {e}")
            return "none"

# 3. Greet user upon startup [5]
def greet_user():
    
    speak("Hello , I am caraxes. How can I help you?")

# 4. Main Program Loop [5]
if __name__ == "__main__":
    greet_user()
    
    while True: # Continuous loop waiting for commands [5]
        query = take_command()
        
        # If no valid query, go back to listening [5]
        if query == "none":
            continue
            
        # Feature: Open Google [2, 5]
        if 'open google' in query:
            speak("Opening Google")
            webbrowser.open("https://www.google.com")
            
        # Feature: Open YouTube [1, 2, 5, 6]
        elif 'open youtube' in query:
            speak("Opening YouTube")
            webbrowser.open("https://www.youtube.com")
            
        # Feature: Open ChatGPT [5, 6]
        elif 'open chatgpt' in query or 'open chat gpt' in query or 'open chat jbity' in query:
            speak("Opening ChatGPT")
            webbrowser.open("https://chat.openai.com")
            
        # Feature: Play Songs on YouTube [2, 3, 6]
        elif 'play' in query:
            # Extract song name (e.g., "play believer song" -> "believer song") [6]
            song = query.replace('play', '').strip()
            speak(f"Playing {song}")
            pywhatkit.playonyt(song)
            
        # Feature: Wikipedia Search [2, 3, 6]
        elif 'who is' in query or 'what is' in query or 'wikipedia' in query:
            speak("Searching Wikipedia...")
            # Clean up the search query
            search_query = query.replace('who is', '').replace('what is', '').replace('wikipedia', '').strip()
            try:
                # Fetch a 2-line summary [6]
                summary = wikipedia.summary(search_query, sentences=2)
                speak("According to Wikipedia")
                speak(summary)
            except Exception as e:
                speak("I couldn't find any results on Wikipedia for that.")
                print(f"Wikipedia error: {e}")
                
        # Feature: Tell a Joke [2, 3]
        elif 'joke' in query or 'tell me a joke' in query:
            joke = pyjokes.get_joke()
            speak(joke)
            
        # Feature: Current Time [1, 2, 3]
        elif 'time' in query or 'whats the time now' in query:
            time_now = datetime.datetime.now().strftime("%I:%M %p")
            speak(f"The current time is {time_now}")
            
        # Feature: Current Date [2, 3]
        elif 'date' in query:
            date_today = datetime.datetime.now().strftime("%B %d, %Y")
            speak(f"Today's date is {date_today}")
            
        # Feature: Exit Program [2, 5, 6]
        elif 'exit' in query or 'stop' in query or 'bye' in query:
            # Good bye and exit [2, 6]
            speak("Goodbye ! Have a great day.")
            sys.exit()
