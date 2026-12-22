# -*- coding: utf-8 -*-
# ======================================================================
# Clase de introducción a Python: vectores, dataframes, pandas, NumPy y exploración de datos.
#
# Entradas: datos/API_SP.DYN.LE00.IN.xls, datos/Cohousing.csv, datos/Cohousing.sav, datos/Cohousing.xlsx, datos/IMDB Movies.csv, datos/iris.txt
# Salidas: en pantalla
# Paquetes: matplotlib, numpy, pandas, pygwalker, pyreadstat, seaborn, streamlit, unidecode
# Nota: Pensado para ejecutarse por bloques en Spyder.
# Ejecutar desde la carpeta principal del repositorio.
# ======================================================================

"""
Spyder Editor

Manipulación de datos. Tema 1: Introducción a vectores y dataframes
Mtro. Luis Amador
"""

# Objetos y vectores
# Python no admite la escritura con puntos. Unicamente camello o guión bajo
# Ej: mi.vector porque el punto es para función
mi_vector = 1 # Escritura con guión bajo
miVector = 1  # Escritura de camello

# Para llamar al objeto debo usar print()
print(mi_vector)
mi_vector

# Solicitar ayuda al programa en el uso de una función
help(print)

# Guardar más de 1 valor en el mismo objeto:
# Tupla - Son inmutables lo que significa que NO se puede modificar la información
tupla = (1, 2, 3) # Se definen utilizando paréntesis ()

# Lista - Son mutables lo que significa que SÍ se puede modificar la información
lista = [1, 2, 3] # Se definen utilizando corchetes []

lista.append(4) # Modifica la lista original
tupla.append(4) 

# Tipos de variables:
# Caracter como strings (cadenas de texto), letras y números, emojis, etc.
categorica = "Luis" # Tiene que estar entre comillas ""
# Integer/float - Entero/Flotante
numérica = [10, 92]
# Booleana, también es conocida como dicotómica o lógica
booleana = True, False # ¿Porqué no está entre comillas?

# ¿Puedo hacer una lista con dos datos si uno es númerico y el otro es categórico?
prueba = [17, "Luis"]

# ¿Puedo hacer una concatenación de una tupla y una lista?
conjunto = tupla + lista

# Crear una secuencia numérica 
secuencia = range(1, 100, 3) # solo para números enteros
list(secuencia)
# Usamos list porque queremos que nos muestren los datos, no el objeto

# Si no existe por default una función la puedes crear
# Creamos la función de repetición
def rep(elemento, veces):
    return [elemento] * veces
# Aplicamos la función
repetidas = rep(3, 3)
repetidas

# Ubicar una posición específica dentro de un vector
lista[2]
# ¿Porqué es la posición 2, si debería ser la posición 3?
lista[0] # porque en Python el índice empieza en 0

# Solicitar el largo de un vector
len(lista)

# Uso de bibliotecas y funciones

# Pandas
import pandas as pd
# Si no está instalado en consola se debe correr: pip install pandas

# Crear un DataFrame a partir de un diccionario
data = {"Nombre": ['Andres', 'Daniela', 'Tabatha'],
        "Edad": [20, 21, 20],
        "Estatura": [182, 165, 165]}
# Convertir la información a dataframe
df = pd.DataFrame(data)
# Llamar mi base de datos
df
# Pedir el largo de un vector dentro de un dataframe
len(df["Nombre"]) 
# Sacar el promedio de un vector en un dataframe
sum(df["Edad"])/len(df["Edad"])
# ¿Hay una forma más sencilla?

# NumPy
import numpy as np
# Funciones aplicadas a dataframes

# Promedio 
np.mean(df["Estatura"])

# Encontrar distintos
np.unique(df["Edad"]) # Opción 1
df["Edad"].unique()   # Opción 2

# Conteo distintos
len(np.unique(df["Edad"]))

# Desviación estándar 
np.std(df["Estatura"])

