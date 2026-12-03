import tkinter as tk
import os
from tkinter import ttk
import webbrowser
from PIL import Image, ImageTk

# -----------------------------------------------------------------------------
# DATOS DEL GLOSARIO IBM (20 CONCEPTOS)
# -----------------------------------------------------------------------------
CONCEPTOS_IBM = [
    {
        "titulo": "1. Aprendizaje automático (Machine Learning)",
        "definicion": "Subconjunto de la IA que se ocupa de los algoritmos capaces de 'aprender' patrones en los datos de entrenamiento para hacer inferencias sobre datos nuevos sin programación explícita.",
        "fuente": "https://www.ibm.com/mx-es/think/topics/machine-learning"
    },
    {
        "titulo": "2. Aprendizaje profundo (Deep Learning)",
        "definicion": "Subconjunto del machine learning basado en redes neuronales de múltiples capas (más de tres) inspiradas en el cerebro humano.",
        "fuente": "https://www.ibm.com/es-es/think/topics/deep-learning"
    },
    {
        "titulo": "3. Red neuronal",
        "definicion": "Modelo que apila 'neuronas' artificiales en capas (entrada, ocultas, salida) y ajusta pesos/umbrales para asociar entradas con salidas.",
        "fuente": "https://www.ibm.com/es-es/think/topics/neural-networks"
    },
    {
        "titulo": "4. Ciencia de datos",
        "definicion": "Campo multidisciplinario que combina matemáticas, estadística, analítica avanzada e IA para extraer valor estratégico de los datos.",
        "fuente": "https://www.ibm.com/mx-es/think/topics/data-science"
    },
    {
        "titulo": "5. Modelo de IA",
        "definicion": "Programa entrenado con datos para reconocer patrones o tomar decisiones autónomas. Es el resultado de aplicar un algoritmo a los datos.",
        "fuente": "https://www.ibm.com/es-es/think/topics/ai-model"
    },
    {
        "titulo": "6. Datos de entrenamiento",
        "definicion": "Información base utilizada para enseñar a un modelo a predecir, clasificar o generar contenido de forma precisa y sin sesgos.",
        "fuente": "https://www.ibm.com/mx-es/think/topics/training-data"
    },
    {
        "titulo": "7. Modelo fundacional",
        "definicion": "Modelo masivo preentrenado con datos sin etiquetar que sirve como base adaptable para construir aplicaciones especializadas.",
        "fuente": "https://www.ibm.com/es-es/think/topics/foundation-models"
    },
    {
        "titulo": "8. Modelo de lenguaje grande (LLM)",
        "definicion": "Modelo fundacional basado en arquitecturas de transformadores, entrenado para comprender, resumir y generar texto en lenguaje natural.",
        "fuente": "https://www.ibm.com/mx-es/think/topics/large-language-models"
    },
    {
        "titulo": "9. IA agéntica",
        "definicion": "Infraestructura de IA con alto grado de autonomía, capaz de planificar estrategias de múltiples pasos y adaptarse en tiempo real.",
        "fuente": "https://www.ibm.com/es-es/think/topics/agentic-ai"
    },
    {
        "titulo": "10. Agente de IA",
        "definicion": "Componente autónomo que ejecuta tareas diseñando sus propios flujos de trabajo e interactuando con herramientas externas.",
        "fuente": "https://www.ibm.com/mx-es/think/topics/ai-agents"
    },
    {
        "titulo": "11. Procesamiento de lenguaje natural (PLN)",
        "definicion": "Subcampo de la IA que une la lingüística computacional y el aprendizaje automático para interpretar y procesar texto o voz humana.",
        "fuente": "https://www.ibm.com/es-es/think/topics/natural-language-processing"
    },
    {
        "titulo": "12. Visión artificial",
        "definicion": "Capacidad tecnológica para extraer información interpretable a partir de vídeos, imágenes y entradas sensoriales visuales.",
        "fuente": "https://www.ibm.com/es-es/think/topics/computer-vision"
    },
    {
        "titulo": "13. Generación aumentada por recuperación (RAG)",
        "definicion": "Arquitectura que conecta modelos LLM con fuentes de conocimiento externas para generar respuestas fundamentadas y actualizadas.",
        "fuente": "https://www.ibm.com/es-es/think/topics/retrieval-augmented-generation"
    },
    {
        "titulo": "14. Automatización",
        "definicion": "Ejecución de procesos y flujos de trabajo mediante reglas tecnológicas para reducir al mínimo la intervención humana.",
        "fuente": "https://www.ibm.com/es-es/think/topics/automation"
    },
    {
        "titulo": "15. Modelo multimodal",
        "definicion": "Sistemas de IA capaces de procesar e integrar simultáneamente diversos tipos de datos como texto, imágenes, audio y vídeo.",
        "fuente": "https://www.ibm.com/es-es/think/topics/multimodal-ai"
    },
    {
        "titulo": "16. Autocodificador variacional (VAE)",
        "definicion": "Redes generativas compuestas por codificador y decodificador que representan el espacio latente de forma probabilística continua.",
        "fuente": "https://www.ibm.com/es-es/think/topics/variational-autoencoder"
    },
    {
        "titulo": "17. Modelo de difusión",
        "definicion": "Modelos generativos de imágenes que aprenden a revertir un proceso de degradación por ruido aleatorio para crear imágenes nítidas.",
        "fuente": "https://www.ibm.com/es-es/think/topics/diffusion-models"
    },
    {
        "titulo": "18. ML supervisado y no supervisado",
        "definicion": "El aprendizaje supervisado utiliza datos previamente etiquetados; el no supervisado busca patrones y agrupaciones en datos sin etiquetar.",
        "fuente": "https://www.ibm.com/mx-es/think/topics/supervised-vs-unsupervised-learning"
    },
    {
        "titulo": "19. Aprendizaje por refuerzo",
        "definicion": "Entrenamiento donde un agente autónomo toma decisiones por ensayo y error en un entorno, optimizándose mediante recompensas y castigos.",
        "fuente": "https://www.ibm.com/es-es/think/topics/reinforcement-learning"
    },
    {
        "titulo": "20. Ajuste fino (Fine-tuning)",
        "definicion": "Técnica de aprendizaje por transferencia que reentrena un modelo base preentrenado usando un conjunto de datos más pequeño y especializado.",
        "fuente": "https://www.ibm.com/mx-es/think/topics/fine-tuning"
    }
]

# -----------------------------------------------------------------------------
# DATOS DE LÍNEA DEL TIEMPO Y CUESTIONARIO
# -----------------------------------------------------------------------------
LINEA_TIEMPO_DATA = [
    ("1943", "McCulloch & Pitts", "Modelo matemático de la neurona artificial."),
    ("1950", "Alan Turing", "Prueba de Turing para evaluar el comportamiento inteligente."),
    ("1956", "John McCarthy", "Nacimiento formal del término 'Inteligencia Artificial' en Dartmouth."),
    ("1958", "Frank Rosenblatt", "Primer programa de IA (Perceptrón)."),
    ("1960 - 1970", "Primeros Avances", "Programas que resuelven problemas simbólicos y juegan ajedrez."),
    ("1970 - 1980", "Primer Invierno de IA", "Reducción de financiamiento debido a expectativas no cumplidas."),
    ("1980 - 1990", "Sistemas Expertos", "Resurgimiento comercial basado en reglas de conocimiento."),
    ("1997", "Deep Blue (IBM)", "La supercomputadora derrota al campeón Garry Kasparov."),
    ("2000 - 2010", "Big Data & ML", "Crecimiento del almacenamiento de datos y capacidad de cómputo."),
    ("2010 - Presente", "Deep Learning & Generativa", "Consolidación de redes profundas y modelos como GPT y DALL-E.")
]

PREGUNTAS_QUIZ = [
    {
        "pregunta": "1. ¿En qué año presentaron McCulloch & Pitts el primer modelo matemático de la neurona artificial?",
        "opciones": ["A) 1943", "B) 1950", "C) 1956", "D) 1960"],
        "correcta": 0
    },
    {
        "pregunta": "2. ¿Quién propuso en 1950 una prueba histórica para evaluar la capacidad de comportamiento inteligente de una máquina?",
        "opciones": ["A) John McCarthy", "B) Alan Turing", "C) Frank Rosenblatt", "D) Garry Kasparov"],
        "correcta": 1
    },
    {
        "pregunta": "3. ¿En qué evento y año nació oficialmente el término 'Inteligencia Artificial' asignado por John McCarthy?",
        "opciones": ["A) En 1943 en el MIT", "B) En 1956 en la Conferencia de Dartmouth", "C) En 1958 por IBM", "D) En 1997 en ajedrez"],
        "correcta": 1
    },
    {
        "pregunta": "4. ¿Qué modelo fue desarrollado por Frank Rosenblatt en 1958 como uno de los primeros algoritmos de red neuronal?",
        "opciones": ["A) Deep Blue", "B) ChatGPT", "C) El Perceptrón", "D) Sistema Experto"],
        "correcta": 2
    },
    {
        "pregunta": "5. ¿Qué caracterizó al denominado 'Primer Invierno de la IA' durante los años 1970 y 1980?",
        "opciones": ["A) Súper avance en chips silicon", "B) Creación de androides", "C) Reducción drástica de financiamiento e interés", "D) El nacimiento del Deep Learning"],
        "correcta": 2
    },
    {
        "pregunta": "6. ¿Qué tecnología impulsó el resurgimiento comercial de la IA en la década de 1980?",
        "opciones": ["A) Modelos Multimodales", "B) Sistemas Expertos basados en reglas", "C) Redes Generativas", "D) Algoritmos Cuánticos"],
        "correcta": 1
    },
    {
        "pregunta": "7. En 1997, la supercomputadora Deep Blue de IBM marcó un hito derrotando a qué campeón mundial de ajedrez:",
        "opciones": ["A) Anatoly Karpov", "B) Garry Kasparov", "C) Magnus Carlsen", "D) Bobby Fischer"],
        "correcta": 1
    },
    {
        "pregunta": "8. ¿Qué factor clave aceleró el desarrollo del Machine Learning entre los años 2000 y 2010?",
        "opciones": ["A) La llegada del Big Data y mayor potencia de cómputo", "B) La física cuántica", "C) La invención de la imprenta", "D) Los silogismos griegos"],
        "correcta": 0
    },
    {
        "pregunta": "9. ¿Qué arquitectura y tendencia ha dominado el campo de la IA desde 2010 hasta la actualidad?",
        "opciones": ["A) Aprendizaje simbólico", "B) Cintas magnéticas", "C) Deep Learning y modelos generativos (GPT, DALL-E)", "D) Invierno prolongado"],
        "correcta": 2
    },
    {
        "pregunta": "10. ¿Cuál fue el primer modelo numérico precursor de las redes neuronales según la cronología?",
        "opciones": ["A) El modelo de neurona artificial (1943)", "B) La prueba de Turing (1950)", "C) Deep Blue (1997)", "D) Generación RAG (2020)"],
        "correcta": 0
    }
]

