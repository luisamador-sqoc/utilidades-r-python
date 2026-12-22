# -*- coding: utf-8 -*-
# ======================================================================
# Extrae capítulos de un PDF, permite editarlos y los convierte en audio con gTTS.
#
# Entradas: datos/libro.pdf
# Salidas: resultados/Capítulo_1.mp3, resultados/Capítulo_1_Editable.txt, resultados/Intro.mp3, resultados/Intro_Editable.txt
# Paquetes: gtts, pypdf
# Nota: gTTS envía el texto a un servicio de Google.
# Ejecutar desde la carpeta principal del repositorio.
# ======================================================================

"""
Created on Sat Mar  8 18:56:49 2025

@author: Luis Amador
"""

import pypdf
from gtts import gTTS
import re

# Ruta del archivo PDF
pdf_file = "datos/libro.pdf"

# Abre el archivo PDF
with open(pdf_file, "rb") as pdf:
    reader = pypdf.PdfReader(pdf)

    # Extraer texto de la página 11 a la 17 (índices en Python empiezan en 0) - "Intro"
    text_intro = ""
    for i in range(10, min(17, len(reader.pages))):  # Página 11 es índice 10
        text_intro += reader.pages[i].extract_text() + "\n"

    # Eliminar todos los saltos de línea y convertir a texto continuo
    text_intro = " ".join(text_intro.splitlines())

    # Guardar el archivo para que puedas editarlo
    with open("resultados/Intro_Editable.txt", "w", encoding="utf-8") as file:
        file.write(text_intro)

    print("Texto extraído para 'Intro'. Puedes editarlo en: resultados/Intro_Editable.txt")

    # Extraer texto de la página 21 a la 43 (índices en Python empiezan en 0) - "Capítulo 1"
    text_capitulo1 = ""
    for i in range(20, min(43, len(reader.pages))):  # Página 21 es índice 20
        text_capitulo1 += reader.pages[i].extract_text() + "\n"

    # Eliminar todos los saltos de línea y convertir a texto continuo
    text_capitulo1 = " ".join(text_capitulo1.splitlines())

    # Guardar el archivo para que puedas editarlo
    with open("resultados/Capítulo_1_Editable.txt", "w", encoding="utf-8") as file:
        file.write(text_capitulo1)

    print("Texto extraído para 'Capítulo 1'. Puedes editarlo en: resultados/Capítulo_1_Editable.txt")

# Aquí es donde puedes editar los archivos antes de continuar con la conversión a audio
print("Edita los archivos .txt y luego ejecuta la conversión.")

# Espera a que edites los archivos y guardes los cambios. Luego, continúa con la conversión.

# Asegúrate de que los archivos hayan sido editados antes de continuar con la conversión a audio.
input("Presiona Enter para continuar con la conversión a audio...")

# Leer los archivos .txt editados después de la edición

# Leer el archivo de texto "Intro" después de editar
with open("resultados/Intro_Editable.txt", "r", encoding="utf-8") as file:
    text_intro = file.read()

# Reemplazar múltiples espacios por un solo espacio, manteniendo los saltos de línea
#text_intro = re.sub(r' {2,}', ' ', text_intro)

# Convertir el texto de "Intro" en audio con gTTS
tts_intro = gTTS(text_intro, lang="es", slow=False)  # 'slow=False' hace que la voz sea más fluida
output_mp3_intro = "resultados/Intro.mp3"
tts_intro.save(output_mp3_intro)
print(f"Conversión completada para 'Intro'. Revisa tu archivo en: {output_mp3_intro}")

# Leer el archivo de texto "Capítulo 1" después de editar
with open("resultados/Capítulo_1_Editable.txt", "r", encoding="utf-8") as file:
    text_capitulo1 = file.read()

# Reemplazar múltiples espacios por un solo espacio, manteniendo los saltos de línea
#text_capitulo1 = re.sub(r' {2,}', ' ', text_capitulo1)

# Convertir el texto de "Capítulo 1" en audio con gTTS
tts_capitulo1 = gTTS(text_capitulo1, lang="es", slow=False)
output_mp3_capitulo1 = "resultados/Capítulo_1.mp3"
tts_capitulo1.save(output_mp3_capitulo1)
print(f"Conversión completada para 'Capítulo 1'. Revisa tu archivo en: {output_mp3_capitulo1}")
