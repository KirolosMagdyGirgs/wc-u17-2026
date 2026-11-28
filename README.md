# World Cup U17 Player Analytics

A Streamlit app to find and study the standout young players at the FIFA U-17 World Cup.

**Live app:** https://wc-u17-26.streamlit.app

- **Player Total Stats**: season totals for every player with a rank for each stat, filtered by position, team and player.
- **Player p90 Stats**: the same stats per 90 minutes.
- **Player Maps**: event maps for any player (passes received, dribbles, key passes, shots, defensive actions and more).

Updated daily until the final.

## Data pipeline

![Pipeline](docs/pipeline.png)

## Files

| File | Purpose |
|---|---|
| `app.py` | The Streamlit app |
| `requirements.txt` | Python packages |
| `.streamlit/config.toml` | Forces the light theme |
| `World Cup U17.csv.gz` | Event data used by the player maps |
| `Player Season Stats - World Cup U17.xlsx` | Player stats used by the two stats tabs |
| `docs/pipeline.png` | The pipeline diagram above |

Made by **Kirolos Magdy**