# Raíz cuadrada
np.sqrt(df["Estatura"])

# Opción 2 para hacer una secuencia. Pero ahora sí con decimales:
Opcion2Sec = np.arange(7, 130, 3.14)
len(Opcion2Sec)
Opcion2Sec.mean()

# Ejercicio: Crea una secuencia númerica que vaya del 17 al 1467 
# en brincos de 8.22. Luego calcula el promedio y obten la posición 90.










a = np.arange(17, 1464, 8.22)
a.mean() # 740.36
a[90]    # 756.8


"""
Spyder Editor

Manipulación de datos. Tema 2: Uso de pandas para manipular bases de datos
Mtro. Luis Amador
"""
# Paquetería/Librería
import pandas as pd
import numpy as np

# Vamos a trabajar con información de sobrevivientes del Titanic
import seaborn as sns
titanic = sns.load_dataset("titanic")

# Obtener información rápida de la base
titanic.info()
titanic.dtypes # solo variables

# Nombres de las variables/columnas de la base
titanic.columns
titanic.columns.tolist() # En lista

# Identificar NA´s
titanic.isnull().sum()

# Resumen de estadística descriptiva de la base
titanic.describe()

# Resumen de alguna variable en particular
titanic['deck'].value_counts()

# ¿Cuál es el rango de edad de las personas de la base?
titanic["age"].unique()                       # Opción 1
[titanic["age"].min(), titanic["age"].max()]  # Opción 2

# ¿Cuántos registros de edad únicos son?
len(titanic["age"].unique())

# Primeras filas del dataframe
titanic.head()

# Ultimas filas del dataframe
titanic.tail(10) # Opción para definir el # de filas 

# Extracto del dataframe
titanic.iloc[2:4, 0:7] # primero observaciones, luego variables

# Fltrar una variable
titanic[titanic["fare"] == 13] # extracto del dataframe original
len(titanic[titanic["fare"] == 13])
titanic[titanic["fare"] != 13] # excluyendo la tarifa de 13 dolares con !

# Filtrar dos datos en una misma variable
titanic[titanic["fare"].isin([13,26])]

# Filtrar dos variables: una categórica y una numérica
titanic[(titanic["sex"]=="female") & (titanic["age"]>=55)]

# Para observar los resultados del dataset, debemos ponerlo en un objeto
Mujeres_arriba55 = titanic[(titanic["sex"]=="female") & (titanic["age"]>=55)]

# Encontrar valores dentro de variables de todo el dataframe
titanic.isin([13]).any() # Buscar en qué variables existe un valor determinado

# Seleccionar variables / columnas por nombre
titanic[["survived", "pclass", "sex", "age", "class", "deck", "alone"]]

# Seleccionar variables / columnas usando el método iloc[] con índices de columna
titanic.iloc[:, [0,1,2,3,4,5]] # Opción 1
titanic.iloc[:, range(0,5)]    # Opción 2

# Como eliminar variables / columnas
titanic.drop(columns=["survived", "sex"])

# Encadenar operaciones de filtrado y selección
Niños = (
    titanic[titanic["who"]=="child"]  # Filtrar 
    [["survived", "pclass", "sex", "age", "class", "deck", "alone"]] # Seleccionar 
)
Niños

len(np.unique(Niños["survived"]))
len(Niños["survived"].unique())

Niños["survived"].value_counts()

# Agregar una nueva columna al DataFrame
Niños["Etiqueta"] = 1
Niños

# Calcular valores en una nueva columna basado en las otras columnas
Niños["PromedioEdad"] = np.mean(Niños["age"])

# Resumen de un cálculo
Niños.agg(MediaEdad=("age", 'mean'))

# Eso ya lo podíamos hacer
Niños["age"].mean()

# Pero ahora se pueden hacer resumenes agrupando 
Niños.groupby("sex").agg(PromEdadSexo=("age", 'mean')).reset_index()
Niños.groupby["sex"] # Debe ser forzosamente con paréntesis

