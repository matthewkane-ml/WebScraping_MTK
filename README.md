# Web Scraping — Spotify Top 100 Most-Streamed Songs

> A complete data pipeline that scrapes Wikipedia's Spotify streaming chart, cleans the data, persists it in SQLite, and produces three Seaborn visualizations — all without a paid API.

---

## Problem

Real-world data often isn't served up in a clean CSV. Web scraping is the skill that bridges the gap between data that exists on a webpage and data you can actually analyse. This project builds a full end-to-end pipeline: HTTP request → HTML parsing → DataFrame cleaning → SQL persistence → visualization.

## Data Source

- **URL:** [Wikipedia — List of most-streamed songs on Spotify](https://en.wikipedia.org/wiki/List_of_most-streamed_songs_on_Spotify)
- **Extracted:** Top 100 songs with rank, song title, artist, streams (billions), and release date
- **Method:** `pandas.read_html()` against the live Wikipedia page (27 tables found; `tables[0]` contains the ranking)

## Pipeline

| Step | Tool | Description |
|---|---|---|
| 1 | `requests` | GET the Wikipedia page (status 200 ✓) |
| 2 | `pandas.read_html()` | Parse all 27 HTML tables; select the ranking table |
| 3 | `pandas` | Clean: strip `[n]` citation tags, filter non-numeric rows, cast streams to `float`, parse dates |
| 4 | `sqlite3` | Persist 100 rows to `spotify_top_songs.db` → `most_streamed` table |
| 5 | `seaborn` | Three charts (see below) |

## Visualizations

1. **Top 10 most-streamed songs** (horizontal bar chart) — "Blinding Lights" by The Weeknd leads at 4.765B streams, followed by "Shape of You" (Ed Sheeran, 4.282B) and "Someone You Loved" (Lewis Capaldi, 3.845B)
2. **Songs by release year** (count plot) — shows which years contributed most songs to the all-time top 100; the chart reveals a concentration in the 2016–2022 era
3. **Artists with the most entries** (bar chart) — identifies which artists appear multiple times in the top 100

## Key Findings

- The #1 most-streamed song of all time on Spotify is **"Blinding Lights"** by The Weeknd with **4.765 billion streams**
- The top 100 spans release dates from 1998 ("Iris" by Goo Goo Dolls) to 2022, but the vast majority were released post-2015
- Streaming totals drop off sharply after the top ~20 — the distribution is heavily right-skewed

## Tech Stack

`Python` · `requests` · `BeautifulSoup` · `pandas` · `SQLite` · `Seaborn` · `Matplotlib`

## Run It Locally

```bash
git clone https://github.com/matthewkane-ml/WebScraping_MTK.git
cd WebScraping_MTK
pip install -r requirements.txt

# Full solution
jupyter notebook src/solution.ipynb

# Or run the standalone script
python src/app.py
```

The working notebook is `src/explore.ipynb`. `src/solution.ipynb` contains the complete implementation.

## What I'd Do Next

- Schedule the scraper to run weekly and track how stream counts change over time — turning a one-off snapshot into a time series
- Extend to the "Most-streamed artists" Wikipedia page and join artist-level data with song-level data for richer analysis
- Add error handling for Wikipedia page structure changes (the table index or column names could shift between edits)

---

**Author:** Matthew Kane — [LinkedIn](https://www.linkedin.com/in/thomas-k-392094410/) · [GitHub portfolio](https://github.com/matthewkane-ml)
