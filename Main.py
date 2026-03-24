import os
import speech_recognition as sr
import webbrowser
import pyttsx3
import MusicLibrary
import requests

recognizor = sr.Recognizer()
engine = pyttsx3.init()
newsapi = os.getenv("NEWS_API_KEY")

def speak(text):
    engine.say(text)
    engine.runAndWait()

def processCommand(c):
     if "open google" in c.lower():
            webbrowser.open("https://www.google.com")
     elif "open youtube" in c.lower():
             webbrowser.open("https://www.youtube.com")
     elif "open github" in c.lower():
                webbrowser.open("https://www.github.com")
     elif "open stackoverflow" in c.lower():
                webbrowser.open("https://stackoverflow.com")
     elif "open instagram" in c.lower():
                webbrowser.open("https://www.instagram.com")
     elif "open twitter" in c.lower():
                webbrowser.open("https://www.twitter.com")
     elif "open linkedin" in c.lower():
                webbrowser.open("https://www.linkedIn.com")
     elif "open spotify" in c.lower():
                webbrowser.open("https://open.spotify.com")           
     elif c.lower().startswith("play"):
            song=c.lower().split(" ")[1]
            link = MusicLibrary.music.get(song)
            webbrowser.open(link)

    #f"https://newsapi.org/v2/top-headlines?country=in&apiKey={newsapi}"
     elif "news" in c.lower():
        try:
             if not newsapi:
                speak("News API key is not configured.")
                return
             r = requests.get(f"https://newsapi.org/v2/top-headlines?country=us&apiKey={newsapi}")
             print("Status Code:", r.status_code)
             print("Response Text:", r.text)
             if r.status_code == 200:
                data = r.json()
                articles = data.get("articles", [])
                if not articles:
                   speak("Sorry, no news articles found.")
                else:
                  speak("Here are the top headlines:")   
                  for article in articles:
                   speak(article.get("title", "No title"))
             else:
                speak("Sorry, I couldn't fetch the news right now.")
        except Exception as e:
             speak("Something went wrong while fetching the news.")
             print(str(e))

     else:
                speak("Sorry, I didn't understand that command.")      
if __name__ == "__main__":

    speak("Intializing JARVIS Sir...")
    while True:
        # listen for the Wake word Jarvis
        # Obtain the audio from the microphone

        r = sr.Recognizer()
       
        # Recognize the speech using Sphinx
        print("Recognizing...")
        try:
             with sr.Microphone() as source:
                      print("Listening...")
                      audio = r.listen(source, timeout=2 , phrase_time_limit=1)
                      word = r.recognize_google(audio)
                      if(word.lower() == "jarvis"):
                           speak("Ya")
                           # Listen for the command 
                           with sr.Microphone() as source:
                                print("Jarvis Active ...")
                                audio = r.listen(source)
                                command = r.recognize_google(audio)
                                processCommand(command)

        except Exception as e:
            print(" error; {0}".format(e))