# Agrupación de dos o más 
Niños.groupby(["sex","class"]).agg(PromEdadSexo=("age", 'mean')
                                   ).reset_index()

# Omitir NA´s en el cálculo
titanic["age"].mean(skipna=True)
titanic["age"].mean() # muchas veces no es necesario filtrar NA´s

# Para filtrar y quitar los NA
titanic["age"].dropna()        # Opción 1

# Para filtrar y quitar los NA
titanic[~titanic["age"].isna()] # Opción 2

# Para filtrar y conservar los NA
titanic[titanic["age"].isna()]

# Comprobación
714+177

# Concatenar cálculos de subsets
# ¿Cuál es el promedio de edad de las personas de primera clase?
titanic[titanic['class']=="First"]['age'].mean() #primero subset, luego cálculo

# Ordenar de menor a mayor
titanic.sort_values(by="age", ascending=True)
# Ordenar de mayor a menor y guardar en un objeto
Adultos = titanic.sort_values(by="age", ascending=False)
Adultos


# Ejercicio 
# Crea un objeto que se llame "sobrevivientes" que contenga solo las personas
# que sobrevivieron y que son mayores de edad.

# ¿Cómo puedes comprobar con código que tu extracto es correcto?

# ¿Cuál es el promedio de la edad de las personas incluidas en "sobrevivientes"
# por clase 

# ¿Cuáles fueron los diferentes puntos de embarque?

# ¿Cuál es el porcentaje de NA´s hay en la variable deck?







# Crea un objeto que se llame "sobrevivientes" que contenga solo las personas
# que sobrevivieron y que son mayores de edad.
sobrevivientes = titanic[(titanic["survived"]==1) & (titanic["age"]>=18)]

# ¿Cómo puedes comprobar con código que tu extracto es correcto?
min(sobrevivientes["age"])
sobrevivientes["age"].min(), sobrevivientes["age"].max()
np.unique(titanic["survived"])
sobrevivientes["survived"].unique().tolist()

# ¿Cuál es el promedio de la edad de las personas incluidas en "sobrevivientes"
# por clase 
sobrevivientes.groupby("class").agg(PromEdadClase=("age", 'mean')).reset_index()

# ¿Cuáles fueron los diferentes puntos de embarque?
sobrevivientes["embark_town"].unique().tolist()
titanic["embark_town"].unique().tolist()

# ¿Cuál es el porcentaje de NA´s hay en la variable deck?
sobrevivientes["deck"].isna().mean()*100
len(sobrevivientes["deck"][sobrevivientes["deck"].isna()])
121/229













"""
Spyder Editor

Manipulación de datos. Tema 3: Expresiones regulares
Enero 2024, Mtro. Luis Amador
"""
# Paquetería/Librería
import pandas as pd
from unidecode import unidecode

# Vamos a trabajar con IMBD - Movies
# Carga la base de datos desde el archivo CSV
Movies = pd.read_csv(
    "datos/IMDB Movies.csv")

# Quitar comas y reemplazarlas por diagonales
Movies["Genre"].str.replace(',', '/')

# Agregar un espacio después de cada coma
Movies["Genre"].str.replace(',', ', ')

# Reemplazar directamente en nuestro dataframe
Movies["Genre"] = Movies["Genre"].str.replace(',', ', ')

# Subconjunto de la matriz que EMPIEZA con Gu
Movies[Movies["Director"].str.startswith('Gu')]
# Guardamos el dataset
SubsetGu = Movies[Movies["Director"].str.startswith('Gu')]
# Revisamos los únicos
SubsetGu["Director"].unique()

# Subconjunto de la matriz que CONTIENE Gu
Movies[Movies["Director"].str.contains('Gu')] # por default es sensible a MAY

