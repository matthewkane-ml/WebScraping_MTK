# Web Scraping — Top 100 Canciones Más Escuchadas en Spotify

> Un pipeline de datos completo que extrae la tabla de Spotify de Wikipedia, limpia los datos, los persiste en SQLite y genera tres visualizaciones con Seaborn — sin necesidad de una API de pago.

---

## Problema

Los datos del mundo real a menudo no vienen en un CSV limpio. El web scraping es la habilidad que cierra la brecha entre los datos que existen en una página web y los datos que puedes analizar. Este proyecto construye un pipeline completo de principio a fin: solicitud HTTP → análisis HTML → limpieza en DataFrame → persistencia SQL → visualización.

## Fuente de Datos

- **URL:** [Wikipedia — Lista de canciones más escuchadas en Spotify](https://en.wikipedia.org/wiki/List_of_most-streamed_songs_on_Spotify)
- **Extraído:** Top 100 canciones con posición, título, artista, reproducciones (miles de millones) y fecha de lanzamiento
- **Método:** `pandas.read_html()` sobre la página de Wikipedia en vivo (27 tablas encontradas; `tables[0]` contiene el ranking)

## Pipeline

| Paso | Herramienta | Descripción |
|---|---|---|
| 1 | `requests` | GET a la página de Wikipedia (estado 200 ✓) |
| 2 | `pandas.read_html()` | Analizar las 27 tablas HTML; seleccionar la tabla de ranking |
| 3 | `pandas` | Limpiar: eliminar etiquetas de cita `[n]`, filtrar filas no numéricas, convertir reproducciones a `float`, parsear fechas |
| 4 | `sqlite3` | Persistir 100 filas en `spotify_top_songs.db` → tabla `most_streamed` |
| 5 | `seaborn` | Tres gráficos (ver abajo) |

## Visualizaciones

1. **Top 10 canciones más escuchadas** (gráfico de barras horizontal) — "Blinding Lights" de The Weeknd lidera con 4.765B reproducciones, seguida de "Shape of You" (Ed Sheeran, 4.282B) y "Someone You Loved" (Lewis Capaldi, 3.845B)
2. **Canciones por año de lanzamiento** (gráfico de conteo) — muestra qué años aportaron más canciones al top 100 histórico; el gráfico revela una concentración en la era 2016–2022
3. **Artistas con más entradas** (gráfico de barras) — identifica qué artistas aparecen varias veces en el top 100

## Hallazgos Clave

- La canción más escuchada de todos los tiempos en Spotify es **"Blinding Lights"** de The Weeknd con **4.765 miles de millones de reproducciones**
- El top 100 abarca fechas de lanzamiento desde 1998 ("Iris" de Goo Goo Dolls) hasta 2022, pero la gran mayoría fueron lanzadas después de 2015
- Los totales de reproducciones caen bruscamente tras las primeras ~20 canciones — la distribución tiene una fuerte asimetría positiva

## Stack Tecnológico

`Python` · `requests` · `BeautifulSoup` · `pandas` · `SQLite` · `Seaborn` · `Matplotlib`

## Ejecutar Localmente

```bash
git clone https://github.com/matthewkane-ml/WebScraping_MTK.git
cd WebScraping_MTK
pip install -r requirements.txt

# Solución completa
jupyter notebook src/solution.ipynb

# O ejecutar el script independiente
python src/app.py
```

El notebook de trabajo es `src/explore.ipynb`. `src/solution.ipynb` contiene la implementación completa.

## Próximos Pasos

- Programar el scraper para que se ejecute semanalmente y rastrear cómo cambian los conteos de reproducciones a lo largo del tiempo — convirtiendo una instantánea única en una serie temporal
- Extender a la página de Wikipedia "Artistas más escuchados" y combinar datos a nivel de artista con datos a nivel de canción para un análisis más rico
- Añadir manejo de errores ante cambios en la estructura de la página de Wikipedia (el índice de la tabla o los nombres de las columnas podrían cambiar entre ediciones)

---

**Autor:** Matthew Kane — [LinkedIn](https://www.linkedin.com/in/thomas-k-392094410/) · [Portafolio GitHub](https://github.com/matthewkane-ml)
