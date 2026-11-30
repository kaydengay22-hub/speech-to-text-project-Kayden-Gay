import speech_recognition as sr 

def listen_and_transcribe():
    # Initialize the recognizer
    recognizer = sr.Recognizer()

    # set to use default mic
    with sr.Microphone() as source:
      print("scanning ambiant noise")
      recognizer.adjust_for_ambient_noise(source, duration=1)

      print("listening, talk into mic!")
      audio = recognizer.listen(source)

    try:
        print("recognising...")
        #use googles api to translate
        text = recognizer.recognize_google(audio)
        print(f"You said: {text}")
        text

        # outputs text to a file that is rewritten after every use.
        with open("output.txt", "w") as t:
            t.write(f'{text}')
                   
    except sr.UnknownValueError:
        print("Sorry, I could not understand the audio.")
    except sr.RequestError as e:
        print(f"Could not request results from the service; {e}")

if __name__ == "__main__":
    listen_and_transcribe()