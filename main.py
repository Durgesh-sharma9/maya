import speech_recognition as sr
import webbrowser
import pyttsx3
import musiclib
import requests
import os
from dotenv import load_dotenv
from ai import ask_ai

load_dotenv()

news_api_key = os.getenv("NEWS_API_KEY")

# initialize text-to-speech engine
engine = pyttsx3.init()

voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)


def speech(text):
    engine.say(text)
    engine.runAndWait()


def processcommand(c):

    if "open youtube" in c.lower():

        webbrowser.open("https://www.youtube.com")
        speech("Opening YouTube")

    elif "open google" in c.lower():

        webbrowser.open("https://www.google.com")
        speech("Opening Google")

    elif "open facebook" in c.lower():

        webbrowser.open("https://www.facebook.com")
        speech("Opening Facebook")

    elif c.lower().startswith("play"):

        parts = c.lower().split(" ")

        if len(parts) > 1:

            song = parts[1]

            if song in musiclib.music:

                link = musiclib.music[song]

                speech(f"Playing {song}")

                webbrowser.open(link)

            else:
                speech("Song not found")

        else:
            speech("Please say a song name")

    elif "news" in c.lower():

        url = f"https://newsapi.org/v2/top-headlines?country=us&apiKey={api_key}"

        r = requests.get(url)

        data = r.json()

        articles = data["articles"]

        speech("Here are the top headlines")

        for article in articles[:5]:

            title = article["title"]

            print(title)

            speech(title)

    else:

        reply = ask_ai(c)

        print(reply)

        speech(reply)


if __name__ == "__main__":

    speech("Initializing Maya...")
    
    r = sr.Recognizer()

    while True:

        

        print("Recognising...")

        try:

            with sr.Microphone() as source:

                print("Listening...")

                audio = r.listen(
                    source,
                    timeout=1,
                    phrase_time_limit=3
                )

            text = r.recognize_google(audio)

            print("You said:", text)

            if "maya" in text.lower():

                speech("Yes sir how can I help you?")

                with sr.Microphone() as source:

                    print("Maya activated")

                    audio = r.listen(
                        source,
                        timeout=5,
                        phrase_time_limit=5
                    )

                command = r.recognize_google(audio)

                print("Command:", command)

                processcommand(command)

        except sr.WaitTimeoutError:
            print("No speech detected")

        except sr.UnknownValueError:
            print("Could not understand audio")

        except Exception as e:
            print("Error:", e)