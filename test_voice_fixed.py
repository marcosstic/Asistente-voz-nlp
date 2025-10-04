import speech_recognition as sr
import pyttsx3

def test_microphone():
    # Inicializar el reconocedor
    r = sr.Recognizer()
    
    # Configurar el motor de voz
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)
    
    # Listar micrófonos disponibles
    print("\nBuscando micrófonos...")
    mic_list = sr.Microphone.list_microphone_names()
    for i, mic_name in enumerate(mic_list):
        print(f"Micrófono {i}: {mic_name}")
    
    # Seleccionar el micrófono (cambia el índice según lo que veas en la lista)
    mic_index = None
    for i, name in enumerate(mic_list):
        if "droidcam" in name.lower():
            mic_index = i
            break
    
    if mic_index is None:
        print("No se encontró el micrófono DroidCam. Usando el predeterminado.")
        mic_device = sr.Microphone()
    else:
        print(f"\nUsando micrófono: {mic_list[mic_index]}")
        mic_device = sr.Microphone(device_index=mic_index)
    
    # Probar el micrófono
    with mic_device as source:
        print("\nAjustando el ruido ambiental, por favor espera...")
        r.adjust_for_ambient_noise(source, duration=2)
        print("\nDi algo... (tienes 5 segundos)")
        
        try:
            # Escuchar el audio
            audio = r.listen(source, timeout=5, phrase_time_limit=5)
            print("\nReconociendo...")
            
            # Reconocer usando Google Speech Recognition
            text = r.recognize_google(audio, language='es-ES')
            print(f"\nHas dicho: {text}")
            
            # Responder
            response = f"Escuché que dijiste: {text}"
            print(f"\nRespondiendo: {response}")
            engine.say(response)
            engine.runAndWait()
            
        except sr.WaitTimeoutError:
            print("\nNo se detectó voz. ¿Podrías repetir, por favor?")
        except sr.UnknownValueError:
            print("\nNo pude entender lo que dijiste")
        except sr.RequestError as e:
            print(f"\nError en la solicitud: {e}")
        except Exception as e:
            print(f"\nError inesperado: {e}")

if __name__ == "__main__":
    test_microphone()
