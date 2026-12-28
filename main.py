
import speech_recognition as sr
import webbrowser
import pyttsx3
import musiclibrary
import requests


# Initialize
recognizer = sr.Recognizer()
engine = pyttsx3.init('sapi5')

engine.setProperty('rate', 160)
engine.setProperty('volume', 1.0)

voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)

newsapi = "YOUR_NEW_NEWSAPI_KEY"


# Voice function
def speak(text):
    print("Jarvis:", text)
    engine.say(text)
    engine.runAndWait()


# Command processing
def commandprocess(c):

    c = c.lower().strip()

    if "open youtube" in c:
        webbrowser.open("https://www.youtube.com")

    elif "open google" in c:
        webbrowser.open("https://www.google.com/")

    elif "open linkedin" in c:
        webbrowser.open("https://www.linkedin.com/")

    elif "open facebook" in c:
        webbrowser.open("https://www.facebook.com/")

    elif c.startswith("play "):

        song = c.split(maxsplit=1)[1]

        if song in musiclibrary.music:
            webbrowser.open(musiclibrary.music[song])
        else:
            speak("Song not found.")

    elif "news" in c:

        try:
            r = requests.get(
                f"https://newsapi.org/v2/top-headlines?country=us&apiKey={newsapi}",
                timeout=10
            )

            if r.status_code == 200:
                articles = r.json().get("articles", [])

                for article in articles[:5]:
                    title = article.get("title")
                    if title:
                        speak(title)

            else:
                speak("Unable to fetch news.")

        except requests.RequestException:
            speak("News service unavailable.")

    else:
        speak("Command not found.")


# Main program
if __name__ == "__main__":

    speak("Initializing Jarvis.")

    try:
        with sr.Microphone() as source:

            speak("Calibrating microphone.")
            recognizer.adjust_for_ambient_noise(source, duration=1)

            speak("Jarvis is ready.")

            while True:

                try:
                    print("\nListening for wake word...")

                    audio = recognizer.listen(
                        source,
                        timeout=None,
                        phrase_time_limit=4
                    )

                    word = recognizer.recognize_google(audio).lower()

                    print("You said:", word)

                    if "jarvis" in word:

                        speak("Yes sir!")

                        print("Listening for command...")

                        audio = recognizer.listen(
                            source,
                            timeout=8,
                            phrase_time_limit=7
                        )

                        command = recognizer.recognize_google(audio).lower()

                        print("Command:", command)

                        commandprocess(command)

                except sr.UnknownValueError:
                    print("Could not understand. Try again.")

                except sr.WaitTimeoutError:
                    print("Listening timed out.")

                except sr.RequestError:
                    print("Speech recognition service unavailable.")

    except KeyboardInterrupt:
        speak("Shutting down Jarvis.")

    except OSError as e:
        print("Microphone error:", e)