# Subconjunto de la matriz que CONTIENE furious. NO sensible a MAY
Movies[Movies["Title"].str.contains('furious', case=False)]

# Subconjunto de la matriz que CONTIENE furious. Sensible a MAY
Movies[Movies["Title"].str.contains('furious', case=True)]

# Usando OR | en strings
Movies[Movies["Title"].str.contains('furious|year', case=False)]

# String a MAYÚSCULAS
Movies["Title"].str.upper()

# String a minúsculas
Movies["Title"].str.lower()

# Quitar acentos
prueba = Movies[Movies["Director"].str.contains('Andr')]
prueba["Director"]
prueba["Director"].apply(lambda x: unidecode(x))




"""
Spyder Editor

Manipulación de datos. Tema 4: Bases de datos relacionales
Mtro. Luis Amador
"""

import numpy as np 
import seaborn as sns
import pandas as pd
from datetime import datetime, timedelta

# Cargar el dataset directamente desde seaborn
penguins = sns.load_dataset("penguins")

# Revisar la estructura de la base
print(penguins.info())

# Vamos a crear un dataset complementario con información cualitativa
# Fijar la semilla para replicabilidad del dataframe
np.random.seed(123)

# Ajustar la distribución para que haya más pingüinos saludables que enfermos/heridos
status_distribution = ["Healthy"] * 80 + ["Injured"] * 10 + ["Sick"] * 10

# Asegurar que el total sea el mismo que el número de pingüinos en el dataset original
# Ajustar la longitud de status_distribution
status_distribution = np.resize(status_distribution, len(penguins))

# Mezclar aleatoriamente las categorías para que la distribución no sea ordenada
np.random.shuffle(status_distribution)

# Generar fechas de revisión médica entre mayo 2023 y enero 2025
start_date = datetime(2023, 5, 1)
end_date = datetime(2025, 1, 31)

# Función para generar una fecha aleatoria entre el rango especificado
def generate_random_date(start, end):
    return start + timedelta(days=np.random.randint(0, (end - start).days))

# Generar la columna de fechas de revisión médica
medical_review_dates = [generate_random_date(start_date, end_date) for _ in range(len(penguins))]

# Extraer solo el año de la fecha de revisión médica
medical_review_years = [date.year for date in medical_review_dates]

# Crear un dataset complementario con información cualitativa y fechas de revisión médica
penguins_temperament = pd.DataFrame({
    "behavior": np.random.choice(["Friendly", "Aggressive", "Curious", "Shy"], size=len(penguins)),
    "status": status_distribution,
    "last_medical_review_date": medical_review_dates,
    "review_year": medical_review_years
}, index=penguins.index)

# Aumentar el número de registros a aproximadamente 500
penguins_temperament = pd.concat([penguins_temperament] * 10, ignore_index=True)

# Asegurarse de que el número total de registros sea exactamente 500
penguins_temperament = penguins_temperament.iloc[:500]

# Quitar aleatoriamente 100 registros para que no coincidan los índices
penguins_temperament.drop(np.random.choice(penguins_temperament.index, 100, replace=False), inplace=True)

penguins_temperament.tail(1)

# Verificamos la distribución de los estados y las primeras filas
print(penguins_temperament["status"].value_counts())
print(penguins_temperament.head())

# Ahora sí podemos hacer la unión de 2 datasets

# Inner_join
# Unir los datasets usando el índice como ID (tienen diferentes índices)
penguins_combined = pd.merge(penguins, penguins_temperament, left_index=True, 
                             right_index=True, how="inner")

# Ver el dataset combinado
print(penguins_combined.head())

# Confirmar la unión
# Cuántos registros en penguins no tienen ID
penguins.index.isna().sum(), penguins_temperament.index.isna().sum()

# Cuántos IDs únicos hay en penguins
len(penguins.index.unique()), len(penguins_temperament.index.unique())

# Número de registros coincidentes en el inner join
len(penguins_combined)

