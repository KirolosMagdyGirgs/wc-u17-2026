# World Cup U17 Player Analytics

A Streamlit app for finding and studying the standout young players at the FIFA U-17 World Cup.

**Live app:** https://wc-u17-26.streamlit.app

## What it does

| Tab | What you get |
|---|---|
| **Player Total Stats** | Season totals for every player, with a rank for each stat. Filter by position group (or **All**), team and player. |
| **Player p90 Stats** | The same stats per 90 minutes, ranked the same way. |
| **Player Maps** | Event maps for any player: passes received, dribbles, key and progressive passes, shots, defensive actions, tackles, recoveries and interceptions. |

Tips:
- Choose **All** positions and click a stat column (for example *Goals*) to see the tournament leader.
- Rank colours go from green (best) to red (worst). For negative stats such as fouls or lost duels, lower is better.

## How the data gets there

![Pipeline](docs/pipeline.png)

Every day at 9 PM (Egypt time) a scheduled task on my PC runs `run_daily.py`, which:

1. runs **Notebook 1** to download the event data of all played matches and saves `World Cup U17.xlsx`;
2. runs **Notebook 2** to build the player stats table (totals, per 90, percentiles, positions) and saves `Player Season Stats - World Cup U17.xlsx`;
3. runs `compress.py` to shrink the event data into `World Cup U17.csv.gz` (about 5 MB, small enough for GitHub);
4. commits and pushes the two data files, and Streamlit redeploys on its own.

If any step fails, nothing is pushed and the app keeps showing the last good data. A log of each run is written to `logs/`. The job stops after the final (15 Dec 2026).

## Files

| File | Purpose |
|---|---|
| `app.py` | The Streamlit app |
| `requirements.txt` | Python packages for Streamlit Cloud |
| `.streamlit/config.toml` | Forces the light theme |
| `compress.py` | Shrinks the event data to `.csv.gz` |
| `run_daily.py` | Runs the notebooks, compresses, pushes to GitHub |
| `World Cup U17.csv.gz` | Event data used by the player maps |
| `Player Season Stats - World Cup U17.xlsx` | Player stats used by the two stats tabs |
| `docs/pipeline.png` | The pipeline diagram above |

The notebooks (`Season data ...ipynb`, `Season player stats ...ipynb`) are kept on my PC and are not part of the repo.

## Run it locally

```
pip install -r requirements.txt
streamlit run app.py
```

## Update the data by hand

```
python run_daily.py
```

This needs the two notebooks, Jupyter, and the helper files they read from `D:\Projects\football analysis\` (`typeid_dict 6-1-2024.xlsx`, `Opta Qualifiers.xlsx`, `team foramion id (version 1).xlsx`).

## Daily schedule (Windows)

Create the task in PowerShell, using the path to your Python:

```
$py = "C:\path\to\python.exe"
$a = New-ScheduledTaskAction -Execute $py -Argument '"D:\Projects\Football analysis\u17 files - 28-11-2026\run_daily.py"'
$t = New-ScheduledTaskTrigger -Daily -At 9pm
$s = New-ScheduledTaskSettingsSet -StartWhenAvailable -ExecutionTimeLimit (New-TimeSpan -Hours 3)
Register-ScheduledTask -TaskName "WC U17 daily update" -Action $a -Trigger $t -Settings $s
```

## Notes

- Positions come from the events: a player's position group is the one they played most.
- No minimum-minutes filter is applied, so players with very few minutes can have extreme per-90 numbers.
- Data: Opta / Stats Perform event and season data.

Made by **Kirolos Magdy**
