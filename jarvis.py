from calendar import month
import pyttsx3
import speech_recognition as sr #install pyAudio
import datetime
import wikipedia
import webbrowser



def speak(text):
    engine = pyttsx3.init()
    engine.setProperty('rate',125)
    engine.say(text)
    engine.runAndWait()



def take_command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening....")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print("Recognizing....")
        command = r.recognize_google(audio,language = "en-in")
        # print(command)
        return command.lower()

    except Exception as e:
        print(e)
        print("sorry something is wrong, say again.....")
        return None

speak("Hello Sir, How Can i Help You ?")
while True:
    myCommand = take_command()
    print(myCommand)
    if myCommand is not None and "boss" in myCommand:
        speak("my boss is ritesh")

    elif myCommand is not None and "date" in myCommand:
        now = datetime.datetime.now()
        day = now.day
        print(day,type(day))
        month = now.strftime("%B")
        print(f"{day} {month}")
        speak(f"{day} {month}")

    elif myCommand is not None and "wikipedia" in myCommand:
        query = myCommand.replace("wikipedia","")
        x = wikipedia.summary(query,sentences = 2)
        speak(x)

    elif myCommand is not None and "google" in myCommand:
        webbrowser.open("google.com")

    elif myCommand is not None and "youtube" in myCommand:
        webbrowser.open("youtube.com")

    elif myCommand is not None and "facebook" in myCommand:
        webbrowser.open("facebook.com")

    elif myCommand is not None and "instagram" in myCommand:
        webbrowser.open("instagram.com")

    elif myCommand is not None and "whatsapp" in myCommand:
        webbrowser.open("whatsapp.com")
