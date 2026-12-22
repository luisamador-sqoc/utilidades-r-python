# -*- coding: utf-8 -*-
# ======================================================================
# Aplicación de Streamlit para explorar una base con PyGWalker.
#
# Entradas: datos/iris.txt
# Salidas: en pantalla
# Paquetes: pandas, pygwalker, streamlit
# Nota: Se ejecuta con: python -m streamlit run visualizacion/explorador_pygwalker.py
# Ejecutar desde la carpeta principal del repositorio.
# ======================================================================

"""
Created on Thu Mar 13 12:01:32 2025

@author: Luis Amador
"""
# python -m streamlit run Gwalker.py

import streamlit as st
import pandas as pd
import pygwalker as pyg

# Cargar la base de datos a trabajar
names = ['sepal_length', 'sepal_width', 'petal_length', 'petal_width', 'species']
df = pd.read_csv(
    "datos/iris.txt", 
    header = None, names = names) 

# Título de la app
st.title("Explorador de datos interactivo con PyGWalker")

# Convertir la visualización de PyGWalker a HTML
pyg_html = pyg.walk(df, return_html=True)

# Mostrar en Streamlit
st.components.v1.html(pyg_html, height=800, scrolling=True)
