import speech_recognition as sr
import pyttsx3
from googletrans import Translator

engine=pyttsx3.init()
engine.setProperty('rate',150)
engine.setProperty('volume',1)
voices=engine.getProperty('voices')
def speak(text,lang="en"):
    if lang=="en":
        engine.setProperty('voice',voices[0].id)
    else:
        engine.setProperty('voice',voices[0].id)
    engine.say(text)
    engine.runAndWait()
def speech_to_text():
    recognizer=sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening, say the words to translate..")
        audio=recognizer.listen(source)
        try:
            print("Recognizing text...")
            text=recognizer.recognize_google(audio)
            print(f"You said:{text}")
            return text
        except sr.UnknownValueError:
            print("Sorry, I did not understand that.")
        except sr.RequestError:
            print("Api Error")
        return ""
def translate_text(text,target_lang="es"):
        translator=Translator()
        translation=translator.translate(text,dest=target_lang)
        print(f"Translated text:{translation.text}")
        return translation.text
def main():
    print("Welcome to the speech translator!")
    print("Choose the target language:")
    print("1.Spanish")
    print("2.German")
    print("3.French")
    print("4.Chinese")
    print("5.Italian")
    choice=input("Enter the number of your choice:")
    language_dict={"1":"es","2":"de","3":"fr","4":"zh-cn","5":"it"}
    target_lang=language_dict.get(choice,"es")
    text=speech_to_text()
    if text:
        translated_text=translate_text(text,target_lang)
        speak(translated_text,target_lang)
if __name__=="__main__":
    main()