DISCIPLINAS_DATA = [
    ("Filosofía", "Aristóteles (300 a.C.) estableció las bases del pensamiento racional con silogismos lógicos."),
    ("Matemáticas", "Aporta el razonamiento lógico mediante algoritmos y modelos cuantitativos de probabilidad."),
    ("Psicología", "Concibe la mente como un sistema de procesamiento de información (psicología cognitiva)."),
    ("Computación", "Suministra la infraestructura física (hardware) y lógica (software) para ejecutar modelos de IA."),
    ("Lingüística", "Da origen al Procesamiento del Lenguaje Natural (PLN) para la interacción humano-máquina."),
    ("Economía", "Proporciona teoría de decisiones, juegos y procesos de Markov para actuar bajo incertidumbre."),
    ("Neurociencia", "Aporta el estudio biológico del cerebro para emular sintéticamente la red neuronal.")
]

CLASIFICACION_DATA = [
    {
        "btn_label": "🔹 IA Débil o Estrecha",
        "tipo": "1. IA Débil o Estrecha (Narrow AI)",
        "desc": "Sistemas enfocados en realizar una sola tarea con alta precisión. No poseen conciencia ni comprensión general.",
        "caso": "Caso de Estudio: Google Traductor",
        "detalles": "Utiliza redes neuronales (GNMT), reconocimiento óptico de caracteres y procesamiento de lenguaje natural.",
        "imagen": "ia_debil.jpg"
    },
    {
        "btn_label": "⚡ IA Fuerte o General",
        "tipo": "2. IA Fuerte o General (AGI)",
        "desc": "Sistemas hipotéticos con capacidad cognitiva equivalente a la humana, capaces de aprender y resolver cualquier problema sin entrenamiento previo.",
        "caso": "Caso de Estudio: J.A.R.V.I.S. (Ficción Marvel)",
        "detalles": "Asistente con razonamiento autónomo, adaptabilidad a cualquier dominio y comunicación fluida en lenguaje natural.",
        "imagen": "ia_fuerte.jpg"
    },
    {
        "btn_label": "🧠 IA Superinteligente",
        "tipo": "3. IA Superinteligente",
        "desc": "Categoría especulativa de sistemas que superarían holgadamente la inteligencia, creatividad y autoconciencia humana.",
        "caso": "Caso de Estudio: Androides de Detroit: Become Human",
        "detalles": "Modelos como Connor, Kara y Markus que despliegan razonamiento deductivo, empatía sintética e intencionalidad propia.",
        "imagen": "ia_superinteligente.jpg"
    }
]

# -----------------------------------------------------------------------------
# DATOS DE ALGORITMOS DE BÚSQUEDA
# -----------------------------------------------------------------------------
BUSQUEDA_DEFINICION = (
    "Un algoritmo de búsqueda es un procedimiento finito y ordenado de pasos que permite "
    "localizar un elemento dentro de un conjunto de datos, o comprobar que dicho elemento "
    "no existe. El conjunto de datos puede ser un arreglo, una lista, un árbol, una tabla "
    "o un grafo. Como resultado, el algoritmo devuelve normalmente la posición del elemento, "
    "el elemento mismo o una indicación de que no fue encontrado."
)

BUSQUEDA_ELEMENTOS = [
    ("Conjunto de datos", "La colección donde se busca (arreglo, lista, árbol, grafo, etc.)."),
    ("Clave u objetivo", "El dato que se quiere encontrar."),
    ("Condición de los datos", "Si el conjunto está ordenado o no, lo cual determina qué algoritmo se puede usar."),
    ("Criterio de comparación", "La regla para decidir si un elemento coincide con la clave o si es mayor o menor que ella."),
    ("Estrategia de recorrido", "La forma de avanzar por los datos (uno por uno, dividiendo a la mitad, por saltos, etc.)."),
    ("Condición de término", "Cuándo termina la búsqueda, ya sea porque se encontró el elemento o porque no quedan más datos por revisar."),
    ("Resultado", "La posición del elemento, el elemento mismo, o un aviso de que no existe (por ejemplo, el valor -1)."),
]

BUSQUEDA_EJEMPLO_INTRO = (
    "Buscar la receta del \"Mole poblano\" en un recetario de cocina mexicana cuyas recetas "
    "están ordenadas alfabéticamente, usando búsqueda binaria."
)

BUSQUEDA_CLAVE = "Mole poblano"

BUSQUEDA_RECETAS = [
    "Birria",
    "Chilaquiles",
    "Cochinita pibil",
    "Enchiladas",
    "Guacamole",
    "Menudo",
    "Mole poblano",
    "Pozole",
]

BUSQUEDA_PASOS = [
    ("Paso 1 · Posición 3: Enchiladas",
     "Se revisa la receta de la mitad (posición 3): Enchiladas. Como \"Mole poblano\" va después de "
     "\"Enchiladas\" en el orden alfabético, se descarta la primera mitad y la búsqueda continúa "
     "en las posiciones 4 a 7."),
    ("Paso 2 · Posición 5: Menudo",
     "Se revisa la receta de la mitad de ese tramo (posición 5): Menudo. \"Mole poblano\" va después "
     "de \"Menudo\", por lo que se descartan también las posiciones 4 y 5 y quedan las posiciones 6 y 7."),
    ("Paso 3 · Posición 6: Mole poblano",
     "Se revisa la posición 6: Mole poblano. El nombre coincide con la clave, la búsqueda termina y "
     "el resultado es la posición 6."),
]

BUSQUEDA_IDENTIFICACION = [
    ("Conjunto de datos", "El recetario con las 8 recetas (posiciones 0 a 7)"),
    ("Clave", "La receta \"Mole poblano\""),
    ("Condición de los datos", "Ordenados alfabéticamente"),
    ("Criterio de comparación", "Comparar el nombre buscado con el de la receta de la mitad (igual, va antes o va después en el orden alfabético)"),
    ("Estrategia de recorrido", "Dividir el tramo a la mitad y descartar la parte donde no puede estar la clave"),
    ("Condición de término", "El nombre de la receta de la mitad es igual a la clave, o ya no quedan recetas por revisar"),
    ("Resultado", "Posición 6 (si no existiera, se devolvería -1)"),
]

BUSQUEDA_CLASIFICACION = [
    ("🔀 Según cómo recorren los datos", [
        ("Secuencial",
         "Recorre la lista elemento por elemento y no requiere datos ordenados.",
         "Búsqueda lineal y lineal con centinela."),
        ("Por intervalos",
         "Requiere datos ordenados y divide el espacio de búsqueda en cada paso.",
         "Binaria, ternaria, por saltos, de interpolación, exponencial y de Fibonacci."),
    ]),
    ("🧭 Según la información que usan", [
        ("No informados (ciega)",
         "No usan información extra del problema y exploran de forma sistemática.",
         "Búsqueda en amplitud (BFS), en profundidad (DFS) y de costo uniforme."),
        ("Informados",
         "Usan información del problema, mediante una heurística, para guiar la búsqueda hacia la meta.",
         "Búsqueda voraz (primero el mejor) y A*."),
        ("Heurística",
         "Función que estima qué tan cerca está un estado de la meta; es la base de la búsqueda informada.",
         ""),
    ]),
    ("📈 Según la forma de mejorar la solución", [
        ("Local",
         "Parte de una solución y se mueve a una vecina mejor, sin guardar el camino recorrido.",
         "Ascenso de colina y temple simulado."),
        ("Evolutivos",
         "Inspirados en la evolución natural, una población de soluciones mejora con selección, cruce y mutación.",
         "Algoritmos genéticos."),
    ]),
]

BUSQUEDA_IA = (
    "La inteligencia artificial se utiliza en los algoritmos de búsqueda para encontrar soluciones "
    "de forma más rápida e inteligente, sobre todo cuando el espacio de búsqueda es tan grande que "
    "revisar todas las opciones sería impráctico. En lugar de explorar a ciegas, los algoritmos "
    "informados como A* o la búsqueda voraz emplean una heurística, es decir, una función que estima "
    "qué tan cerca está cada opción de la meta, lo que permite descartar caminos poco prometedores y "
    "reducir el tiempo de cómputo. La IA también aporta técnicas como el ascenso de colina y el temple "
    "simulado, que mejoran una solución paso a paso moviéndose hacia vecinas mejores, y los algoritmos "
    "genéticos, que imitan la evolución natural mediante selección, cruce y mutación para optimizar una "
    "población de soluciones. Estas estrategias se aplican en problemas reales como la planificación de "
    "rutas en mapas y GPS, la inteligencia de los videojuegos, la robótica, los motores de búsqueda en "
    "internet y los sistemas de recomendación, donde además el aprendizaje automático permite que los "
    "propios algoritmos aprendan a mejorar sus heurísticas con la experiencia."
)

HERRAMIENTAS_DATA = [
    {"nombre": "Google Gemini", "cat": "Texto y Multimodal", "url": "https://gemini.google.com"},
    {"nombre": "ChatGPT", "cat": "Texto y Conversacional", "url": "https://chatgpt.com"},
    {"nombre": "Claude", "cat": "Texto y Análisis Razonado", "url": "https://claude.ai"},
    {"nombre": "Midjourney", "cat": "Generación de Imagen", "url": "https://www.midjourney.com"},
    {"nombre": "DALL-E 3", "cat": "Generación de Imagen", "url": "https://openai.com/dall-e-3"},
    {"nombre": "GitHub Copilot", "cat": "Asistente de Código", "url": "https://github.com/features/copilot"}
]


