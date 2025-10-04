import speech_recognition as sr
import pyttsx3

def test_microphone():
    # Inicializar el reconocedor
    r = sr.Recognizer()
    
    # Configurar el motor de voz
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)
    
    # Probar el micrófono
    with sr.Microphone() as source:
        print("Ajustando el ruido ambiental, por favor espera...")
        r.adjust_for_ambient_noise(source, duration=2)
        print("Di algo...")
        
        try:
            # Escuchar el audio
            audio = r.listen(source, timeout=5, phrase_time_limit=5)
            print("Reconociendo...")
            
            # Reconocer usando Google Speech Recognition
            text = r.recognize_google(audio, language='es-ES')
            print(f"Has dicho: {text}")
            
            # Responder
            response = f"Escuché que dijiste: {text}"
            print(f"Respondiendo: {response}")
            engine.say(response)
            engine.runAndWait()
            
        except sr.WaitTimeoutError:
            print("No se detectó voz. ¿Podrías repetir, por favor?")
        except sr.UnknownValueError:
            print("No pude entender lo que dijiste")
        except sr.RequestError as e:
            print(f"Error en la solicitud: {e}")
        except Exception as e:
            print(f"Error inesperado: {e}")

if __name__ == "__main__":
    test_microphone()
