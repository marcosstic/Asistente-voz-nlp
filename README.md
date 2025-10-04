# Asistente de Voz con NLP para Ficha Técnica de Vehículo RC

Este proyecto es un asistente de voz inteligente diseñado para proporcionar información técnica sobre un coche de carreras a control remoto. Utiliza técnicas de Procesamiento de Lenguaje Natural (NLP) para comprender las preguntas del usuario y responder de manera coherente.

## Motivación del Proyecto

El objetivo principal es demostrar la aplicación práctica de un modelo de Machine Learning simple (TF-IDF con Similitud de Coseno) en un sistema interactivo. Este proyecto sirve como un portafolio para exhibir habilidades en Python, NLP y la arquitectura de software de un sistema de IA conversacional básico.

## Demo Rápida

*(Opcional: Puedes grabar un GIF corto o un video mostrando cómo funciona y añadirlo aquí para un mayor impacto visual)*

## Stack Tecnológico

*   **Lenguaje**: Python 3
*   **Machine Learning / NLP**:
    *   `scikit-learn`: Para la vectorización de texto (TF-IDF) y el cálculo de similitud.
    *   `numpy`: Para operaciones numéricas eficientes.
*   **Reconocimiento de Voz**: `SpeechRecognition` (utilizando la API de Google).
*   **Síntesis de Voz (TTS)**: `pyttsx3`.

---

## ¿Cómo Funciona? El Flujo de Machine Learning

El núcleo de este asistente no es un sistema de reglas `if-else`, sino un modelo de NLP que encuentra la respuesta más relevante a una pregunta abierta. El proceso es el siguiente:

1.  **Corpus de Conocimiento**: Se define un conjunto de preguntas y respuestas canónicas. Estas forman la "base de conocimiento" del asistente.
2.  **Vectorización con TF-IDF (`TfidfVectorizer`)**:
    *   Cada pregunta del corpus se transforma en un vector numérico.
    *   **TF-IDF (Term Frequency-Inverse Document Frequency)** es una técnica que asigna un "peso" a cada palabra en función de su importancia en el corpus. Las palabras comunes como "qué" o "es" reciben un peso bajo, mientras que las palabras clave como "motor" o "velocidad" reciben un peso alto.
    *   El resultado es una matriz donde cada fila representa una pregunta y cada columna una palabra única del vocabulario.

3.  **Entrada del Usuario (Inferencia)**:
    *   Cuando un usuario hace una pregunta, esta también se transforma en un vector TF-IDF utilizando el mismo vocabulario aprendido en el paso anterior.

4.  **Cálculo de Similitud de Coseno (`cosine_similarity`)**:
    *   Para encontrar la mejor respuesta, el sistema calcula la similitud del coseno entre el vector de la pregunta del usuario y todos los vectores de las preguntas del corpus.
    *   La similitud de coseno mide el ángulo entre dos vectores. Un ángulo pequeño (cercano a 0 grados) significa una alta similitud (valor cercano a 1), indicando que las preguntas son semánticamente parecidas.

5.  **Selección de la Respuesta**:
    *   El sistema identifica la pregunta del corpus con la mayor puntuación de similitud.
    *   Si esta puntuación supera un umbral de confianza (en este caso, 0.3), se devuelve la respuesta asociada. De lo contrario, el asistente indica que no ha entendido la pregunta.

Este enfoque es robusto porque puede manejar variaciones en la forma en que el usuario hace una pregunta, sin necesidad de programar cada posible variante a mano.

---

## Instalación y Uso

### Requisitos

*   Python 3.7 o superior
*   Un micrófono y altavoces

### Pasos para la Instalación

1.  **Clonar el repositorio:**
    ```bash
    git clone [URL-DE-TU-REPOSITORIO]
    cd [NOMBRE-DEL-REPOSITORIO]
    ```

2.  **Crear y activar un entorno virtual (recomendado):**
    ```bash
    # En Windows
    python -m venv venv
    .\venv\Scripts\activate

    # En macOS/Linux
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Instalar las dependencias:**
    ```bash
    pip install -r requirements.txt
    ```

### Ejecución

Para iniciar el asistente, simplemente ejecuta el siguiente comando en tu terminal:
```bash
python car_assistant.py
```

El asistente te saludará y estará listo para responder preguntas como:
*   *"¿Qué tipo de motor tiene?"*
*   *"Háblame de su velocidad máxima."*
*   *"¿Qué batería utiliza?"*

Para detener el asistente, di "adiós" o presiona `Ctrl+C` en la terminal.

## Futuras Mejoras

*   **Migración a un modelo de reconocimiento de voz offline** (ej. Vosk) para mayor privacidad y rendimiento.
*   **Expandir la base de conocimiento** para cubrir más temas.
*   **Implementación de un modelo de Deep Learning** (ej. Transformers) para una comprensión del lenguaje más avanzada.
*   **Despliegue en una Raspberry Pi** para un dispositivo físico dedicado.