# Outer_join
# Registros de penguins que no tienen correspondencia en penguins_temperament
penguins_anti_join = pd.merge(penguins, penguins_temperament, left_index=True, 
                              right_index=True, how='outer', 
                              indicator=True).query('_merge == "left_only"'
                                                    ).drop('_merge', axis=1)
len(penguins_anti_join) # tengo 77 registros que no empatan en ambas bases
344-77


# Full_join
# Unir penguins y penguins_temperament con un full_join
penguins_full_join = pd.merge(penguins, penguins_temperament, left_index=True, 
                              right_index=True, how='outer')



"""
Spyder Editor

Manipulación de datos. Tema 5: Importar y exportar diferentes tipos de bases
Mtro. Luis Amador
"""
# Paquetería/Librería
import pandas as pd
import numpy as np

# Ya sabemos importar bases de Comma Separated Values .csv 
# Ahora vamos a importar bases de Excel

# Datasets del banco mundial: https://data.worldbank.org/
# Buscamos: Life expectancy at birth, total (years)
# https://data.worldbank.org/indicator/SP.DYN.LE00.IN

# Sintáxis para cargar el excel
bd_vida = pd.read_excel(
    "datos/API_SP.DYN.LE00.IN.xls",
                        sheet_name='Data', skiprows=3, header=0)
# ImportError: 
# Missing optional dependency 'xlrd'. Install xlrd >= 1.0.0 for Excel support 
# Use pip or conda to install xlrd.
# pip install xlrd
# pip install openpyxl
# Y al final reiniciar el programa

# Seleccionamos solo las columnas que queremos trabajar
bd_vida = bd_vida.iloc[:,[0] + list(range(14, 66))]

# Transformamos la base con un gather
bd_vida=bd_vida.melt(id_vars=['Country Name'], var_name='year', value_name='EsperanzaVida')

# Identificar el tipo de variable
bd_vida["year"].dtype
# object ('O'): Generalmente cadenas (strings) u otros tipos de objetos.
# int64: Enteros de 64 bits.
# float64: Números de punto flotante de 64 bits.

# Preguntar directamente si es númerica
pd.api.types.is_numeric_dtype(bd_vida["year"])

# Preguntar directamente si es character
pd.api.types.is_string_dtype(bd_vida["year"])

# Forzar una variable character a numérica
bd_vida["year"] = pd.to_numeric(bd_vida["year"], errors='coerce')

# Confirmamos
pd.api.types.is_numeric_dtype(bd_vida["year"])

# Rango de la esperanza de vida
[bd_vida["EsperanzaVida"].min(), bd_vida["EsperanzaVida"].max()]

# Ejercicio: 
# 1. ¿Cuál es el promedio de la Esperanza de Vida?
# 2. ¿Cuántos países diferentes hay en la base? ¿Es correcto el dato?
# 3. ¿Qué país tiene la Esperanza de vida más baja en los últimos 50 años?
# 4. ¿Cuál es la mejor de Esperanza de Vida calculada en México?






# 1
bd_vida["EsperanzaVida"].mean(skipna=True)
# 2
len(bd_vida["Country Name"].unique())
bd_vida["Country Name"].unique() # Hay regiones agrupadas
# 3
bd_vida.sort_values(by="EsperanzaVida", ascending=False)
# 4
bd_vida[bd_vida["Country Name"]=="Mexico"].sort_values(
    by="EsperanzaVida", ascending=False).head()



# SPSS, SAV, y otros 
# Por primera vez hay que correr en consola: pip install pyreadstat
import pyreadstat # STATA

# Cargar la base
Cohousing, metadatos = pyreadstat.read_sav(
    "datos/Cohousing.sav")

# Rangos salariales
Cohousing["salariomensual"].unique()