# -----------------------------------------------------------------------------
# DATOS DE MI PROYECTO Y REDES NEURONALES
# -----------------------------------------------------------------------------
RN_DEFINICION = (
    "Una red neuronal artificial es un modelo de aprendizaje automático inspirado en el cerebro "
    "humano. Está formada por \"neuronas\" artificiales organizadas en capas que reciben datos, "
    "realizan cálculos y producen un resultado. Durante el entrenamiento ajusta los pesos de sus "
    "conexiones para reducir sus errores y así aprende patrones a partir de ejemplos."
)

RN_FUNCIONAMIENTO = [
    ("1. Capa de entrada", "Recibe los datos, por ejemplo los pixeles de una imagen."),
    ("2. Capas ocultas", "Multiplican las entradas por pesos, las suman y aplican una función de activación para detectar patrones."),
    ("3. Capa de salida", "Entrega el resultado, por ejemplo la probabilidad de cada categoría."),
    ("4. Entrenamiento", "Compara la predicción con la respuesta correcta y corrige los pesos mediante retropropagación."),
]

RN_TIPOS = [
    ("Perceptrón", "La forma más sencilla: una sola neurona que separa datos en dos clases."),
    ("Perceptrón multicapa (MLP)", "Capas totalmente conectadas. Sirve para clasificación y predicción."),
    ("Convolucional (CNN)", "Usa filtros que detectan bordes y formas. Es muy utilizada con imágenes."),
    ("Recurrente (RNN)", "Conserva información de pasos anteriores. Se usa en texto, voz y series de tiempo."),
    ("Transformador", "Usa mecanismos de atención. Es la base de los modelos de lenguaje grandes."),
]

RN_USOS = [
    ("Visión artificial", "Reconocimiento de rostros, objetos y expresiones."),
    ("Lenguaje natural", "Traductores, asistentes virtuales y chatbots."),
    ("Salud", "Apoyo en el análisis de imágenes médicas."),
    ("Finanzas", "Detección de fraudes y análisis de riesgo."),
    ("Comercio electrónico", "Recomendación de productos."),
    ("Transporte", "Percepción del entorno en vehículos autónomos."),
]

PROYECTO_PROBLEMA = (
    "En las compras en línea la tienda no puede observar la reacción de la persona frente a un "
    "producto, como lo haría un vendedor en un establecimiento físico. Normalmente solo cuenta con "
    "señales indirectas, como clics, búsquedas, compras o reseñas."
)

PROYECTO_OBJETIVO = (
    "Desarrollar y evaluar un identificador de emociones, comparar la red neuronal convolucional "
    "(CNN) con otros modelos de aprendizaje automático y aplicar el resultado en una tienda en "
    "línea que estime el interés del usuario por cada producto."
)

PROYECTO_PASOS = [
    ("1. Datos", "463 imágenes de cinco emociones: 410 fotografías propias y 53 del proyecto de Machine Learning for Kids."),
    ("2. Red neuronal", "CNN programada con NumPy, con dos capas convolucionales acompañadas de pooling y 12,453 parámetros."),
    ("3. Reconocimiento", "La red clasifica el rostro como Feliz, Sorprendido, Neutral, Triste o Enojado."),
    ("4. Nivel de interés", "En MiTienda.online la emoción se convierte en un nivel del 1 al 5."),
    ("5. Carrito", "Los productos con nivel 4 o 5 se envían al carrito."),
]

PROYECTO_INTERES = [
    ("Emoción", "Nivel de interés", "¿Se envía al carrito?"),
    ("Feliz", "5", "Sí"),
    ("Sorprendido", "4", "Sí"),
    ("Neutral", "3", "No"),
    ("Triste", "2", "No"),
    ("Enojado", "1", "No"),
]

PROYECTO_RESULTADOS = [
    ("Modelo", "Exactitud", "Error"),
    ("MLP", "96.0 %", "4.0 %"),
    ("SVM", "95.6 %", "4.4 %"),
    ("Random Forest", "94.4 %", "5.6 %"),
    ("HOG + KNN", "94.2 %", "5.8 %"),
    ("CNN (NumPy)", "90.1 %", "9.9 %"),
    ("Azar (referencia)", "24.6 %", "75.4 %"),
]

PROYECTO_IMAGENES = [
    ("Pantalla principal de MiTienda.online", "proyecto_tienda.png"),
    ("Reconocimiento de la emoción y nivel de interés", "proyecto_emocion.png"),
    ("Carrito con los productos de nivel 4 o 5", "proyecto_carrito.png"),
    ("Curvas de entrenamiento de la CNN", "proyecto_curvas.png"),
    ("Matriz de confusión de la CNN", "proyecto_matriz.png"),
]

PROYECTO_LIMITES = (
    "• La validación cruzada puede ser optimista, porque las fotos tomadas en ráfaga son casi idénticas.\n"
    "• 463 imágenes son un conjunto pequeño y la mayoría son fotografías propias.\n"
    "• La iluminación, el ángulo, la cámara y el fondo pueden influir en la predicción.\n"
    "• Una expresión facial no revela con certeza lo que una persona siente ni su intención de compra.\n"
    "• La cámara debe usarse solo con consentimiento y el usuario debe tener la decisión final."
)


# -----------------------------------------------------------------------------
# BOTÓN OVALADO
# -----------------------------------------------------------------------------
class BotonOvalado(tk.Canvas):
    def __init__(
        self,
        parent,
        text,
        command=None,
        width=280,
        height=42,
        bg_color="#3b82f6",
        hover_color="#2563eb",
        text_color="#ffffff",
        font=("Segoe UI", 10, "bold")
    ):
        super().__init__(
            parent,
            width=width,
            height=height,
            bg=parent["bg"],
            highlightthickness=0
        )

        self.command = command
        self.bg_color = bg_color
        self.hover_color = hover_color
        self.text_color = text_color
        self.font = font
        self.w = width
        self.h = height
        self.text = text

        self.dibujar(self.bg_color)

        self.bind(
            "<Enter>",
            lambda e: self.dibujar(self.hover_color)
        )

        self.bind(
            "<Leave>",
            lambda e: self.dibujar(self.bg_color)
        )

        self.bind(
            "<Button-1>",
            lambda e: self.ejecutar()
        )

    def dibujar(self, color):
        self.delete("all")

        r = self.h // 2

        self.create_arc(
            (0, 0, 2 * r, self.h),
            start=90,
            extent=180,
            fill=color,
            outline=""
        )

        self.create_arc(
            (self.w - 2 * r, 0, self.w, self.h),
            start=270,
            extent=180,
            fill=color,
            outline=""
        )

        self.create_rectangle(
            (r, 0, self.w - r, self.h),
            fill=color,
            outline=""
        )

        self.create_text(
            self.w / 2,
            self.h / 2,
            text=self.text,
            fill=self.text_color,
            font=self.font
        )

    def ejecutar(self):
        if self.command:
            self.command()


# -----------------------------------------------------------------------------
# FRAME CON SCROLL
# -----------------------------------------------------------------------------
class FrameScrollable(tk.Frame):
    def __init__(self, container, bg="#ffffff", *args, **kwargs):
        super().__init__(container, bg=bg, *args, **kwargs)

        self.canvas = tk.Canvas(
            self,
            bg=bg,
            highlightthickness=0
        )

        self.scrollbar = tk.Scrollbar(
            self,
            orient="vertical",
            command=self.canvas.yview
        )

        self.content = tk.Frame(
            self.canvas,
            bg=bg
        )

        self.content.bind(
            "<Configure>",
            lambda e: self.canvas.configure(
                scrollregion=self.canvas.bbox("all")
            )
        )

        self.canvas.create_window(
            (0, 0),
            window=self.content,
            anchor="nw"
        )

        self.canvas.configure(
            yscrollcommand=self.scrollbar.set
        )

        self.canvas.pack(
            side="left",
            fill="both",
            expand=True
        )

        self.scrollbar.pack(
            side="right",
            fill="y"
        )


