# CLUTCH — NBA Intelligence System

Advanced AI prediction system with full W/L transparency.

## Features
- 14+ weighted analytical factors per prediction
- Monte Carlo simulation (10,000 runs) for Q1 win probability
- ESPN Scoreboard + NBA Stats API + Injury Reports
- **Auto-grading** — predictions grade themselves after games finish
- **Manual grade buttons** — mark WIN/LOSS yourself, no black box
- Live countdown timers to tip-off (CAT timezone)
- Animated particle background + shimmer effects
- Full record display: W–L streak, win rate meter, by-bet-type breakdown

## Data Sources (all free, no key needed)
| Source | Data |
|--------|------|
| ESPN Scoreboard API | Live scores, schedules, embedded odds |
| NBA Stats API | ORTG, DRTG, Pace, eFG%, TS%, W% |
| NBA Hustle Stats | Contested shots, charges, box-outs |
| ESPN Injuries API | Real-time injury report |

## Optional API Key
**The Odds API** — 500 free req/month at https://the-odds-api.com  
The app works fully without it (uses ESPN embedded odds as fallback).

## Deploy on Streamlit Cloud

1. Push this repo to GitHub
2. Go to https://share.streamlit.io
3. Connect your repo → set `app.py` as main file
4. Add `ODDS_API_KEY` in App Settings → Secrets (optional)
5. Deploy 🚀

## Local Dev
```bash
pip install -r requirements.txt
streamlit run app.py
```

## W/L Grading
- **Auto**: Hit "🔄 Auto-Grade" in the Results tab — fetches ESPN game summaries
- **Manual**: Each pending pick has ✅ WIN and ❌ LOSS buttons for immediate transparency
- Results persist in local SQLite (`clutch_nba.db`)

## File Structure
```
app.py                  # Main app
requirements.txt        # Dependencies
secrets_toml.example    # Secrets template
.gitignore
.streamlit/
  secrets.toml          # Your real secrets (never commit)
```
