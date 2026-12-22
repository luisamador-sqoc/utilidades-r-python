# ======================================================================
# Mapa de calor de la temperatura por hora en el aeropuerto JFK (nycflights13).
#
# Entradas: ninguna
# Salidas: en pantalla
# Paquetes: dplyr, ggExtra, ggplot2, lubridate, nycflights13, tidyr, viridis
# Ejecutar desde la carpeta principal del repositorio.
# ======================================================================

# HeatMap
library(ggplot2)
library(dplyr) 
library(viridis) # paleta de colores
library(lubridate) 
library(ggExtra) # opciones adicionales a ggplot
library(tidyr)
library(nycflights13) # contiene el dataset weather

# Cargar el dataset weather en el objeto df
df <- weather

# Preprocesar la data
df <- df %>% 
  mutate(date = make_date(year, month, day),
         hour = hour(time_hour),
         temp = temp, 
         month = factor(month, labels = month.abb),
         day = day(date)) %>%
  filter(origin == "JFK")  # Filtrando por aeropuerto de origen JFK (porque hay 3)

df

# Eliminar variables que no vamos a utilizar 
df <- df %>% select(origin, day, hour, month, year, temp) %>%
  fill(temp) # opcional: rellena valores de NA con el valor inmediato

# Obtener "stationid" como "origin" (aeropuerto)
statno <- unique(df$origin)

# Crear las características del gráfico
HeatMapPlot <- ggplot(df, aes(day, hour, fill = temp)) +
  geom_tile(color = "white", size = 0.1) + 
  scale_fill_viridis(name = "Simbología de temperatura", option = "C") +
  facet_grid(year ~ month) +
  scale_y_continuous(trans = "reverse", breaks = unique(df$hour)) +
  scale_x_continuous(breaks = c(1, 10, 20, 31)) +
  theme_minimal(base_size = 8) +
  labs(title = paste("Temperatura por horas del aeropuerto", statno), 
       x = "Días", 
       y = "Horas") +
  theme(legend.position = "bottom") +
  theme(plot.title = element_text(size = 14)) +
  theme(axis.text.y = element_text(size = 6)) +
  theme(strip.background = element_rect(colour = "white")) +
  theme(plot.title = element_text(hjust = 0)) +
  theme(axis.ticks = element_blank()) +
  theme(axis.text = element_text(size = 7)) +
  theme(legend.title = element_text(size = 8)) +
  theme(legend.text = element_text(size = 6)) +
  removeGrid() # ggExtra

HeatMapPlot # ver el gráfico


