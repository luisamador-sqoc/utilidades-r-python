# -*- coding: utf-8 -*-
# ======================================================================
# Transcribe un audio largo en fragmentos de 59 segundos con Google Web Speech.
#
# Entradas: datos/Prueba2.wav
# Salidas: resultados/transcripciones.txt
# Paquetes: pydub, speech_recognition
# Nota: El audio se envía a un servicio de Google: no usar con grabaciones confidenciales.
# Ejecutar desde la carpeta principal del repositorio.
# ======================================================================

"""
Created on Sat Feb 24 10:42:37 2024
Transcripción de audio
@author: Luis Amador
"""

import speech_recognition as sr
from pydub import AudioSegment

def transcribe_audio_chunks(file_path, chunk_duration=59):
    # Inicializar el reconocedor
    r = sr.Recognizer()

    # Lista para almacenar las transcripciones de los fragmentos
    transcriptions = []

    # Abrir el archivo de audio con pydub
    audio = AudioSegment.from_file(file_path)

    # Obtener la duración total del archivo de audio en segundos
    audio_duration = len(audio) / 1000  # duración en segundos
    print("Duración total del archivo de audio:", audio_duration, "segundos")

    # Iterar a través de fragmentos de audio
    start_time = 0
    while start_time < audio_duration:
        end_time = min(start_time + chunk_duration, audio_duration)
        print(f"Transcribiendo fragmento {start_time}-{end_time} segundos...")

        # Cortar el fragmento de audio
        chunk = audio[start_time * 1000:end_time * 1000]

        # Guardar el fragmento de audio como archivo temporal
        chunk_path = "temp_chunk.wav"
        chunk.export(chunk_path, format="wav")

        # Escuchar el fragmento de audio
        with sr.AudioFile(chunk_path) as source:
            audio_data = r.record(source)

        # Intentar realizar la transcripción usando Google Web Speech API
        try:
            text = r.recognize_google(audio_data, language='es-ES')  
            # Usar 'es-ES' para español, ajusta según necesidad
            transcriptions.append(text)
        except sr.UnknownValueError:
            print("Google Web Speech API no pudo entender el audio")
        except sr.RequestError as e:
            print(f"No se pudo solicitar resultados de Google Web Speech API; {e}")

        # Actualizar el tiempo de inicio para el siguiente fragmento
        start_time = end_time

    # Retornar todas las transcripciones
    return transcriptions

# Ruta del archivo de audio original
archivo = "datos/Prueba2.wav" 

# Transcribir el audio en fragmentos de 59 segundos
transcription_chunks = transcribe_audio_chunks(archivo)

# Imprimir las transcripciones de cada fragmento
print("Transcripciones de cada fragmento:")
for i, transcription in enumerate(transcription_chunks, start=1):
    print(f"Fragmento {i}: {transcription}")

# Concatenar todas las transcripciones en un solo texto
full_transcription = "\n".join(transcription_chunks)

# Ruta del archivo de texto de salida
output_file_path = "resultados/transcripciones.txt"

# Abrir el archivo de texto en modo de escritura
with open(output_file_path, "w") as output_file:
    # Escribir el texto completo en el archivo
    output_file.write(full_transcription)

print(f"La transcripción completa se ha guardado en el archivo '{output_file_path}'.")