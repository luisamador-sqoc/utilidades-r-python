# ======================================================================
# Genera un menú al azar a partir de listas de platillos, sopas y guarniciones.
#
# Entradas: ninguna
# Salidas: en pantalla
# Paquetes: ninguno
# Ejecutar desde la carpeta principal del repositorio.
# ======================================================================

# ============================================================
#  Generador de Menú Aleatorio
#  Ajusta las variables de abajo según lo que necesites
# ============================================================

# --- VARIABLES DE CONFIGURACIÓN ---
num_platillos   <- 2   # Número de platillos a seleccionar
num_sopas       <- 0   # Número de sopas a seleccionar
num_guarniciones <- 2  # Número de guarniciones a seleccionar

# --- DATOS DEL EXCEL (extraídos de Ideas.xlsx) ---
comidas <- data.frame(
  Comida = c(
    "Milanesas de res", "Pechuga empanizada", "Pasta bolognesa", "Albondigas",
    "Pollo al pibil", "Pollo al limón", "Alambre", "Pechuga asada",
    "Tacos dorados de pollo", "Tacos dorados de res", "Tinga", "Ensalada de atún",
    "Encacahuatadas", "Bistec en pastilla con papas", "Picadillo", "Tortas de papa",
    "Tortas de espinaca", "Tortas de pollo", "Croquetas de atún", "Tortitas de brocoli",
    "Pescado empapelado", "Carne en su jugo", "Calabazas rellenas de carne molida",
    "Tacos lechuga, pollo y aguacate", "Salpicon de res",
    "Calabazas a la mexicana", "Papas al horno",
    "Ensalada (mango, panela, espinaca, lechuga, jitomate y germinado)",
    "Ensalada (aguacate, pechuga asada, lechuga, espinaca, jitomate)",
    "Ensalada (pollo lemon pepper, jitomate cherry, elote, espinaca, lechuga)",
    "Ejotes salteados", "Vegetales salteados", "Coliflor al horno", "Papas cambray",
    "Caldo de pollo", "Sopa aguada", "Arroz", "Lentejas", "Habas",
    "Caldo de res", "Mole de olla"
  ),
  Tipo = c(
    rep("Platillo", 25),
    rep("Guarnición", 9),
    rep("Sopa", 7)
  ),
  stringsAsFactors = FALSE
)

# --- FUNCIÓN PARA SELECCIONAR ---
seleccionar <- function(df, tipo, n) {
  opciones <- df$Comida[df$Tipo == tipo]
  if (n > length(opciones)) {
    warning(paste("Solo hay", length(opciones), "opciones de tipo", tipo, "- se usarán todas."))
    n <- length(opciones)
  }
  sample(opciones, n)
}

# --- GENERAR MENÚ ---
set.seed(NULL)  # Semilla aleatoria (quita esta línea si quieres reproducibilidad)

platillos_sel   <- seleccionar(comidas, "Platillo",   num_platillos)
sopas_sel       <- seleccionar(comidas, "Sopa",       num_sopas)
guarniciones_sel <- seleccionar(comidas, "Guarnición", num_guarniciones)

# --- MOSTRAR RESULTADOS ---
cat("╔══════════════════════════════════════╗\n")
cat("         🍽️  MENÚ DEL DÍA 🍽️\n")
cat("╚══════════════════════════════════════╝\n\n")

cat("🥣 SOPA(S):\n")
for (i in seq_along(sopas_sel)) cat(sprintf("  %d. %s\n", i, sopas_sel[i]))

cat("\n🍖 PLATILLO(S):\n")
for (i in seq_along(platillos_sel)) cat(sprintf("  %d. %s\n", i, platillos_sel[i]))

cat("\n🥗 GUARNICIÓN(ES):\n")
for (i in seq_along(guarniciones_sel)) cat(sprintf("  %d. %s\n", i, guarniciones_sel[i]))

cat("\n¡Buen provecho! 😊\n")