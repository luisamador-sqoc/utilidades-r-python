# ======================================================================
# Extrae el texto de un PDF escaneado con OCR y lo guarda en Word.
#
# Entradas: datos/documento.pdf
# Salidas: resultados/documento.docx
# Paquetes: officer, pdftools, tesseract
# Ejecutar desde la carpeta principal del repositorio.
# ======================================================================

# Instala las bibliotecas si aún no lo has hecho
# install.packages("pdftools")
# install.packages("tesseract")
# install.packages("officer")

# Carga las bibliotecas
library(pdftools)
library(tesseract)
library(officer)

# Especifica la ruta del archivo PDF
pdf_path <- "datos/documento.pdf"

# Convierte las páginas del PDF en imágenes
images <- pdftools::pdf_convert(pdf_path, dpi = 600)

# Aplica OCR a cada imagen y almacena el texto
texts <- lapply(images, tesseract::ocr)

# Imprime el texto de cada página
print(texts)

# Combina todos los elementos de texto en un solo string
all_text <- paste(unlist(texts), collapse="\n")

# Escribe el texto combinado en un archivo .txt
#writeLines(all_text, con = "resultados/prueba.txt")

# Crear un nuevo documento de Word
doc <- read_docx()

# Añadir texto al documento
doc <- doc %>% body_add_par(all_text, style = "Normal")

# Guardar el documento
print(doc, target = "resultados/documento.docx")

