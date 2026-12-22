# Utilidades y material docente en R y Python

Scripts cortos de uso general (audio, OCR, visualización, texto) y material para clases.

## Qué vas a encontrar

Scripts cortos para tareas que aparecen seguido al trabajar con información, y el material de una clase de Python. Cada uno funciona por separado.

- **Aprender Python** (`docencia/`): seis temas en español, desde vectores y dataframes hasta expresiones regulares, bases relacionales, importación de archivos y gráficas.
- **Audio** (`audio/`): transcribir grabaciones y convertir un PDF en audiolibro.
- **Texto** (`texto/`): extraer texto de un PDF escaneado y analizar qué palabras funcionan mejor en el asunto de un correo.
- **Visualización** (`visualizacion/`): exploración automática de datos y mapas de calor.
- **Otros** (`otros/`): un generador de menús al azar, útil para practicar R con algo cotidiano.

## Para quién es

Para quien empieza en R o Python, para docentes que buscan ejemplos en español y para quien necesita resolver una de estas tareas sin partir de cero.

## Por dónde empezar

1. [introduccion_python.py](docencia/introduccion_python.py): se lee y ejecuta por bloques. Incluye algunos errores a propósito para comentarlos en clase, así que no corre de principio a fin.
2. [explorar_datos_explore.R](visualizacion/explorar_datos_explore.R): un análisis exploratorio en pocas líneas, con datos incluidos en R.
3. [transcribir_whisper.py](audio/transcribir_whisper.py): transcribe un audio sin enviarlo a internet, una vez descargado el modelo.

## Contenido

### `docencia/`

| Archivo | Qué hace |
|---|---|
| [introduccion_python.py](docencia/introduccion_python.py) | Clase de introducción a Python: vectores, dataframes, pandas, NumPy y exploración de datos. |

### `visualizacion/`

| Archivo | Qué hace |
|---|---|
| [explorar_datos_explore.R](visualizacion/explorar_datos_explore.R) | Demostración del paquete explore con iris: reporte, árbol de decisión, XGBoost, bosque aleatorio y regresión logística. |
| [mapa_calor_temperatura.R](visualizacion/mapa_calor_temperatura.R) | Mapa de calor de la temperatura por hora en el aeropuerto JFK (nycflights13). |
| [explorador_pygwalker.py](visualizacion/explorador_pygwalker.py) | Aplicación de Streamlit para explorar una base con PyGWalker. |

### `texto/`

| Archivo | Qué hace |
|---|---|
| [palabras_asunto_ctor.R](texto/palabras_asunto_ctor.R) | Identifica qué palabras del asunto de un correo se asocian con mayor tasa de clics (CTOR). Usa datos simulados. |
| [ocr_pdf_a_word.R](texto/ocr_pdf_a_word.R) | Extrae el texto de un PDF escaneado con OCR y lo guarda en Word. |

### `audio/`

| Archivo | Qué hace |
|---|---|
| [pdf_a_audiolibro.py](audio/pdf_a_audiolibro.py) | Extrae capítulos de un PDF, permite editarlos y los convierte en audio con gTTS. |
| [transcribir_google.py](audio/transcribir_google.py) | Transcribe un audio largo en fragmentos de 59 segundos con Google Web Speech. |
| [transcribir_whisper.py](audio/transcribir_whisper.py) | Transcribe un audio en la computadora con Whisper. |

### `otros/`

| Archivo | Qué hace |
|---|---|
| [menu_aleatorio.R](otros/menu_aleatorio.R) | Genera un menú al azar a partir de listas de platillos, sopas y guarniciones. |

## Cómo usarlo

1. Coloca los archivos de entrada en `datos/`; la lista está en [datos/README.md](datos/README.md).
2. Ejecuta los scripts desde la carpeta principal del repositorio. Lo que generan se guarda en `resultados/`.
3. Para R, instala los paquetes:

```r
install.packages(c("dplyr", "explore", "ggExtra", "ggplot2", "ggwordcloud", "lubridate", "nycflights13", "officer", "pdftools", "promises", "randomForest", "tesseract", "tidyr", "tidytext", "tidyverse", "tm", "viridis", "xgboost"))
```

Para Python:

```
pip install -r requirements.txt
```

`datos/` y `resultados/` están excluidos de Git: las bases no se suben.

## Notas

- `docencia/introduccion_python.py`: Pensado para ejecutarse por bloques en Spyder.
- `visualizacion/explorador_pygwalker.py`: Se ejecuta con: python -m streamlit run visualizacion/explorador_pygwalker.py
- `audio/pdf_a_audiolibro.py`: gTTS envía el texto a un servicio de Google.
- `audio/transcribir_google.py`: El audio se envía a un servicio de Google: no usar con grabaciones confidenciales.
- `audio/transcribir_whisper.py`: Solo incluye el primer bloque del archivo original; el resto eran pruebas repetidas o incompletas.

## Licencia

[MIT](LICENSE): puedes usar, adaptar y compartir este código, siempre que conserves el aviso de autoría. Los datos de terceros siguen las condiciones de su fuente.
