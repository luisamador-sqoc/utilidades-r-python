# -*- coding: utf-8 -*-
# ======================================================================
# Transcribe un audio en la computadora con Whisper.
#
# Entradas: datos/Prueba2.mp3
# Salidas: en pantalla
# Paquetes: whisper
# Nota: Solo incluye el primer bloque del archivo original; el resto eran pruebas repetidas o incompletas.
# Ejecutar desde la carpeta principal del repositorio.
# ======================================================================

"""
Created on Wed Feb 28 20:33:39 2024

@author: Luis Amador
"""

import whisper

def transcribe_audio(file_path):
    model = whisper.load_model("large")
    result = model.transcribe(file_path)
    transcription = result["text"]
    return transcription

def main():
    # Ruta al archivo de audio
    file_path = "datos/Prueba2.mp3"
    
    try:
        # Transcribir el audio
        print("Transcribiendo el archivo de audio...")
        transcription = transcribe_audio(file_path)
        
        # Imprimir la transcripción en la consola
        print("Texto transcribido:")
        print(transcription)
        
        # Guardar la transcripción en un archivo de texto (opcional)
        # with open("transcripcion.txt", "w") as text_file:
        #     text_file.write(transcription)
        
    except Exception as e:
        print("Ocurrió un error durante la transcripción:", e)

if __name__ == "__main__":
    main()
