import speech_recognition as sr
import pyttsx3

def list_microphones():
    """Lista todos los micrófonos disponibles"""
    mic_list = sr.Microphone.list_microphone_names()
    print("\nMicrófonos disponibles:")
    print("====================")
    for i, mic_name in enumerate(mic_list):
        print(f"{i}: {mic_name}")
    return mic_list

def select_microphone():
    """Permite al usuario seleccionar un micrófono"""
    mic_list = list_microphones()
    
    # Intentar encontrar el micrófono Realtek por defecto
    default_index = None
    for i, name in enumerate(mic_list):
        if "realtek" in name.lower() and "mic" in name.lower():
            default_index = i
            break
    
    if default_index is not None:
        print(f"\nSeleccionando micrófono por defecto: {mic_list[default_index]}")
        return default_index
    
    # Si no se encuentra el Realtek, pedir selección manual
    while True:
        try:
            selection = input("\nIngresa el número del micrófono que deseas usar: ")
            selection = int(selection)
            if 0 <= selection < len(mic_list):
                print(f"\nHas seleccionado: {mic_list[selection]}")
                return selection
            else:
                print("Número de micrófono inválido. Intenta de nuevo.")
        except ValueError:
            print("Por favor ingresa un número válido.")

def test_microphone(device_index):
    # Inicializar el reconocedor
    r = sr.Recognizer()
    
    # Configurar el motor de voz
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)
    
    # Usar el micrófono seleccionado
    with sr.Microphone(device_index=device_index) as source:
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
    print("=== Prueba de Micrófono ===")
    print("Vamos a configurar tu micrófono...\n")
    
    # Listar y seleccionar micrófono
    mic_list = list_microphones()
    mic_index = select_microphone()
    
    # Probar el micrófono seleccionado
    while True:
        test_microphone(mic_index)
        
        # Preguntar si desea continuar
        cont = input("\n¿Deseas probar de nuevo? (s/n): ").strip().lower()
        if cont != 's':
            break
    
    print("\n¡Prueba de micrófono completada!")
