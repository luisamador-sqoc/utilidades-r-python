# ======================================================================
# Demostración del paquete explore con iris: reporte, árbol de decisión, XGBoost, bosque aleatorio y regresión logística.
#
# Entradas: ninguna
# Salidas: resultados/reporte.html
# Paquetes: explore, promises, randomForest, tidyverse, xgboost
# Ejecutar desde la carpeta principal del repositorio.
# ======================================================================

#install.packages("explore")
library(explore)
#install.packages("promises")
library(promises)
library(tidyverse)
#install.packages("xgboost")
library(xgboost)
#install.packages("randomForest")
library(randomForest)

# ✅ Explora tu dataset en 1 segundo 🚀 
explore(iris)

# ✅ Crea INFORMES PROFESIONALES con solo un comando
iris %>% report(output_file = "reporte.html", 
                output_dir = "resultados/")


# ✅ Construye ÁRBOLES DE DECISIÓN sin esfuerzo 🌳 
iris %>% explain_tree(target = Species)

# 🏆 XGBoost
iris %>% explain_xgboost(target = Species)

#🌲 Random Forest
iris %>% explain_forest(target = Species)

#📈 Regresión Logística
iris %>% explain_logreg(target = Species)
