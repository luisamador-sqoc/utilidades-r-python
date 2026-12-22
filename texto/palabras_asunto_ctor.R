# ======================================================================
# Identifica qué palabras del asunto de un correo se asocian con mayor tasa de clics (CTOR). Usa datos simulados.
#
# Entradas: ninguna
# Salidas: en pantalla
# Paquetes: ggwordcloud, tidytext, tidyverse, tm
# Ejecutar desde la carpeta principal del repositorio.
# ======================================================================

# Librerías
library(tidyverse)
library(tidytext)
library(tm)  # Para diccionario de stop_words en español

# Fijar la semilla
set.seed(123)

# Obtener lista de stopwords en español
stopwords_es <- stopwords("es") %>% as_tibble() %>% rename(word = value)

# Simulación de datos (reemplázala con tu base real)
df <- data.frame(
  GCMA_ID = 1:200,
  Asunto_Correo = sample(c("No te pierdas el informe", "Últimos detalles disponibles", 
                           "Descubre las novedades en salud", 
                           "Importante: actualización inmediata"), 200, replace = TRUE),
  Entregados = sample(500:1000, 200, replace = TRUE),
  Abiertos = sample(100:500, 200, replace = TRUE),
  Click = sample(10:200, 200, replace = TRUE)
)

# Calcular métricas
df <- df %>%
  mutate(OR = (Abiertos / Entregados) * 100,
         CTOR = (Click / Abiertos) * 100)

# Tokenizar los títulos de los correos (convertir a palabras individuales)
tokens <- df %>%
  select(GCMA_ID, Asunto_Correo, CTOR) %>%
  unnest_tokens(word, Asunto_Correo) %>%  # Divide los títulos en palabras
  anti_join(stopwords_es, by = "word")  # Elimina palabras vacías en español

# Contar frecuencia de cada palabra
word_freq <- tokens %>%
  count(word, sort = TRUE)

# Calcular correlación de cada palabra con CTOR%
word_corr <- tokens %>%
  group_by(word) %>%
  summarize(mean_ctor = mean(CTOR, na.rm = TRUE), n = n()) %>%
  arrange(desc(mean_ctor))  # Ordenar por la correlación con CTOR

# Mostrar palabras más influyentes
word_corr

# Visualización de palabras con mayor impacto en CTOR
word_corr %>%
  filter(n > 5) %>%  # Filtrar palabras que aparecen en al menos 5 títulos
  ggplot(aes(x = reorder(word, mean_ctor), y = mean_ctor)) +
  geom_col(fill = "steelblue") +
  coord_flip() +
  labs(title = "Palabras más asociadas con alto CTOR",
       x = "Palabra",
       y = "CTOR% promedio") +
  theme_minimal()

# Interpretación del resultado de mean_ctor:
#
# - El valor de mean_ctor representa el CTOR% promedio de los correos que contienen una palabra específica en el asunto.
# - Si una palabra tiene mean_ctor = 35, significa que, en promedio, el 35% de las personas que abrieron el correo también hicieron clic en el enlace dentro de él.
# - Las palabras con un mean_ctor más alto están más asociadas con un mejor desempeño en la interacción con el correo.
# - Podemos usar estos resultados para identificar qué palabras son más efectivas y optimizar los títulos en futuras campañas.

# Librería para nube de palabras
#install.packages("ggwordcloud")
library(ggwordcloud)

# Crear una nube de palabras con word_corr
word_corr %>%
  filter(n > 5) %>%  # Filtrar palabras con al menos 5 apariciones
  ggplot(aes(label = word, size = n, color = mean_ctor)) +
  geom_text_wordcloud() +
  scale_size_area(max_size = 10) +  # Ajusta el tamaño máximo de las palabras
  scale_color_gradient(low = "blue", high = "red") +  # Colores según CTOR%
  #labs(title = "Nube de palabras basada en frecuencia de CTOR%",
  #     color = "CTOR% promedio") +
  theme_minimal()

