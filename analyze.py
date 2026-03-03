import json
from collections import Counter
from datetime import datetime, timezone, timedelta
import matplotlib.pyplot as plt

with open("watch-history.json", encoding="utf-8") as f:
    history = json.load(f)

# Chart 1: Top 20 channels
counts = Counter(
    entry["subtitles"][0]["name"]
    for entry in history
    if entry.get("subtitles")
)

top20 = counts.most_common(20)
channels, views = zip(*top20)

fig, ax = plt.subplots(figsize=(12, 7))
bars = ax.barh(channels[::-1], views[::-1])
ax.bar_label(bars, padding=4)
ax.set_xlabel("Watch count")
ax.set_title("Top 20 Most Watched Channels")
plt.tight_layout()
plt.savefig("top_artists.png", dpi=150, bbox_inches="tight")
print("Saved top_artists.png")

# Chart 2: Time of day activity
local_tz = datetime.now().astimezone().tzinfo
hour_counts = Counter(
    datetime.fromisoformat(entry["time"].replace("Z", "+00:00"))
    .astimezone(local_tz).hour
    for entry in history
    if entry.get("time")
)

hours = list(range(24))
activity = [hour_counts.get(h, 0) for h in hours]
labels = [f"{h:02d}:00" for h in hours]

fig, ax = plt.subplots(figsize=(12, 5))
ax.bar(hours, activity)
ax.set_xticks(hours)
ax.set_xticklabels(labels, rotation=45, ha="right")
ax.set_xlabel("Hour of day (local time)")
ax.set_ylabel("Videos watched")
ax.set_title("Watch Activity by Time of Day")
plt.tight_layout()
plt.savefig("time_of_day.png", dpi=150, bbox_inches="tight")
print("Saved time_of_day.png")

# Chart 3: YouTube Music listens over time by month
music_entries = [e for e in history if e.get("header") == "YouTube Music" and e.get("time")]
month_counts = Counter(
    datetime.fromisoformat(e["time"].replace("Z", "+00:00"))
    .astimezone(local_tz).strftime("%Y-%m")
    for e in music_entries
)

months = sorted(month_counts)
plays = [month_counts[m] for m in months]
labels = [datetime.strptime(m, "%Y-%m").strftime("%b %Y") for m in months]

fig, ax = plt.subplots(figsize=(14, 5))
ax.bar(range(len(months)), plays)
ax.set_xticks(range(len(months)))
ax.set_xticklabels(labels, rotation=45, ha="right")
ax.set_xlabel("Month")
ax.set_ylabel("Songs played")
ax.set_title("YouTube Music Listening Over Time")
plt.tight_layout()
plt.savefig("music_over_time.png", dpi=150, bbox_inches="tight")
print("Saved music_over_time.png")
