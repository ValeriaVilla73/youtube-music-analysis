# YouTube Watch History Analyzer

Analyzes your personal YouTube watch history data and generates visualizations to reveal listening and viewing patterns.

## What It Does

The script reads your exported `watch-history.json` from Google Takeout and produces three charts:

1. **Top 20 Most Watched Channels** (`top_artists.png`) — a horizontal bar chart ranking the channels you've watched most.
2. **Watch Activity by Time of Day** (`time_of_day.png`) — a bar chart showing which hours of the day you watch the most, in your local timezone.
3. **YouTube Music Listening Over Time** (`music_over_time.png`) — a monthly bar chart of how many songs you played on YouTube Music.

## Technologies Used

- **Python 3** — core language
- **matplotlib** — chart generation
- **json / collections / datetime** — standard library modules for parsing and aggregating data

## How to Run

### 1. Export your YouTube watch history

1. Go to [Google Takeout](https://takeout.google.com)
2. Deselect all, then select **YouTube and YouTube Music**
3. Under YouTube, choose only **History** → **Watch history**
4. Export and download the archive
5. Extract `watch-history.json` from the `Takeout/YouTube and YouTube Music/history/` folder

### 2. Set up the environment

```bash
pip install matplotlib
```

### 3. Place the data file

Copy `watch-history.json` into the project directory (same folder as `analyze.py`).

### 4. Run the script

```bash
python analyze.py
```

The three chart images will be saved in the same directory.


## Screenshots
![Top Artists](top_artists.png)
![Time of Day](time_of_day.png)
![Music Over Time](music_over_time.png)