# Las características típicas de la vivienda hacen referencia a:
#CFV1 - Prefiero una vivienda que sea adaptable a mis necesidades.
#CFV2 - Me importa que mi vivienda sea amplia.
#CFV3 - Prefiero viviendas con espacios abiertos.
#CFV4 - Prefiero viviendas con espacios abiertos como terraza o roof garden.
#CFV5 - Si pudiera, elegiría una vivienda espaciosa.

# Obtener el promedio de las 5 variables que miden las características 
# de la vivienda por género, para identificar cuál les resulta más importante.
Cohousing.groupby("genero").agg(
    mean_CFV1=("CFV1", 'mean'),
    mean_CFV2=("CFV2", 'mean'),
    mean_CFV3=("CFV3", 'mean'),
    mean_CFV4=("CFV4", 'mean'),
    mean_CFV5=("CFV5", 'mean'))

# Rango de escala likert
[Cohousing["CFV1"].min(), Cohousing["CFV1"].max()] # 1-7

# Cuidar construcción de las preguntas para obtener contraste
# CFV2 vs CFV5
# CFV3 vs CFV4

# Muestra los dos géneros y su promedio de edad correspondiente
Cohousing[["genero", "edad"]].groupby("genero").agg(
    promedio_edad=("edad", 'mean'))


# Exportar un dataframe a .csv
Cohousing.to_csv(
    "datos/Cohousing.csv",
    index=False)

# Exportar un dataframe a .xlsx
Cohousing.to_excel(
    "datos/Cohousing.xlsx",
    index=False)



"""
Spyder Editor

Manipulación de datos. Tema 6: Gráficas con matplot
Mtro. Luis Amador
"""

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

names = ['sepal_length', 'sepal_width', 'petal_length', 'petal_width', 'species']
df = pd.read_csv(
    "datos/iris.txt", 
    header = None, names = names) 

# Scatterplot
plt.figure(figsize=(14,8))
ax = df[df.species=='Iris-setosa'].plot.scatter(
    x='sepal_length', y='sepal_width', label='Setosa')
df[df.species=='Iris-versicolor'].plot.scatter(
    x='sepal_length', y='sepal_width', color='red', label='Versicolor', ax=ax)
df[df.species=='Iris-virginica'].plot.scatter(
    x='sepal_length', y='sepal_width', color='orange', label='Virginica', ax=ax)
ax.set_xlabel("Sepal Length")
ax.set_ylabel("Sepal Width")
ax.set_title("Relationship between Sepal Length and Width")
plt.show()

# Quitar "Mute inline plotting"

# Histograma
df.hist(edgecolor='black', linewidth=1)
plt.show()

# Densidad
df.plot(kind = "density", figsize=(10,8))

# Boxplot
df.boxplot(by = 'species', figsize = (16,8))

# Violinplot
plt.figure(figsize=(14,10))
plt.subplot(2,2,1)
sns.violinplot(x='species', y='sepal_length', data=df, size=5)
plt.subplot(2,2,2)
sns.violinplot(x='species', y='sepal_width', data=df, size=5)
plt.subplot(2,2,3)
sns.violinplot(x='species', y='petal_length', data=df, size=5)
plt.subplot(2,2,4)
sns.violinplot(x='species', y='petal_width', data=df, size=5)

# Combinación con seaborn 
sns.jointplot(x = 'sepal_length', y = 'sepal_width', data = df)

# Pairplot 
sns.pairplot(data = df, hue = 'species', size = 3)

# Correlograma
plt.figure(figsize=(7,4)) 
sns.heatmap(df.corr(),cbar = True, square = True, annot=True, fmt='.2f',
            annot_kws={'size': 15},cmap='Dark2') 
plt.show()

# Más en: https://gist.github.com/rabiulcste/33d985ab55820353181f9727a9496a81

#### Mostrar Gwalker #####
import streamlit as st
import pygwalker as pyg

st.title("Explorador de datos interactivo")

pyg_html = pyg.walk(df, return_html=True)
st.components.v1.html(pyg_html, height=800, scrolling=True)