# -----------------------------------------------------------------------------
# APLICACIÓN
# -----------------------------------------------------------------------------
class AppDesktop:

    def __init__(self, root):

        self.root = root

        self.root.title(
            "Portal de Conocimiento en IA"
        )

        self.root.geometry(
            "1150x800"
        )

        self.root.configure(
            bg="#ffffff"
        )

        # HEADER
        header = tk.Frame(
            root,
            bg="#ffffff",
            pady=15,
            padx=25
        )

        header.pack(
            fill="x"
        )

        tk.Label(
            header,
            text="🧠 Plataforma Interactiva de Inteligencia Artificial",
            font=("Segoe UI", 18, "bold"),
            fg="#0284c7",
            bg="#ffffff"
        ).pack(
            anchor="w"
        )

        # ESTILO DE PESTAÑAS
        style = ttk.Style()

        style.theme_use("default")

        style.configure(
            "TNotebook",
            background="#0b0f19",
            borderwidth=0
        )

        style.configure(
            "TNotebook.Tab",
            background="#1e293b",
            foreground="#94a3b8",
            padding=[5, 8],
            font=("Segoe UI", 8, "bold")
        )

        style.map(
            "TNotebook.Tab",
            background=[
                ("selected", "#38bdf8")
            ],
            foreground=[
                ("selected", "#0b0f19")
            ]
        )

        self.notebook = ttk.Notebook(root)

        self.notebook.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=10
        )

        # PESTAÑAS
        self.crear_tab_linea_tiempo()
        self.crear_tab_conceptos_disciplinas()
        self.crear_tab_clasificacion()
        self.crear_tab_herramientas()
        self.crear_tab_glosario()
        self.crear_tab_etica()
        self.crear_tab_sistemas_inteligentes()
        self.crear_tab_algoritmos_busqueda()
        self.crear_tab_proyecto_redes()


    # -------------------------------------------------------------------------
    # MI PROYECTO Y REDES NEURONALES
    # -------------------------------------------------------------------------
    def crear_tab_proyecto_redes(self):

        tab = tk.Frame(self.notebook, bg="#ffffff")
        self.notebook.add(tab, text="🧬 Mi Proyecto y Redes")

        scroll = FrameScrollable(tab)
        scroll.pack(fill="both", expand=True, padx=10, pady=10)
        c = scroll.content

        def titulo(texto, tam=14, color="#0284c7"):
            tk.Label(
                c, text=texto, font=("Segoe UI", tam, "bold"),
                fg=color, bg="#ffffff"
            ).pack(anchor="w", padx=20, pady=(20, 8))

        titulo("🧠 Redes Neuronales", 18)
        self._agregar_caja_sistemas(c, "📘 ¿Qué son?", RN_DEFINICION)

        titulo("⚙️ ¿Cómo funcionan?")
        for nombre, desc in RN_FUNCIONAMIENTO:
            self._agregar_item_sistema(c, nombre, desc)

        titulo("🗂️ Tipos principales")
        for nombre, desc in RN_TIPOS:
            self._agregar_item_sistema(c, nombre, desc)

        titulo("🚀 Usos")
        for nombre, desc in RN_USOS:
            self._agregar_item_sistema(c, nombre, desc)

        titulo("🛍️ Mi proyecto: reconocimiento de emociones en MiTienda.online", 18)
        self._agregar_caja_sistemas(c, "❓ Problema", PROYECTO_PROBLEMA)
        self._agregar_caja_sistemas(c, "🎯 Objetivo", PROYECTO_OBJETIVO)

        titulo("🔧 ¿Cómo usé la red neuronal en mi app?")
        for nombre, desc in PROYECTO_PASOS:
            self._agregar_item_sistema(c, nombre, desc)

        titulo("😊 De la emoción al carrito")
        self._agregar_tabla(c, PROYECTO_INTERES)

        titulo("📊 Resultados (validación cruzada: 5 particiones × 3 repeticiones)")
        self._agregar_tabla(c, PROYECTO_RESULTADOS)
        self._agregar_caja_sistemas(
            c, "🔍 Interpretación",
            "Todos los modelos superaron ampliamente el azar. El MLP obtuvo la mayor exactitud "
            "(96.0 %) y la CNN alcanzó 90.1 %. Un modelo más complejo no garantiza un mejor resultado."
        )

        titulo("🖼️ Evidencias del proyecto")
        self.imagenes_proyecto = []

        for pie, archivo in PROYECTO_IMAGENES:
            tk.Label(
                c, text=pie, font=("Segoe UI", 11, "bold"),
                fg="#b45309", bg="#ffffff"
            ).pack(pady=(12, 4))

            try:
                imagen = Image.open(archivo)
                imagen.thumbnail((900, 600), Image.Resampling.LANCZOS)
                imagen_tk = ImageTk.PhotoImage(imagen)
                self.imagenes_proyecto.append(imagen_tk)
                tk.Label(c, image=imagen_tk, bg="#ffffff").pack(pady=(0, 10))

            except Exception as e:
                tk.Label(
                    c, text=f"📌 No se encontró '{archivo}'.\n({e})",
                    font=("Segoe UI", 10, "italic"),
                    fg="#b45309", bg="#ffffff"
                ).pack(pady=10)

        self._agregar_caja_sistemas(c, "⚠️ Límites y privacidad", PROYECTO_LIMITES)

    def _agregar_tabla(self, parent, filas):

        tabla = tk.Frame(parent, bg="#ffffff")
        tabla.pack(fill="x", padx=10, pady=4)

        for r, fila in enumerate(filas):
            for col, texto in enumerate(fila):
                encabezado = (r == 0)
                tk.Label(
                    tabla, text=texto,
                    font=("Segoe UI", 10, "bold" if encabezado else "normal"),
                    fg="#ffffff" if encabezado else "#111827",
                    bg="#0284c7" if encabezado else ("#f1f5f9" if r % 2 else "#e2e8f0"),
                    padx=12, pady=7
                ).grid(row=r, column=col, sticky="nsew", padx=1, pady=1)

        for col in range(len(filas[0])):
            tabla.grid_columnconfigure(col, weight=1, uniform="tabla")


    # -------------------------------------------------------------------------
    # ALGORITMOS DE BÚSQUEDA
    # -------------------------------------------------------------------------
    def crear_tab_algoritmos_busqueda(self):

        tab = tk.Frame(self.notebook, bg="#ffffff")
        self.notebook.add(tab, text="🔎 Algoritmos de Búsqueda")

        scroll = FrameScrollable(tab)
        scroll.pack(fill="both", expand=True, padx=10, pady=10)
        c = scroll.content

        def subtitulo(texto, pady=(20, 8)):
            tk.Label(
                c,
                text=texto,
                font=("Segoe UI", 14, "bold"),
                fg="#0284c7",
                bg="#ffffff"
            ).pack(anchor="w", padx=20, pady=pady)

        tk.Label(
            c,
            text="🔎 Algoritmos de Búsqueda",
            font=("Segoe UI", 18, "bold"),
            fg="#0284c7",
            bg="#ffffff"
        ).pack(anchor="w", padx=20, pady=(10, 5))

        # a) Definición
        self._agregar_caja_sistemas(
            c, "📘 a) Algoritmo de búsqueda", BUSQUEDA_DEFINICION
        )

        # b) Elementos
        subtitulo("🧩 b) Elementos que intervienen en un algoritmo de búsqueda")
        for titulo, desc in BUSQUEDA_ELEMENTOS:
            self._agregar_item_sistema(c, titulo, desc)

        # c) Ejemplo: receta de mole
        subtitulo("🍲 c) Ejemplo: buscar la receta de un mole")
        self._agregar_caja_sistemas(c, "Planteamiento", BUSQUEDA_EJEMPLO_INTRO)

        tabla_rec = tk.Frame(c, bg="#ffffff")
        tabla_rec.pack(fill="x", padx=10, pady=(8, 4))

        for col, texto in enumerate(("Posición", "Receta")):
            tk.Label(
                tabla_rec, text=texto,
                font=("Segoe UI", 10, "bold"),
                fg="#ffffff", bg="#0284c7",
                padx=12, pady=8, anchor="w"
            ).grid(row=0, column=col, sticky="nsew", padx=1, pady=1)

        for pos, receta in enumerate(BUSQUEDA_RECETAS, start=1):
            es_clave = (receta == BUSQUEDA_CLAVE)
            fondo = "#fde68a" if es_clave else ("#f1f5f9" if pos % 2 else "#e2e8f0")
            marca = "  ◀ clave buscada" if es_clave else ""
            tk.Label(
                tabla_rec, text=str(pos - 1),
                font=("Segoe UI", 10, "bold"),
                fg="#111827", bg=fondo,
                padx=12, pady=6, anchor="w"
            ).grid(row=pos, column=0, sticky="nsew", padx=1, pady=1)
            tk.Label(
                tabla_rec, text=receta + marca,
                font=("Segoe UI", 10, "bold" if es_clave else "normal"),
                fg="#b45309" if es_clave else "#111827", bg=fondo,
                padx=12, pady=6, anchor="w"
            ).grid(row=pos, column=1, sticky="nsew", padx=1, pady=1)

        tabla_rec.grid_columnconfigure(0, weight=1, uniform="rec")
        tabla_rec.grid_columnconfigure(1, weight=4, uniform="rec")

        subtitulo("Desarrollo paso a paso", pady=(15, 8))
        for titulo, desc in BUSQUEDA_PASOS:
            self._agregar_item_sistema(c, titulo, desc)

        subtitulo("Identificación de los elementos en el ejemplo", pady=(15, 8))

        tabla_id = tk.Frame(c, bg="#ffffff")
        tabla_id.pack(fill="x", padx=10, pady=4)

        for col, texto in enumerate(("Elemento", "En el ejemplo")):
            tk.Label(
                tabla_id, text=texto,
                font=("Segoe UI", 10, "bold"),
                fg="#ffffff", bg="#0284c7",
                padx=12, pady=8, anchor="w"
            ).grid(row=0, column=col, sticky="nsew", padx=1, pady=1)

        for r, (elemento, ejemplo) in enumerate(BUSQUEDA_IDENTIFICACION, start=1):
            fondo = "#f1f5f9" if r % 2 else "#e2e8f0"
            tk.Label(
                tabla_id, text=elemento,
                font=("Segoe UI", 10, "bold"),
                fg="#b45309", bg=fondo,
                padx=12, pady=8, anchor="w", justify="left"
            ).grid(row=r, column=0, sticky="nsew", padx=1, pady=1)
            tk.Label(
                tabla_id, text=ejemplo,
                font=("Segoe UI", 10),
                fg="#111827", bg=fondo,
                padx=12, pady=8, anchor="w", justify="left",
                wraplength=640
            ).grid(row=r, column=1, sticky="nsew", padx=1, pady=1)

        tabla_id.grid_columnconfigure(0, weight=1, uniform="ident")
        tabla_id.grid_columnconfigure(1, weight=3, uniform="ident")

        # d) Clasificación
        subtitulo("🗂️ d) Clasificación de algoritmos de búsqueda", pady=(25, 8))

        for categoria, items in BUSQUEDA_CLASIFICACION:
            tk.Label(
                c,
                text=categoria,
                font=("Segoe UI", 12, "bold"),
                fg="#b45309",
                bg="#ffffff"
            ).pack(anchor="w", padx=20, pady=(12, 4))

            for nombre, desc, ejemplos in items:
                tarjeta = tk.Frame(c, bg="#f1f5f9", padx=18, pady=12)
                tarjeta.pack(fill="x", padx=10, pady=4)

                tk.Label(
                    tarjeta, text=nombre,
                    font=("Segoe UI", 11, "bold"),
                    fg="#0284c7", bg="#f1f5f9"
                ).pack(anchor="w", pady=(0, 4))

                tk.Label(
                    tarjeta, text=desc,
                    font=("Segoe UI", 10),
                    fg="#111827", bg="#f1f5f9",
                    wraplength=980, justify="left", anchor="w"
                ).pack(fill="x")

                if ejemplos:
                    tk.Label(
                        tarjeta, text=f"Ejemplos: {ejemplos}",
                        font=("Segoe UI", 10, "italic"),
                        fg="#334155", bg="#f1f5f9",
                        wraplength=980, justify="left", anchor="w"
                    ).pack(fill="x", pady=(4, 0))

        # IA y búsqueda
        self._agregar_caja_sistemas(
            c, "🤖 La inteligencia artificial en los algoritmos de búsqueda", BUSQUEDA_IA
        )

        # Infografía
        subtitulo("🖼️ Infografía", pady=(25, 8))

        try:
            ruta_imagen = os.path.join(
                os.path.dirname(os.path.abspath(__file__)),
                "algoritmosbusqueda.jpg"
            )

            img_original = Image.open(ruta_imagen)
            ancho_deseado = 900
            ratio = ancho_deseado / float(img_original.size[0])
            alto_deseado = int(float(img_original.size[1]) * ratio)

            img_resized = img_original.resize(
                (ancho_deseado, alto_deseado),
                Image.Resampling.LANCZOS
            )

            self.img_busqueda_tk = ImageTk.PhotoImage(img_resized)

            tk.Label(
                c, image=self.img_busqueda_tk, bg="#ffffff"
            ).pack(pady=(5, 20))

        except Exception as e:
            tk.Label(
                c,
                text=f"📌 Guarda la infografía como 'algoritmosbusqueda.jpg' en la carpeta del proyecto para visualizarla.\n({e})",
                font=("Segoe UI", 10, "italic"),
                fg="#b45309",
                bg="#ffffff",
                pady=20
            ).pack()


    # -------------------------------------------------------------------------
    # LÍNEA DEL TIEMPO
    # -------------------------------------------------------------------------
    def crear_tab_linea_tiempo(self):

        tab = tk.Frame(
            self.notebook,
            bg="#ffffff"
        )

        self.notebook.add(
            tab,
            text="⏳ Línea del Tiempo & Quiz"
        )

        scroll = FrameScrollable(tab)

        scroll.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        ruta_imagen = "linea_tiempo.jpg"

        try:

            img_original = Image.open(
                ruta_imagen
            )

            ancho_deseado = 980

            ratio = ancho_deseado / float(
                img_original.size[0]
            )

            alto_deseado = int(
                float(img_original.size[1]) * ratio
            )

            img_resized = img_original.resize(
                (ancho_deseado, alto_deseado),
                Image.Resampling.LANCZOS
            )

            self.img_linea_tiempo_tk = ImageTk.PhotoImage(
                img_resized
            )

            lbl_infografia = tk.Label(
                scroll.content,
                image=self.img_linea_tiempo_tk,
                bg="#ffffff"
            )

            lbl_infografia.pack(
                pady=(0, 15)
            )

        except Exception as e:

            lbl_error = tk.Label(
                scroll.content,
                text=f"📌 Guarda la imagen como '{ruta_imagen}' en tu directorio para ver el diseño gráfico.\n({e})",
                font=("Segoe UI", 10, "italic"),
                fg="#b45309",
                bg="#ffffff",
                pady=10
            )

            lbl_error.pack()

        tk.Label(
            scroll.content,
            text="📋 Cronología Histórica de la IA",
            font=("Segoe UI", 14, "bold"),
            fg="#0284c7",
            bg="#ffffff"
        ).pack(
            anchor="w",
            pady=(10, 10)
        )

        for ano, autor, evento in LINEA_TIEMPO_DATA:

            row = tk.Frame(
                scroll.content,
                bg="#f1f5f9",
                padx=15,
                pady=8
            )

            row.pack(
                fill="x",
                pady=3
            )

            tk.Label(
                row,
                text=ano,
                font=("Segoe UI", 11, "bold"),
                fg="#0284c7",
                bg="#f1f5f9",
                width=14,
                anchor="w"
            ).pack(
                side="left"
            )

            tk.Label(
                row,
                text=autor,
                font=("Segoe UI", 10, "bold"),
                fg="#b45309",
                bg="#f1f5f9",
                width=22,
                anchor="w"
            ).pack(
                side="left"
            )

            tk.Label(
                row,
                text=evento,
                font=("Segoe UI", 10),
                fg="#111827",
                bg="#f1f5f9",
                wraplength=600,
                justify="left"
            ).pack(
                side="left",
                fill="x",
                expand=True
            )

        quiz_box = tk.Frame(
            scroll.content,
            bg="#f1f5f9",
            padx=20,
            pady=20
        )

        quiz_box.pack(
            fill="x",
            pady=25
        )

        tk.Label(
            quiz_box,
            text="📝 Cuestionario de Evaluación: Línea del Tiempo (10 Preguntas)",
            font=("Segoe UI", 14, "bold"),
            fg="#b45309",
            bg="#f1f5f9"
        ).pack(
            anchor="w",
            pady=(0, 15)
        )

        self.respuestas_var = []

        for i, q in enumerate(PREGUNTAS_QUIZ):

            q_frame = tk.Frame(
                quiz_box,
                bg="#ffffff",
                padx=15,
                pady=10
            )

            q_frame.pack(
                fill="x",
                pady=6
            )

            tk.Label(
                q_frame,
                text=q["pregunta"],
                font=("Segoe UI", 11, "bold"),
                fg="#0284c7",
                bg="#ffffff",
                wraplength=900,
                justify="left"
            ).pack(
                anchor="w",
                pady=(0, 5)
            )

            var = tk.IntVar(
                value=-1
            )

            self.respuestas_var.append(
                var
            )

            for idx_opt, opt in enumerate(q["opciones"]):

                rb = tk.Radiobutton(
                    q_frame,
                    text=opt,
                    variable=var,
                    value=idx_opt,
                    bg="#ffffff",
                    fg="#e2e8f0",
                    selectcolor="#1e293b",
                    activebackground="#111827",
                    activeforeground="#38bdf8",
                    font=("Segoe UI", 10)
                )

                rb.pack(
                    anchor="w",
                    padx=10,
                    pady=1
                )

        self.lbl_resultado_quiz = tk.Label(
            quiz_box,
            text="",
            font=("Segoe UI", 12, "bold"),
            bg="#f1f5f9"
        )

        btn_evaluar = BotonOvalado(
            quiz_box,
            text="✅ Evaluar Cuestionario",
            command=self.evaluar_quiz,
            width=240,
            height=42,
            bg_color="#10b981",
            hover_color="#059669",
            text_color="#ffffff"
        )

        btn_evaluar.pack(
            pady=15
        )

        self.lbl_resultado_quiz.pack(
            pady=5
        )


    def evaluar_quiz(self):

        puntos = 0
        respondidas = 0

        for i, q in enumerate(PREGUNTAS_QUIZ):

            seleccion = self.respuestas_var[i].get()

            if seleccion != -1:

                respondidas += 1

                if seleccion == q["correcta"]:
                    puntos += 1

        if respondidas < len(PREGUNTAS_QUIZ):

            self.lbl_resultado_quiz.config(
                text=f"⚠️ Has respondido {respondidas} de 10 preguntas. Por favor responde todas para calcular tu puntuación.",
                fg="#b45309"
            )

        else:

            porcentaje = (puntos / 10) * 100

            if puntos >= 8:

                color = "#10b981"

                mensaje = (
                    f"🎉 ¡Excelente Trabajo! "
                    f"Obtuviste {puntos}/10 correctas "
                    f"({porcentaje:.0f}%)."
                )

            elif puntos >= 6:

                color = "#f59e0b"

                mensaje = (
                    f"👍 ¡Buen Intento! "
                    f"Obtuviste {puntos}/10 correctas "
                    f"({porcentaje:.0f}%). "
                    f"Puedes repasar la línea del tiempo."
                )

            else:

                color = "#ef4444"

                mensaje = (
                    f"📚 Obtuviste {puntos}/10 correctas "
                    f"({porcentaje:.0f}%). "
                    f"Revisa la cronología e inténtalo de nuevo."
                )

            self.lbl_resultado_quiz.config(
                text=mensaje,
                fg=color
            )


    # -------------------------------------------------------------------------
    # CONCEPTOS Y DISCIPLINAS
    # -------------------------------------------------------------------------
    def crear_tab_conceptos_disciplinas(self):

        tab = tk.Frame(
            self.notebook,
            bg="#ffffff"
        )

        self.notebook.add(
            tab,
            text="🎓 Conceptos y Disciplinas"
        )

        scroll = FrameScrollable(tab)

        scroll.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        box_conceptos = tk.Frame(
            scroll.content,
            bg="#f1f5f9",
            padx=20,
            pady=20
        )

        box_conceptos.pack(
            fill="x",
            pady=(0, 15)
        )

        tk.Label(
            box_conceptos,
            text="💡 Concepto de IA e Inteligencia",
            font=("Segoe UI", 14, "bold"),
            fg="#0284c7",
            bg="#f1f5f9"
        ).pack(
            anchor="w",
            pady=(0, 10)
        )

        tk.Label(
            box_conceptos,
            text="• Inteligencia: Capacidad mental para razonar, aprender de experiencias, resolver problemas y adaptarse a situaciones.",
            font=("Segoe UI", 11),
            fg="#111827",
            bg="#f1f5f9",
            justify="left"
        ).pack(
            anchor="w",
            pady=2
        )

        tk.Label(
            box_conceptos,
            text="• Inteligencia Artificial (IA): Disciplina orientada al diseño de sistemas computacionales capaces de realizar tareas que requieren razonamiento, aprendizaje y toma de decisiones autónomas.",
            font=("Segoe UI", 11),
            fg="#111827",
            bg="#f1f5f9",
            justify="left",
            wraplength=1000
        ).pack(
            anchor="w",
            pady=2
        )

        box_disc = tk.Frame(
            scroll.content,
            bg="#f1f5f9",
            padx=20,
            pady=20
        )

        box_disc.pack(
            fill="x"
        )

        tk.Label(
            box_disc,
            text="🌐 Campos y Disciplinas de la IA",
            font=("Segoe UI", 14, "bold"),
            fg="#0284c7",
            bg="#f1f5f9"
        ).pack(
            anchor="w",
            pady=(0, 10)
        )

        for disc, desc in DISCIPLINAS_DATA:

            f = tk.Frame(
                box_disc,
                bg="#ffffff",
                padx=10,
                pady=8
            )

            f.pack(
                fill="x",
                pady=4
            )

            tk.Label(
                f,
                text=f"• {disc}:",
                font=("Segoe UI", 11, "bold"),
                fg="#0284c7",
                bg="#ffffff"
            ).pack(
                side="left"
            )

            tk.Label(
                f,
                text=f" {desc}",
                font=("Segoe UI", 11),
                fg="#334155",
                bg="#ffffff",
                wraplength=800,
                justify="left"
            ).pack(
                side="left"
            )


    # -------------------------------------------------------------------------
    # CLASIFICACIÓN DE IA
    # -------------------------------------------------------------------------
    def crear_tab_clasificacion(self):

        tab = tk.Frame(
            self.notebook,
            bg="#ffffff"
        )

        self.notebook.add(
            tab,
            text="⚡ Clasificación de IA"
        )

        btn_bar = tk.Frame(
            tab,
            bg="#ffffff",
            pady=10
        )

        btn_bar.pack(
            fill="x"
        )

        for item in CLASIFICACION_DATA:

            btn = BotonOvalado(
                btn_bar,
                text=item["btn_label"],
                command=lambda i=item: self.mostrar_detalle_clasificacion(i),
                width=260,
                height=40,
                bg_color="#0284c7",
                hover_color="#0369a1",
                text_color="#ffffff"
            )

            btn.pack(
                side="left",
                padx=10,
                expand=True
            )

        self.scroll_clasificacion = FrameScrollable(tab)

        self.scroll_clasificacion.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        self.mostrar_detalle_clasificacion(
            CLASIFICACION_DATA[0]
        )


    def mostrar_detalle_clasificacion(self, item):

        for widget in self.scroll_clasificacion.content.winfo_children():
            widget.destroy()

        card = tk.Frame(
            self.scroll_clasificacion.content,
            bg="#f1f5f9",
            padx=20,
            pady=15
        )

        card.pack(
            fill="x",
            pady=(0, 15)
        )

        tk.Label(
            card,
            text=item["tipo"],
            font=("Segoe UI", 15, "bold"),
            fg="#0284c7",
            bg="#f1f5f9"
        ).pack(
            anchor="w"
        )

        tk.Label(
            card,
            text=item["desc"],
            font=("Segoe UI", 11),
            fg="#e2e8f0",
            bg="#f1f5f9",
            wraplength=1000,
            justify="left"
        ).pack(
            anchor="w",
            pady=(5, 10)
        )

        case_box = tk.Frame(
            card,
            bg="#f8fafc",
            padx=15,
            pady=10
        )

        case_box.pack(
            fill="x"
        )

        tk.Label(
            case_box,
            text=item["caso"],
            font=("Segoe UI", 11, "bold"),
            fg="#b45309",
            bg="#f8fafc"
        ).pack(
            anchor="w"
        )

        tk.Label(
            case_box,
            text=item["detalles"],
            font=("Segoe UI", 10),
            fg="#94a3b8",
            bg="#f8fafc",
            wraplength=950,
            justify="left"
        ).pack(
            anchor="w"
        )

        try:

            img_original = Image.open(
                item["imagen"]
            )

            ancho_deseado = 600

            ratio = ancho_deseado / float(
                img_original.size[0]
            )

            alto_deseado = int(
                float(img_original.size[1]) * ratio
            )

            img_resized = img_original.resize(
                (ancho_deseado, alto_deseado),
                Image.Resampling.LANCZOS
            )

            self.img_clasificacion_tk = ImageTk.PhotoImage(
                img_resized
            )

            lbl_infografia = tk.Label(
                self.scroll_clasificacion.content,
                image=self.img_clasificacion_tk,
                bg="#ffffff"
            )

            lbl_infografia.pack(
                pady=10
            )

        except Exception as e:

            lbl_error = tk.Label(
                self.scroll_clasificacion.content,
                text=f"📌 Guarda la infografía como '{item['imagen']}' en la carpeta del proyecto para visualizarla.\n({e})",
                font=("Segoe UI", 10, "italic"),
                fg="#b45309",
                bg="#ffffff",
                pady=20
            )

            lbl_error.pack()


    # -------------------------------------------------------------------------
    # HERRAMIENTAS DE IA
    # -------------------------------------------------------------------------
    def crear_tab_herramientas(self):

        tab = tk.Frame(
            self.notebook,
            bg="#ffffff"
        )

        self.notebook.add(
            tab,
            text="🛠️ Herramientas de IA"
        )

        scroll = FrameScrollable(tab)

        scroll.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        grid_frame = tk.Frame(
            scroll.content,
            bg="#ffffff"
        )

        grid_frame.pack(
            fill="both",
            expand=True
        )

        for h in HERRAMIENTAS_DATA:

            card = tk.Frame(
                grid_frame,
                bg="#f1f5f9",
                padx=15,
                pady=15
            )

            card.pack(
                fill="x",
                pady=6
            )

            info = tk.Frame(
                card,
                bg="#f1f5f9"
            )

            info.pack(
                side="left",
                fill="x",
                expand=True
            )

            tk.Label(
                info,
                text=h["nombre"],
                font=("Segoe UI", 12, "bold"),
                fg="#0284c7",
                bg="#f1f5f9"
            ).pack(
                anchor="w"
            )

            tk.Label(
                info,
                text=f"Categoría: {h['cat']}",
                font=("Segoe UI", 10),
                fg="#94a3b8",
                bg="#f1f5f9"
            ).pack(
                anchor="w"
            )

            btn = BotonOvalado(
                card,
                text="Visitar",
                command=lambda url=h["url"]: webbrowser.open(url),
                width=120,
                height=35,
                bg_color="#0284c7",
                hover_color="#0369a1"
            )

            btn.pack(
                side="right"
            )


    # -------------------------------------------------------------------------
    # GLOSARIO
    # -------------------------------------------------------------------------
    def crear_tab_glosario(self):

        tab = tk.Frame(
            self.notebook,
            bg="#ffffff"
        )

        self.notebook.add(
            tab,
            text="📖 Glosario IBM (20)"
        )

        search_bar = tk.Frame(
            tab,
            bg="#ffffff",
            pady=10,
            padx=10
        )

        search_bar.pack(
            fill="x"
        )

        tk.Label(
            search_bar,
            text="🔍 Buscar:",
            font=("Segoe UI", 11, "bold"),
            fg="#111827",
            bg="#ffffff"
        ).pack(
            side="left",
            padx=(0, 10)
        )

        self.entry = tk.Entry(
            search_bar,
            font=("Segoe UI", 11),
            bg="#f1f5f9",
            fg="#ffffff",
            insertbackground="white",
            bd=0,
            relief="flat"
        )

        self.entry.pack(
            side="left",
            fill="x",
            expand=True,
            ipady=8,
            ipadx=10
        )

        self.entry.bind(
            "<KeyRelease>",
            self.filtrar_glosario
        )

        body = tk.Frame(
            tab,
            bg="#ffffff",
            padx=10,
            pady=10
        )

        body.pack(
            fill="both",
            expand=True
        )

        left_panel = tk.Frame(
            body,
            bg="#ffffff",
            width=320
        )

        left_panel.pack(
            side="left",
            fill="y",
            padx=(0, 15)
        )

        left_panel.pack_propagate(False)

        canvas_scroll = tk.Canvas(
            left_panel,
            bg="#ffffff",
            highlightthickness=0
        )

        scrollbar = tk.Scrollbar(
            left_panel,
            orient="vertical",
            command=canvas_scroll.yview
        )

        self.scroll_frame_glosario = tk.Frame(
            canvas_scroll,
            bg="#ffffff"
        )

        self.scroll_frame_glosario.bind(
            "<Configure>",
            lambda e: canvas_scroll.configure(
                scrollregion=canvas_scroll.bbox("all")
            )
        )

        canvas_scroll.create_window(
            (0, 0),
            window=self.scroll_frame_glosario,
            anchor="nw"
        )

        canvas_scroll.configure(
            yscrollcommand=scrollbar.set
        )

        canvas_scroll.pack(
            side="left",
            fill="both",
            expand=True,
            padx=5,
            pady=5
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

        self.card = tk.Frame(
            body,
            bg="#f1f5f9",
            padx=25,
            pady=25
        )

        self.card.pack(
            side="right",
            fill="both",
            expand=True
        )

        self.lbl_titulo = tk.Label(
            self.card,
            text="Selecciona un concepto",
            font=("Segoe UI", 16, "bold"),
            fg="#0284c7",
            bg="#f1f5f9",
            wraplength=550,
            justify="left"
        )

        self.lbl_titulo.pack(
            anchor="w",
            pady=(0, 15)
        )

        self.lbl_def = tk.Message(
            self.card,
            text="Haz clic sobre uno de los botones ovalados de la izquierda para desplegar la definición de IBM Think.",
            font=("Segoe UI", 11),
            fg="#334155",
            bg="#f1f5f9",
            width=550
        )

        self.lbl_def.pack(
            anchor="w",
            pady=(0, 25)
        )

        self.btn_link_frame = tk.Frame(
            self.card,
            bg="#f1f5f9"
        )

        self.btn_link_frame.pack(
            anchor="w"
        )

        self.conceptos_filtrados = CONCEPTOS_IBM

        self.renderizar_botones_glosario()


    def renderizar_botones_glosario(self):

        for widget in self.scroll_frame_glosario.winfo_children():
            widget.destroy()

        for c in self.conceptos_filtrados:

            btn = BotonOvalado(
                self.scroll_frame_glosario,
                text=c["titulo"][:30] + "..." if len(c["titulo"]) > 30 else c["titulo"],
                command=lambda item=c: self.seleccionar_glosario(item),
                width=280,
                height=38,
                bg_color="#1e293b",
                hover_color="#334155",
                text_color="#f8fafc"
            )

            btn.pack(
                pady=4,
                padx=5
            )


    def filtrar_glosario(self, event=None):

        q = self.entry.get().lower()

        self.conceptos_filtrados = [
            c for c in CONCEPTOS_IBM
            if q in c["titulo"].lower()
            or q in c["definicion"].lower()
        ]

        self.renderizar_botones_glosario()


    def seleccionar_glosario(self, concepto):

        self.lbl_titulo.config(
            text=concepto["titulo"]
        )

        self.lbl_def.config(
            text=concepto["definicion"]
        )

        for widget in self.btn_link_frame.winfo_children():
            widget.destroy()

        btn_abrir = BotonOvalado(
            self.btn_link_frame,
            text="🔗 Abrir en IBM Think",
            command=lambda: webbrowser.open(concepto["fuente"]),
            width=200,
            height=40,
            bg_color="#0284c7",
            hover_color="#0369a1",
            text_color="#ffffff"
        )

        btn_abrir.pack()


    # -------------------------------------------------------------------------
    # ÉTICA Y ASPECTOS SOCIALES DE LA IA
    # -------------------------------------------------------------------------
    def crear_tab_etica(self):

        tab = tk.Frame(
            self.notebook,
            bg="#ffffff"
        )

        self.notebook.add(
            tab,
            text="⚖️ Ética y Aspectos Sociales"
        )

        scroll = FrameScrollable(tab)

        scroll.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        texto = """
ÉTICA Y ASPECTOS SOCIALES DE LA INTELIGENCIA ARTIFICIAL

INTRODUCCIÓN

En las últimas décadas, la Inteligencia Artificial (IA) ha dejado de ser un ámbito exclusivo de la ciencia ficción para convertirse en el motor fundamental de la cuarta revolución industrial. Desde los sistemas de recomendación en redes sociales hasta los modelos del lenguaje natural, los algoritmos de aprendizaje automático y los sistemas autónomos de toma de decisiones, la IA permea prácticamente todas las esferas de la vida contemporánea. Sin embargo, este progreso técnico no ocurre en un vacío neutral. Todo desarrollo tecnológico refleja los valores, prioridades e imperfecciones de las sociedades que lo conciben.

A medida que la IA asume tareas antes reservadas al juicio humano —como la contratación laboral, la concesión de créditos, el diagnóstico médico o la impartición de justicia— surgen interrogantes éticas e impactos sociales de profunda gravedad. El problema central no reside únicamente en la capacidad técnica de las máquinas para procesar datos, sino en la delegación de decisiones críticas a sistemas no sintientes. Por ello, resulta imperativo analizar las implicaciones sociales y los marcos éticos que deben guiar la inteligencia artificial, sosteniendo que la innovación no puede desligarse del respeto a los derechos humanos, la equidad y la dignidad colectiva.


DESARROLLO


1. Sesgos algorítmicos y la reproducción de la discriminación

Uno de los problemas éticos más importantes de la Inteligencia Artificial es la posibilidad de reproducir o ampliar sesgos presentes en los datos utilizados para entrenar los sistemas. Los algoritmos pueden aprender patrones históricos que contienen desigualdades relacionadas con género, edad, origen, situación económica u otras características.

Por ejemplo, un sistema automatizado de contratación podría favorecer determinados perfiles si fue entrenado con datos históricos que reflejan prácticas discriminatorias. De la misma manera, los sistemas utilizados para evaluar riesgos o realizar predicciones pueden generar resultados diferentes para distintos grupos de personas.

Para disminuir estos riesgos es necesario realizar auditorías de datos, evaluar los resultados de los algoritmos y establecer mecanismos de supervisión humana. La implementación de sistemas de IA debe considerar la equidad como un elemento fundamental desde el diseño hasta su utilización.


2. Transformación laboral y reconfiguración socioeconómica

La expansión de la Inteligencia Artificial también está transformando el mercado laboral. Actualmente existen sistemas capaces de automatizar actividades administrativas, industriales, intelectuales e incluso algunas tareas relacionadas con áreas creativas.

Aunque la automatización puede aumentar la productividad y crear nuevas oportunidades laborales, también puede provocar desplazamiento de determinados puestos de trabajo. Esto genera la necesidad de desarrollar nuevas habilidades y programas de capacitación para que las personas puedan adaptarse a las nuevas condiciones del mercado.

La transformación laboral provocada por la IA requiere políticas educativas y sociales que permitan reducir las desigualdades. La capacitación continua, la actualización profesional y el acceso a nuevas tecnologías pueden ayudar a que los beneficios de la inteligencia artificial sean distribuidos de manera más amplia.


3. Privacidad, vigilancia masiva y soberanía de los datos

La Inteligencia Artificial depende en gran medida de grandes cantidades de datos. Estos pueden incluir información personal, fotografías, ubicaciones, hábitos de consumo, conversaciones y otros elementos relacionados con la vida cotidiana.

El uso inadecuado de estos datos puede afectar la privacidad de las personas. Tecnologías como el reconocimiento facial, el análisis de comportamiento y la elaboración de perfiles pueden utilizarse para realizar actividades de vigilancia a gran escala.

Por esta razón, es necesario establecer mecanismos de protección de datos, transparencia y consentimiento informado. Las personas deben tener conocimiento sobre qué información se recopila, cómo se utiliza y con qué finalidad.


4. La opacidad de la "caja negra" y el problema de la responsabilidad

Algunos sistemas modernos de Inteligencia Artificial funcionan mediante modelos complejos que pueden dificultar la comprensión de cómo se obtiene un determinado resultado. Esta situación suele describirse mediante el concepto de "caja negra".

La falta de explicaciones puede generar problemas cuando la IA se utiliza en áreas sensibles como medicina, contratación, servicios financieros o vehículos autónomos. Si un sistema toma una decisión incorrecta, es necesario determinar quién es responsable de sus consecuencias.

Por ello, resulta importante desarrollar mecanismos de Inteligencia Artificial explicable, auditorías, trazabilidad y supervisión humana. La responsabilidad no debe desaparecer por el hecho de que una decisión haya sido tomada mediante un sistema automatizado.


5. Desinformación y alteración del tejido social

La aparición de herramientas capaces de generar textos, imágenes, audios y videos mediante Inteligencia Artificial también ha creado nuevos desafíos relacionados con la desinformación.

Los llamados deepfakes y otros contenidos sintéticos pueden utilizarse para crear materiales falsos que aparentan ser reales. Esto puede dificultar la identificación de información verdadera y afectar la confianza de las personas en los medios de comunicación y en los contenidos digitales.

Ante esta situación, resulta necesario fortalecer la alfabetización digital, desarrollar herramientas de verificación y fomentar la responsabilidad de las plataformas tecnológicas. Los usuarios también deben aprender a verificar las fuentes antes de compartir información.


CONCLUSIÓN

La Inteligencia Artificial representa una de las tecnologías con mayor potencial para transformar la sociedad. Sus aplicaciones pueden contribuir al desarrollo de la medicina, la ciencia, la educación, la industria y la sostenibilidad.

Sin embargo, su desarrollo debe estar acompañado por principios éticos y mecanismos de regulación que protejan los derechos humanos. La innovación tecnológica no debe considerarse un objetivo aislado, sino una herramienta orientada al bienestar de las personas.

Para lograrlo es necesario promover el diálogo entre especialistas en tecnología, gobiernos, instituciones educativas, organizaciones sociales y ciudadanos. La creación de sistemas transparentes, responsables y respetuosos de los derechos humanos permitirá aprovechar los beneficios de la Inteligencia Artificial reduciendo sus posibles impactos negativos.


REFERENCIAS

Agencia Española de Protección de Datos. (2020). Adecuación al RGPD de tratamientos que incorporan Inteligencia Artificial. Una introducción. AEPD.

Ley Orgánica 3/2018, de 5 de diciembre, de Protección de Datos Personales y garantía de los derechos digitales.

Reglamento (UE) 2016/679 del Parlamento Europeo y del Consejo, relativo a la protección de las personas físicas en lo que respecta al tratamiento de datos personales.
"""

        tk.Label(
            scroll.content,
            text="⚖️ Ética y Aspectos Sociales de la Inteligencia Artificial",
            font=("Segoe UI", 18, "bold"),
            fg="#0284c7",
            bg="#ffffff",
            wraplength=1000,
            justify="left"
        ).pack(
            anchor="w",
            padx=20,
            pady=(10, 20)
        )

        caja = tk.Frame(
            scroll.content,
            bg="#f1f5f9",
            padx=25,
            pady=25
        )

        caja.pack(
            fill="x",
            padx=10,
            pady=10
        )

        tk.Label(
            caja,
            text=texto,
            font=("Segoe UI", 11),
            fg="#111827",
            bg="#f1f5f9",
            wraplength=1000,
            justify="left",
            anchor="w"
        ).pack(
            fill="x"
        )


    # -------------------------------------------------------------------------
    # SISTEMAS INTELIGENTES
    # -------------------------------------------------------------------------
    def crear_tab_sistemas_inteligentes(self):

        tab = tk.Frame(
            self.notebook,
            bg="#ffffff"
        )

        self.notebook.add(
            tab,
            text="🤖 Sistemas Inteligentes"
        )

        scroll = FrameScrollable(tab)

        scroll.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        # Título
        tk.Label(
            scroll.content,
            text="🤖 Sistema Inteligente",
            font=("Segoe UI", 18, "bold"),
            fg="#0284c7",
            bg="#ffffff"
        ).pack(
            anchor="w",
            padx=20,
            pady=(10, 5)
        )

        tk.Label(
            scroll.content,
            text="¿Qué son los sistemas inteligentes?",
            font=("Segoe UI", 14, "bold"),
            fg="#b45309",
            bg="#ffffff"
        ).pack(
            anchor="w",
            padx=20,
            pady=(10, 10)
        )

        # Introducción
        texto_intro = """Los sistemas inteligentes son una tecnología que ha emergido y cobrado mayor importancia en menos de una década.

Esto se debe a que los sistemas inteligentes son la respuesta al acelerado crecimiento tecnológico de los últimos años y las necesidades de las personas y organizaciones en un mundo cada vez más interconectado.

En este contexto, los sistemas inteligentes buscan que organizaciones especializadas que involucran varias partes tanto físicas, digitales y humanas logren un objetivo en común. Este reacomodo, interacción y aprendizaje entre todos estos componentes es parte de la transformación de la Industria 4.0.

La Industria 4.0 busca modificar el modelo de trabajo de las empresas actuales para que puedan adaptarse y crecer en este nuevo ambiente colaborativo entre máquinas y humanos.

La interconectividad y relación entre cada uno de los componentes de los sistemas inteligentes es lo que los dota de “inteligencia”."""

        self._agregar_caja_sistemas(
            scroll.content,
            "📘 Introducción",
            texto_intro
        )

        # -----------------------------------------------------------------
        # IMAGEN DE SISTEMAS INTELIGENTES
        # Guarda la imagen sistemas_inteligentes.png en la misma carpeta
        # donde se encuentra este archivo .py.
        # -----------------------------------------------------------------
        try:
            ruta_imagen = os.path.join(
                os.path.dirname(os.path.abspath(__file__)),
                "sistemas_inteligentes.png"
            )

            imagen = Image.open(ruta_imagen)
            imagen.thumbnail((750, 450))
            imagen_tk = ImageTk.PhotoImage(imagen)

            etiqueta_imagen = tk.Label(
                scroll.content,
                image=imagen_tk,
                bg="#ffffff"
            )
            etiqueta_imagen.image = imagen_tk
            etiqueta_imagen.pack(
                pady=(5, 20)
            )

        except Exception:
            tk.Label(
                scroll.content,
                text="Imagen no encontrada: sistemas_inteligentes.png",
                font=("Segoe UI", 10),
                fg="#ef4444",
                bg="#ffffff"
            ).pack(
                pady=(5, 20)
            )

        # Definición
        definicion = """Una definición estricta de un sistema inteligente es la que Martin Molina expone en su trabajo, What is an intelligent system?, publicado por la Universidad Técnica de Madrid:

“Un sistema inteligente opera en un entorno con otros agentes, posee capacidades cognitivas como la percepción, el control de la acción, el razonamiento deliberativo o lenguaje, sigue principios de comportamiento basados en la racionalidad y las normas sociales, y tiene la capacidad de adaptarse mediante el aprendizaje.”"""

        self._agregar_caja_sistemas(
            scroll.content,
            "🧠 Definición de sistema inteligente",
            definicion
        )

        # Cómo funcionan
        funcionamiento = """Generalmente, los sistemas inteligentes usan tecnología IP (de protocolo de Internet) y sensores para recoger información de un ambiente en específico y compartírsela entre sus distintos elementos para lograr un objetivo en común.

Esta interconexión entre el mundo digital y el mundo físico es a lo que se le denomina como Internet de las Cosas (IoT).

El Big Data es otro de los elementos que hacen a este tipo de sistemas posible, para poder recolectar la información y conocimiento dentro de un sistema a partir de grandes cantidades de información de distintas bases de datos. Esta misma tecnología aprende de sus experiencias a partir de tecnologías de inteligencia artificial y machine learning."""

        self._agregar_caja_sistemas(
            scroll.content,
            "⚙️ ¿Cómo funcionan los sistemas inteligentes?",
            funcionamiento
        )

        # Características
        tk.Label(
            scroll.content,
            text="🔟 10 características de los sistemas inteligentes",
            font=("Segoe UI", 14, "bold"),
            fg="#0284c7",
            bg="#ffffff"
        ).pack(
            anchor="w",
            padx=20,
            pady=(15, 10)
        )

        caracteristicas = [
            ("Percepción", "Un sistema inteligente crea una representación del mundo para interactuar con un ambiente en específico y realizar tareas."),
            ("Control de acción", "El sistema inteligente tiene la capacidad de llevar a cabo acciones o de interrumpirlas para lograr un objetivo."),
            ("Interacción o conectividad", "Un sistema inteligente cuenta con la capacidad de poner en comunicación a sus elementos a partir de un lenguaje en común."),
            ("Razonamiento deliberado y social", "La máquina toma decisiones por sí misma para lograr un resultado específico, tomando en cuenta el contexto humano."),
            ("Aprendizaje propio", "Los sistemas inteligentes pueden reducir errores y optimizar su desempeño a partir de aprender de sus propias experiencias."),
            ("Identificación", "Los sistemas inteligentes pueden reconocer información específica de manera automática y transmitirla a través de diversos canales."),
            ("Protección", "Las redes y comunicaciones de un sistema inteligente deben ser seguras para funcionar de manera correcta."),
            ("Gestión remota", "Un sistema inteligente permite que las personas puedan interactuar con él desde cualquier ubicación."),
            ("Experiencia de usuario (UX)", "Para interactuar con los usuarios, los sistemas inteligentes deben contar con interfaces accesibles y ajustables."),
            ("Análisis de datos", "Un componente esencial de un sistema inteligente es su capacidad de procesar cantidades inmensas de datos y generar valor de ellos.")
        ]

        for i, (titulo, descripcion) in enumerate(caracteristicas, 1):
            self._agregar_item_sistema(
                scroll.content,
                f"{i}. {titulo}",
                descripcion
            )

        # Propiedades
        tk.Label(
            scroll.content,
            text="🔧 Propiedades de los sistemas inteligentes",
            font=("Segoe UI", 14, "bold"),
            fg="#0284c7",
            bg="#ffffff"
        ).pack(
            anchor="w",
            padx=20,
            pady=(20, 10)
        )

        propiedades = [
            ("1. Sensores", "Es la tecnología que permite obtener los datos del ambiente y los transmite al núcleo de inteligencia para su identificación y análisis."),
            ("2. Actuadores", "Realizan las acciones que el núcleo de la inteligencia determina una vez que analiza al ambiente en tiempo real."),
            ("3. Ambiente específico", "Es el contexto que el sistema inteligente analiza y modifica. Pueden ser estáticos, discretos, episódicos, determinísticos o conocidos."),
            ("4. Núcleo de inteligencia", "La inteligencia artificial y el machine learning son el pilar de esta sección. Es lo que permite generar conocimiento de la situación y aprender de la misma."),
            ("5. Interfaz de usuario (UI)", "Es la manera en que un agente externo se comunica y altera la relación entre el sistema y el ambiente."),
            ("6. Agentes externos", "Son las personas que supervisan el proceso del sistema inteligente o incluso otra inteligencia artificial.")
        ]

        for titulo, descripcion in propiedades:
            self._agregar_item_sistema(
                scroll.content,
                titulo,
                descripcion
            )

        # Relación con IA
        relacion = """Los sistemas inteligentes integran diferentes componentes físicos, digitales y humanos. Dentro de su núcleo de inteligencia, la Inteligencia Artificial y el Machine Learning permiten analizar información, reconocer patrones, aprender de los datos y apoyar la toma de decisiones.

Un ejemplo relacionado con este proyecto es el reconocimiento facial mediante Machine Learning for Kids: los datos de imágenes funcionan como información de entrenamiento y el modelo aprende a identificar diferentes clases de rostros."""

        self._agregar_caja_sistemas(
            scroll.content,
            "🔗 Relación con la Inteligencia Artificial",
            relacion
        )

        # Fuente
        fuente = tk.Frame(
            scroll.content,
            bg="#f8fafc",
            padx=20,
            pady=15
        )

        fuente.pack(
            fill="x",
            padx=10,
            pady=(10, 20)
        )

        tk.Label(
            fuente,
            text="📚 Fuente de consulta",
            font=("Segoe UI", 12, "bold"),
            fg="#b45309",
            bg="#f8fafc"
        ).pack(
            anchor="w",
            pady=(0, 8)
        )

        tk.Label(
            fuente,
            text="Martin Molina — What is an intelligent system?",
            font=("Segoe UI", 10),
            fg="#334155",
            bg="#f8fafc"
        ).pack(
            anchor="w"
        )

        BotonOvalado(
            fuente,
            text="🔗 Consultar fuente",
            command=lambda: webbrowser.open(
                "https://arxiv.org/abs/2009.09083"
            ),
            width=210,
            height=38,
            bg_color="#0284c7",
            hover_color="#0369a1",
            text_color="#ffffff"
        ).pack(
            anchor="w",
            pady=(10, 0)
        )

    def _agregar_caja_sistemas(self, parent, titulo, texto):

        caja = tk.Frame(
            parent,
            bg="#f1f5f9",
            padx=20,
            pady=18
        )

        caja.pack(
            fill="x",
            padx=10,
            pady=7
        )

        tk.Label(
            caja,
            text=titulo,
            font=("Segoe UI", 13, "bold"),
            fg="#0284c7",
            bg="#f1f5f9"
        ).pack(
            anchor="w",
            pady=(0, 8)
        )

        tk.Label(
            caja,
            text=texto,
            font=("Segoe UI", 11),
            fg="#111827",
            bg="#f1f5f9",
            wraplength=1000,
            justify="left",
            anchor="w"
        ).pack(
            fill="x"
        )

    def _agregar_item_sistema(self, parent, titulo, descripcion):

        item = tk.Frame(
            parent,
            bg="#f1f5f9",
            padx=18,
            pady=12
        )

        item.pack(
            fill="x",
            padx=10,
            pady=4
        )

        tk.Label(
            item,
            text=titulo,
            font=("Segoe UI", 11, "bold"),
            fg="#b45309",
            bg="#f1f5f9"
        ).pack(
            anchor="w",
            pady=(0, 5)
        )

        tk.Label(
            item,
            text=descripcion,
            font=("Segoe UI", 10),
            fg="#334155",
            bg="#f1f5f9",
            wraplength=980,
            justify="left",
            anchor="w"
        ).pack(
            fill="x"
        )


# -----------------------------------------------------------------------------
# EJECUTAR PROGRAMA
# -----------------------------------------------------------------------------
if __name__ == "__main__":

    # Permite encontrar las imágenes aunque se ejecute desde otra carpeta
    os.chdir(os.path.dirname(os.path.abspath(__file__)))

    root = tk.Tk()

    app = AppDesktop(root)

    root.mainloop()