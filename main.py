import speech_recognition as sr
import pyttsx3 
import webbrowser
import musicLibrary
import os
import ollama
import pywhatkit
from datetime import datetime

r = sr.Recognizer()            # to recognize voice  

def speak(text):
    engine = pyttsx3.init()    # Initialize the speech engine 
    engine.setProperty("rate", 150)
    engine.setProperty("volume", 1.0)
    voices = engine.getProperty("voices")
    engine.setProperty("voice", voices[0].id)  # Try voices[1] if no sound
    engine.say(text)           # Queue a sentence to speak
    engine.runAndWait()        # Actually speak the sentence


def AIprocess(prompt, model="llama3"):
    response = ollama.chat(
        model=model,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    return response['message']['content']

def processCommand(c):

    if "open google" in c.lower():
        speak("opening google...")
        webbrowser.open("https://google.com")
    elif "open youtube" in c.lower():
        speak("opening youtube...")
        webbrowser.open("https://youtube.com")
    elif "open linkedin" in c.lower():
        speak("opening linkedin...")
        webbrowser.open("https://linkedin.com")
    elif "open leetcode" in c.lower():
        speak("opening leet code...")
        webbrowser.open("https://leetcode.com")
    elif "open instagram" in c.lower():
        speak("opening instagram...")
        webbrowser.open("https://instagram.com")
    elif "open mail" in c.lower():
        speak("opening g mail...")
        webbrowser.open("https://gmail.com")
    elif "open chat" in c.lower():
        speak("opening chat g p t...")
        webbrowser.open("https://chat.openai.com")
    
    elif c.lower().startswith("play"):
       song_name = c.lower().replace("play", "").strip()
       link = musicLibrary.music.get(song_name)
       if link:
           speak(f"Playing {song_name}")
           webbrowser.open(link)
       else:
            speak(f"Searching {song_name} on YouTube")
            pywhatkit.playonyt(song_name)

       ''' song = c.lower().split(" ")[1]
        link = musicLibrary.music[song]
        speak(f"now playing {song}") 
        webbrowser.open(link)'''
       
    elif "time" in c.lower():
        now = datetime.now().strftime("%I:%M %p")
        print(f"The current time is {now}")
        speak(f"The current time is {now}")
    
    elif "date" in c.lower() or "day" in c.lower():
        today = datetime.now()
        date_str = today.strftime("%A, %d %B %Y")  # e.g. "Wednesday, 19 June 2025"
        print(f"Today is {date_str}")
        speak(f"Today is {date_str}")

    elif "time and date" in c.lower() or "full date" in c.lower():
        now = datetime.now()
        time = now.strftime("%I:%M %p")
        date = now.strftime("%A, %d %B %Y")
        print(f"Right now it's {time} on {date}")
        speak(f"Right now it's {time} on {date}")

    elif "news" in c.lower():
        speak("showing latest news")
        webbrowser.open("https://www.thehindu.com/news/")

    else:
        response = AIprocess(f"Answer like a smart assistant. {c}")
        if not response.strip():
            response = "Sorry, I could not understand that."
        print("AI:", response)
        speak(response)

if ( __name__ == "__main__"):            # Is this file being run directly? not imported
    print("initializing Jarvis...")
    speak("initializing Jarvis...")

    while True:
        #listen for the wake word "jarvis" 

        r = sr.Recognizer()  
        print("recognizing....")

        try:
            with sr.Microphone() as source: 
                print("listening....")
                audio = r.listen(source, timeout=5,phrase_time_limit=3)  # here we speak

                word = r.recognize_google(audio)

            print(word)
            if (word.lower()== "jarvis"):
                print("ya")
                speak("ya")

                #now listen for command 
                with sr.Microphone() as source: 
                    print("jarvis is now active....")
                    audio = r.listen(source) 
                    command= r.recognize_google(audio)

                    if "exit" in command.lower():
                        print("exiting. Goodbyee !")  
                        speak("exiting. Goodbyee !")  
                        break
                    
                    processCommand(command)

        except Exception as e:
            print(e)
        
    

