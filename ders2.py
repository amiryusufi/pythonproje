import speech_recognition as sr
import pyttsx3

engine = pyttsx3.init()
recognizer = sr.Recognizer()

lamp_status = "KAPALI"

def speak(text):
    engine.say(text)
    engine.runAndWait()

print("Sesli lamba sistemi hazır...")
print("Komutlar: 'aç' veya 'kapat'")

while True:
    with sr.Microphone() as source:
        print("Dinleniyor...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

        try:
            command = recognizer.recognize_google(audio, language="tr-TR")
            command = command.lower()
            print("Algılanan komut:", command)

            if "aç" in command:
                lamp_status = "ACIK"
                print("LAMBA AÇIK")
                speak("Lamba açıldı")

            elif "kapat" in command:
                lamp_status = "KAPALI"
                print("LAMBA KAPALI")
                speak("Lamba kapatıldı")

        except:
            print("Anlaşılamadı, tekrar deneyin...")