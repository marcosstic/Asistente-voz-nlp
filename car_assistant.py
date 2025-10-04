import speech_recognition as sr
import pyttsx3
import json
import os
import random
from datetime import datetime
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class CarVoiceAssistant:
    def __init__(self):
        # Inicializar el reconocedor de voz
        self.recognizer = sr.Recognizer()
        self.recognizer.energy_threshold = 300  # Ajuste para mejorar la detección
        
        # Configurar el micrófono específico
        self.microphone = None
        mic_list = sr.Microphone.list_microphone_names()
        for i, mic_name in enumerate(mic_list):
            if "sinco-audio" in mic_name.lower():
                print(f"Usando micrófono: {mic_name}")
                self.microphone = sr.Microphone(device_index=i)
                break
        
        if self.microphone is None:
            print("No se encontró el micrófono 'Línea (5- Sinco-Audio)'. Usando el predeterminado.")
            self.microphone = sr.Microphone()
        
        # Inicializar el motor de voz
        self.engine = pyttsx3.init()
        
        # Configurar propiedades de voz
        self.engine.setProperty('rate', 150)  # Velocidad de habla (más lento para mejor claridad)
        
        # Configurar el volumen (0.0 a 1.0)
        self.engine.setProperty('volume', 1.0)
        
        # Configurar la voz
        try:
            voices = self.engine.getProperty('voices')
            print(f"Voces disponibles: {len(voices)}")
            
            # Intentar encontrar una voz en español
            spanish_voice_found = False
            for voice in voices:
                try:
                    if hasattr(voice, 'languages') and len(voice.languages) > 0:
                        if 'es' in voice.languages[0].lower() or 'spanish' in voice.languages[0].lower():
                            self.engine.setProperty('voice', voice.id)
                            print(f"Voz en español encontrada: {voice.name}")
                            spanish_voice_found = True
                            break
                except:
                    continue
            
            if not spanish_voice_found and len(voices) > 0:
                # Usar la primera voz disponible si no se encuentra una en español
                self.engine.setProperty('voice', voices[0].id)
                print(f"Usando voz predeterminada: {voices[0].name}")
            
            print(f"Configuración de voz completada")
            
        except Exception as e:
            print(f"Advertencia: No se pudo configurar la voz: {e}")
            print("Se usará la configuración predeterminada de voz.")
        
        # Configurar volumen y velocidad
        self.engine.setProperty('volume', 1.0)  # Volumen máximo
        self.engine.setProperty('rate', 150)    # Velocidad moderada
        
        print("Configuración de audio completada")
        
        # Cargar datos del coche
        self.car_data = self._load_car_data()
        
        # Entrenar el modelo simple de NLP
        self.vectorizer, self.questions, self.answers = self._train_nlp_model()
    
    def _load_car_data(self):
        """Carga los datos del coche desde un archivo JSON."""
        try:
            with open('car_data.json', 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            print("Error: El archivo 'car_data.json' no fue encontrado.")
            print("Asegúrate de que el archivo existe en el mismo directorio.")
            exit()
        except json.JSONDecodeError:
            print("Error: El archivo 'car_data.json' tiene un formato incorrecto.")
            exit()
    
    def _train_nlp_model(self):
        """Entrena un modelo simple de NLP para reconocer intenciones."""
        # Preguntas y respuestas de ejemplo
        questions = [
            "¿Cuál es el modelo?",
            "¿Qué motor tiene?",
            "¿Qué tipo de tracción usa?",
            "¿Qué batería usa?",
            "¿Cuál es su velocidad máxima?",
            "¿De qué año es?",
            "¿Cuánto pesa?",
            "¿De qué material es el chasis?",
            "¿Qué tipo de diferenciales tiene?"
        ]
        
        answers = [
            f"Es un {self.car_data['modelo']}.",
            f"Tiene un motor {self.car_data['motor']}.",
            f"Es de tracción {self.car_data['tracción']}.",
            f"Utiliza una batería {self.car_data['batería']}.",
            f"Alcanza una velocidad máxima de {self.car_data['velocidad_maxima']}.",
            f"Es del año {self.car_data['año']}.",
            f"Pesa aproximadamente {self.car_data['peso']}.",
            f"El chasis está fabricado en {self.car_data['chasis']}.",
            f"Incorpora {self.car_data['diferenciales']}."
        ]
        
        # Añadir variaciones de las preguntas
        variations = [
            ["modelo", "cómo se llama", "qué modelo es"],
            ["motor", "qué motor lleva", "tipo de motor"],
            ["tracción", "tipo de tracción", "es 4x4"],
            ["batería", "qué pila usa", "tipo de batería"],
            ["velocidad", "cuán rápido va", "km/h"],
            ["año", "de qué año es", "cuándo se fabricó"],
            ["peso", "cuánto pesa", "cuánto es su peso"],
            ["chasis", "material del chasis", "de qué está hecho"],
            ["diferenciales", "tipo de diferenciales", "cuántos diferenciales tiene"]
        ]
        
        # Expandir el conjunto de entrenamiento con variaciones
        expanded_questions = []
        expanded_answers = []
        
        for i, question in enumerate(questions):
            expanded_questions.append(question)
            expanded_answers.append(answers[i])
            
            for variation in variations[i]:
                expanded_questions.append(f"¿{variation}?")
                expanded_answers.append(answers[i])
        
        # Vectorizar las preguntas
        vectorizer = TfidfVectorizer()
        vectorizer.fit(expanded_questions)
        
        return vectorizer, expanded_questions, expanded_answers
    
    def listen(self):
        """Escucha el micrófono y devuelve el texto reconocido."""
        try:
            with self.microphone as source:
                print("\nAjustando al ruido ambiental, por favor espera...")
                self.recognizer.adjust_for_ambient_noise(source, duration=1)
                print("Escuchando...")
                audio = self.recognizer.listen(source, phrase_time_limit=8, timeout=15)
                
                try:
                    text = self.recognizer.recognize_google(audio, language='es-ES')
                    print(f"Has dicho: {text}")
                    return text.lower()
                except sr.UnknownValueError:
                    print("No se pudo entender el audio")
                    return ""
                except sr.RequestError as e:
                    print(f"Error en el servicio de reconocimiento: {e}")
                    return ""
        except Exception as e:
            print(f"Error al acceder al micrófono: {e}")
            return ""
    
    def speak(self, text):
        """Reproduce el texto como voz y lo muestra en consola."""
        # Mostrar la respuesta en la consola
        print("\n" + "="*50)
        print(f"ASISTENTE: {text}")
        print("="*50 + "\n")
        
        # Intentar reproducir la voz
        try:
            self.engine.say(text)
            self.engine.runAndWait()
        except Exception as e:
            print(f"\n[ADVERTENCIA] No se pudo reproducir la voz: {e}")
            print("Puedes continuar usando el asistente en modo texto.")
            print("Asegúrate de que los altavoces estén conectados y funcionando correctamente.\n")
    
    def find_best_match(self, question):
        """Encuentra la mejor coincidencia para la pregunta del usuario."""
        # Vectorizar la pregunta del usuario
        question_vec = self.vectorizer.transform([question])
        questions_vec = self.vectorizer.transform(self.questions)
        
        # Calcular similitud coseno
        similarities = cosine_similarity(question_vec, questions_vec)
        best_match_idx = np.argmax(similarities)
        
        # Umbral de similitud
        if similarities[0, best_match_idx] > 0.3:  # Ajusta este umbral según sea necesario
            return self.answers[best_match_idx]
        else:
            return None
    
    def respond(self, text):
        """Genera una respuesta basada en el texto de entrada."""
        # Verificar si el usuario quiere salir
        if any(word in text for word in ["salir", "adiós", "hasta luego", "terminar"]):
            return "¡Hasta luego! Ha sido un placer ayudarte."
        
        # Verificar si el usuario quiere ayuda
        if any(word in text for word in ["ayuda", "qué puedes hacer", "qué sabes"]):
            return "Puedo contarte sobre las características técnicas de este buggy de carreras. Pregúntame sobre su motor, velocidad, batería u otras especificaciones."
        
        # Buscar una respuesta en la base de conocimiento
        response = self.find_best_match(text)
        
        if response:
            return response
        else:
            # Respuestas predeterminadas si no se reconoce la pregunta
            default_responses = [
                "No estoy seguro de entenderte. ¿Podrías reformular la pregunta?",
                "No tengo información sobre eso. ¿Quieres que te cuente sobre el motor o la velocidad del coche?",
                "Interesante pregunta. Puedo contarte sobre las especificaciones técnicas del coche, como su motor, batería o velocidad.",
                "No estoy seguro de entender. ¿Te gustaría saber sobre alguna característica específica del coche?"
            ]
            return random.choice(default_responses)
    
    def run(self):
        """Ejecuta el asistente de voz."""
        self.speak("¡Hola! Soy el asistente del Buggy de Carreras RC. ¿En qué puedo ayudarte hoy?")
        
        while True:
            text = self.listen()
            
            if text:
                if any(word in text for word in ["salir", "adiós", "hasta luego"]):
                    self.speak("¡Hasta luego! Que tengas un gran día.")
                    break
                    
                response = self.respond(text)
                self.speak(response)
            else:
                self.speak("No te he entendido. ¿Podrías repetir, por favor?")

if __name__ == "__main__":
    try:
        assistant = CarVoiceAssistant()
        assistant.run()
    except KeyboardInterrupt:
        print("\n¡Hasta luego!")
    except Exception as e:
        print(f"Se produjo un error: {e}")
