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

## Data

![Pipeline](docs/pipeline.png)

The data is updated daily until the final. Each tab shows the date it was last viewed ("Data as of").

## Files

| File | Purpose |
|---|---|
| `app.py` | The Streamlit app |
| `requirements.txt` | Python packages |
| `.streamlit/config.toml` | Forces the light theme |
| `World Cup U17.csv.gz` | Event data used by the player maps |
| `Player Season Stats - World Cup U17.xlsx` | Player stats used by the two stats tabs |
| `docs/pipeline.png` | The diagram above |

## Run it locally

```
pip install -r requirements.txt
streamlit run app.py
```

## Notes

- A player's position group is the one they played most.
- There is no minimum-minutes filter, so players with very few minutes can have extreme per-90 numbers.
- Data: Opta / Stats Perform.

Made by **Kirolos Magdy**
