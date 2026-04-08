"""
╔══════════════════════════════════════════════════════════════╗
║                  CLUTCH — NBA Intelligence                   ║
║  Advanced AI Predictions · Live Data · Full Transparency     ║
║  ESPN · NBA Stats · BallDontLie · Advanced Analytics         ║
╚══════════════════════════════════════════════════════════════╝
"""

import streamlit as st
import requests
import sqlite3
import json
import pandas as pd
import numpy as np
import re
import hashlib
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple, Any
import time
from dataclasses import dataclass, field
import streamlit.components.v1 as components

# ══════════════════════════════════════════════════════════════
#  PAGE CONFIG
# ══════════════════════════════════════════════════════════════
st.set_page_config(
    page_title="CLUTCH · NBA Intelligence",
    page_icon="🏀",
    layout="wide",
    initial_sidebar_state="collapsed",
    menu_items={'About': 'CLUTCH — Precision NBA predictions. Data-driven. Fully transparent.'}
)

# ══════════════════════════════════════════════════════════════
#  GLOBAL CSS
# ══════════════════════════════════════════════════════════════
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Inter:wght@300;400;600;700;900&family=JetBrains+Mono:wght@400;700&display=swap');

:root {
  --orange: #FF6B35;
  --gold: #FFB800;
  --green: #00E676;
  --red: #FF1744;
  --blue: #00B0FF;
  --purple: #B24BF3;
  --bg: #08080F;
  --card: #0F0F1A;
  --surface: #161622;
  --text: #F0F0F5;
  --muted: #7777AA;
  --border: rgba(255,107,53,0.12);
}

@keyframes gradientFlow {
  0%   { background-position: 0% 50%; }
  50%  { background-position: 100% 50%; }
  100% { background-position: 0% 50%; }
}
@keyframes slideUp {
  from { transform:translateY(20px); opacity:0; }
  to   { transform:translateY(0);    opacity:1; }
}
@keyframes slideLeft {
  from { transform:translateX(-20px); opacity:0; }
  to   { transform:translateX(0);     opacity:1; }
}
@keyframes glowGreen {
  0%,100% { box-shadow:0 0 6px var(--green); }
  50%      { box-shadow:0 0 20px var(--green),0 0 40px rgba(0,230,118,.25); }
}
@keyframes glowRed {
  0%,100% { box-shadow:0 0 6px var(--red); }
  50%      { box-shadow:0 0 20px var(--red),0 0 40px rgba(255,23,68,.25); }
}
@keyframes pulse {
  0%,100% { opacity:1; transform:scale(1); }
  50%      { opacity:.5; transform:scale(1.1); }
}
@keyframes shimmer {
  0%   { background-position:-200% center; }
  100% { background-position:200% center; }
}
@keyframes borderCycle {
  0%   { border-color:var(--orange); }
  33%  { border-color:var(--gold); }
  66%  { border-color:var(--blue); }
  100% { border-color:var(--orange); }
}
@keyframes fadeIn {
  from { opacity:0; }
  to   { opacity:1; }
}
@keyframes tickBounce {
  0%  { transform:scale(1); }
  8%  { transform:scale(1.06); }
  16% { transform:scale(1); }
}
@keyframes winPop {
  0%   { transform:scale(0.8); opacity:0; }
  60%  { transform:scale(1.08); }
  100% { transform:scale(1); opacity:1; }
}
@keyframes floatUp {
  0%   { transform:translateY(0); opacity:1; }
  100% { transform:translateY(-30px); opacity:0; }
}

/* ── Hero ────────────────────────────── */
.hero {
  background:linear-gradient(135deg,#08080F,#140800,#0a0a18,#08080F);
  background-size:400% 400%;
  animation:gradientFlow 10s ease infinite;
  border-radius:16px;
  padding:28px 36px 22px;
  margin-bottom:20px;
  border:1px solid var(--border);
  position:relative;
  overflow:hidden;
}
.hero::before {
  content:'';
  position:absolute;
  top:0;left:0;right:0;height:2px;
  background:linear-gradient(90deg,transparent,var(--orange),var(--gold),var(--purple),transparent);
  background-size:200% auto;
  animation:shimmer 3s linear infinite;
}
.hero::after {
  content:'';
  position:absolute;
  bottom:0;left:0;right:0;height:1px;
  background:linear-gradient(90deg,transparent,rgba(255,184,0,.2),transparent);
}
.brand {
  font-family:'Bebas Neue',sans-serif;
  font-size:4.5rem;
  letter-spacing:.14em;
  background:linear-gradient(135deg,#FF6B35,#FFB800,#FF6B35);
  background-size:200% auto;
  -webkit-background-clip:text;
  -webkit-text-fill-color:transparent;
  background-clip:text;
  animation:shimmer 4s linear infinite;
  line-height:1;
  margin:0;
}
.brand-sub {
  font-family:'JetBrains Mono',monospace;
  font-size:.72rem;
  color:var(--muted);
  letter-spacing:.22em;
  text-transform:uppercase;
  margin-top:4px;
}
.brand-tag {
  font-family:'Inter',sans-serif;
  font-weight:300;
  font-size:.88rem;
  color:#9999bb;
  margin-top:8px;
}

/* ── Cards ───────────────────────────── */
.pred-card {
  background:var(--card);
  border:1px solid var(--border);
  border-radius:14px;
  padding:18px 22px;
  margin-bottom:14px;
  animation:slideUp .35s ease both;
  transition:border-color .3s,transform .2s,box-shadow .3s;
}
.pred-card:hover {
  border-color:rgba(255,107,53,.4);
  transform:translateY(-2px);
  box-shadow:0 8px 32px rgba(255,107,53,.07);
}
.pred-card.elite {
  border-color:rgba(255,184,0,.35);
  background:linear-gradient(135deg,#0F0F1A,#160f00);
}
.pick-label {
  font-family:'Bebas Neue',sans-serif;
  font-size:2rem;
  letter-spacing:.05em;
  color:var(--orange);
  line-height:1;
}
.game-label {
  font-family:'JetBrains Mono',monospace;
  font-size:.72rem;
  color:var(--muted);
  text-transform:uppercase;
  letter-spacing:.1em;
  margin-bottom:3px;
}
.conf-num {
  font-family:'Bebas Neue',sans-serif;
  font-size:2.4rem;
  letter-spacing:.05em;
}
.tier-strong { color:var(--gold); }
.tier-solid  { color:var(--green); }
.tier-lean   { color:var(--blue); }

/* ── W/L badges ──────────────────────── */
.badge-won {
  display:inline-block;
  background:rgba(0,230,118,.1);
  color:var(--green);
  border:1px solid var(--green);
  border-radius:6px;
  padding:4px 14px;
  font-family:'Bebas Neue',sans-serif;
  font-size:1.1rem;
  letter-spacing:.12em;
  animation:glowGreen 2s ease-in-out infinite;
}
.badge-lost {
  display:inline-block;
  background:rgba(255,23,68,.08);
  color:var(--red);
  border:1px solid var(--red);
  border-radius:6px;
  padding:4px 14px;
  font-family:'Bebas Neue',sans-serif;
  font-size:1.1rem;
  letter-spacing:.12em;
  animation:glowRed 2s ease-in-out infinite;
}
.badge-pending {
  display:inline-block;
  background:rgba(0,176,255,.07);
  color:var(--blue);
  border:1px solid rgba(0,176,255,.25);
  border-radius:6px;
  padding:4px 14px;
  font-family:'Bebas Neue',sans-serif;
  font-size:1rem;
  letter-spacing:.12em;
}

/* ── Record display ──────────────────── */
.record-big {
  font-family:'Bebas Neue',sans-serif;
  font-size:4rem;
  letter-spacing:.08em;
  text-align:center;
  line-height:1;
  animation:fadeIn .5s ease;
}
.rec-w { color:var(--green); }
.rec-sep { color:#333; margin:0 10px; }
.rec-l { color:var(--red); }
.streak-pill {
  font-family:'JetBrains Mono',monospace;
  font-size:.82rem;
  font-weight:700;
  letter-spacing:.1em;
  text-transform:uppercase;
  padding:3px 12px;
  border-radius:4px;
  display:inline-block;
}
.streak-w { background:rgba(0,230,118,.12); color:var(--green); }
.streak-l { background:rgba(255,23,68,.09);  color:var(--red); }

/* ── Live dot ────────────────────────── */
.live-dot {
  display:inline-block;
  width:9px;height:9px;
  background:var(--red);
  border-radius:50%;
  animation:pulse 1.1s ease-in-out infinite;
  margin-right:6px;
  vertical-align:middle;
}
.live-text {
  font-family:'JetBrains Mono',monospace;
  font-size:.72rem;
  color:var(--red);
  letter-spacing:.14em;
  text-transform:uppercase;
  vertical-align:middle;
}

/* ── Countdown ───────────────────────── */
.cd-wrap {
  display:inline-flex;
  align-items:center;
  gap:10px;
  padding:10px 18px;
  background:rgba(255,107,53,.04);
  border:1px solid rgba(255,107,53,.18);
  border-radius:10px;
  margin:6px 0;
  animation:borderCycle 7s linear infinite;
}
.cd-label {
  font-family:'JetBrains Mono',monospace;
  font-size:.65rem;
  color:var(--muted);
  letter-spacing:.16em;
  text-transform:uppercase;
}

/* ── Slate card ──────────────────────── */
.slate-row {
  background:var(--surface);
  border-radius:10px;
  padding:12px 16px;
  margin:6px 0;
  border-left:3px solid var(--orange);
  animation:slideLeft .3s ease both;
  display:flex;
  justify-content:space-between;
  align-items:center;
}
.slate-teams {
  font-family:'Inter',sans-serif;
  font-size:.95rem;
  font-weight:600;
  color:var(--text);
}
.slate-time {
  font-family:'JetBrains Mono',monospace;
  font-size:.78rem;
  color:var(--orange);
}

/* ── Score card ──────────────────────── */
.score-card {
  background:var(--card);
  border:1px solid var(--border);
  border-radius:12px;
  padding:16px 22px;
  margin-bottom:10px;
  transition:border-color .3s;
}
.score-card:hover { border-color:rgba(255,107,53,.35); }
.score-big {
  font-family:'Bebas Neue',sans-serif;
  font-size:3rem;
  letter-spacing:.05em;
  line-height:1;
}
.score-team {
  font-family:'Inter',sans-serif;
  font-weight:600;
  font-size:.85rem;
  color:var(--muted);
  text-transform:uppercase;
  letter-spacing:.08em;
}

/* ── Section title ───────────────────── */
.section-title {
  font-family:'Bebas Neue',sans-serif;
  font-size:1.6rem;
  letter-spacing:.1em;
  color:var(--orange);
  border-bottom:1px solid var(--border);
  padding-bottom:8px;
  margin-bottom:16px;
}

/* ── Data pills ──────────────────────── */
.dpill {
  display:inline-block;
  background:rgba(0,176,255,.08);
  color:var(--blue);
  border:1px solid rgba(0,176,255,.2);
  border-radius:20px;
  padding:2px 10px;
  font-family:'JetBrains Mono',monospace;
  font-size:.62rem;
  letter-spacing:.1em;
  text-transform:uppercase;
  margin:2px;
  vertical-align:middle;
}

/* ── AI label ────────────────────────── */
.ai-tag {
  font-family:'JetBrains Mono',monospace;
  font-size:.68rem;
  color:var(--gold);
  letter-spacing:.14em;
  text-transform:uppercase;
  opacity:.8;
}

/* ── Injury badges ───────────────────── */
.inj-out      { color:#FF1744;font-weight:700; }
.inj-doubt    { color:#FF9100;font-weight:700; }
.inj-question { color:#FFD600;font-weight:600; }
.inj-probable { color:#00E676;font-weight:600; }

/* ── Win pop animation ───────────────── */
.win-pop { animation:winPop .4s ease both; }

/* ── Metrics ─────────────────────────── */
[data-testid="stMetric"] {
  background:var(--card);
  border:1px solid var(--border);
  border-radius:10px;
  padding:14px !important;
}
[data-testid="stMetricValue"] {
  font-family:'Bebas Neue',sans-serif !important;
  font-size:1.9rem !important;
  letter-spacing:.05em !important;
}

/* ── Tabs ────────────────────────────── */
[data-testid="stTabs"] button {
  font-family:'Inter',sans-serif !important;
  font-weight:600 !important;
  letter-spacing:.05em !important;
}
[data-testid="stTabs"] button[aria-selected="true"] {
  color:var(--orange) !important;
  border-bottom-color:var(--orange) !important;
}

/* ── Sidebar ─────────────────────────── */
[data-testid="stSidebar"] { background:var(--bg) !important; }

/* ── Particle canvas ─────────────────── */
#particles-bg {
  position:fixed;
  top:0;left:0;
  width:100%;height:100%;
  pointer-events:none;
  z-index:-1;
  opacity:.35;
}

/* ── Momentum bar ────────────────────── */
.mbar-outer {
  background:rgba(255,255,255,.05);
  border-radius:4px;
  height:6px;
  width:100%;
  margin:3px 0;
}
.mbar-inner {
  height:6px;
  border-radius:4px;
  background:linear-gradient(90deg,var(--orange),var(--gold));
  transition:width .6s ease;
}

/* ── Manual grade buttons ────────────── */
.grade-row {
  display:flex;
  gap:8px;
  margin-top:8px;
}

/* ── Win rate ring ───────────────────── */
.win-ring-wrap {
  display:flex;
  flex-direction:column;
  align-items:center;
  gap:4px;
}
</style>
""", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════
#  PARTICLE BACKGROUND (JS)
# ══════════════════════════════════════════════════════════════
components.html("""
<canvas id="pc" style="position:fixed;top:0;left:0;width:100vw;height:100vh;
  pointer-events:none;z-index:-1;opacity:.18;"></canvas>
<script>
(function(){
  var c=document.getElementById('pc'),ctx=c.getContext('2d');
  c.width=window.innerWidth;c.height=window.innerHeight;
  var pts=[];
  for(var i=0;i<55;i++) pts.push({
    x:Math.random()*c.width,y:Math.random()*c.height,
    vx:(Math.random()-.5)*.35,vy:(Math.random()-.5)*.35,
    r:Math.random()*1.5+.5
  });
  function draw(){
    ctx.clearRect(0,0,c.width,c.height);
    pts.forEach(function(p){
      p.x+=p.vx;p.y+=p.vy;
      if(p.x<0||p.x>c.width)p.vx*=-1;
      if(p.y<0||p.y>c.height)p.vy*=-1;
      ctx.beginPath();ctx.arc(p.x,p.y,p.r,0,Math.PI*2);
      ctx.fillStyle='rgba(255,107,53,0.7)';ctx.fill();
    });
    for(var i=0;i<pts.length;i++){
      for(var j=i+1;j<pts.length;j++){
        var dx=pts[i].x-pts[j].x,dy=pts[i].y-pts[j].y;
        var d=Math.sqrt(dx*dx+dy*dy);
        if(d<120){
          ctx.beginPath();ctx.moveTo(pts[i].x,pts[i].y);
          ctx.lineTo(pts[j].x,pts[j].y);
          ctx.strokeStyle='rgba(255,107,53,'+(1-d/120)*.15+')';
          ctx.stroke();
        }
      }
    }
    requestAnimationFrame(draw);
  }
  draw();
  window.addEventListener('resize',function(){
    c.width=window.innerWidth;c.height=window.innerHeight;
  });
})();
</script>
""", height=0)


# ══════════════════════════════════════════════════════════════
#  CONSTANTS
# ══════════════════════════════════════════════════════════════
ESPN_BASE  = "https://site.api.espn.com/apis/site/v2/sports/basketball/nba"
ESPN_CORE  = "https://sports.core.api.espn.com/v2/sports/basketball/leagues/nba"
NBA_STATS  = "https://stats.nba.com/stats"
BDL_BASE   = "https://www.balldontlie.io/api/v1"
ODDS_API   = "https://api.the-odds-api.com/v4"

SEASON       = "2024-25"
SEASON_BDL   = "2024"
CAT_OFFSET   = timedelta(hours=2)

CONFIDENCE_THRESHOLD = 52.0
DEFAULT_TOTAL    = 228.5
DEFAULT_Q1_TOTAL = 57.0
DEFAULT_H1_TOTAL = 119.0

HEADERS_ESPN = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
    'Accept': 'application/json',
}
HEADERS_NBA = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
    'Accept': 'application/json',
    'Referer': 'https://www.nba.com/',
    'Origin': 'https://www.nba.com',
    'x-nba-stats-origin': 'stats',
    'x-nba-stats-token': 'true',
}

STAR_IMPACT   = {'OUT': 22, 'DOUBTFUL': 16, 'QUESTIONABLE': 9, 'PROBABLE': 3}
STATUS_FINAL  = ('STATUS_FINAL', 'Final', 'final', 'Completed', 'STATUS_COMPLETE')

BET_ICONS = {
    "Q1 Spread":      "⚡",
    "Q1 Total OVER":  "📈",
    "Moneyline":      "🎯",
    "Point Spread":   "📐",
    "Total — OVER":   "🔼",
    "Total — UNDER":  "🔽",
    "1st Half Total": "⏱️",
}


# ══════════════════════════════════════════════════════════════
#  TIME HELPERS
# ══════════════════════════════════════════════════════════════
def to_cat(utc_str: str) -> str:
    try:
        dt = datetime.fromisoformat(utc_str.replace('Z', '+00:00'))
        return (dt + CAT_OFFSET).strftime('%d %b %Y · %H:%M CAT')
    except Exception:
        return utc_str or '—'

def to_cat_short(utc_str: str) -> str:
    try:
        dt = datetime.fromisoformat(utc_str.replace('Z', '+00:00'))
        return (dt + CAT_OFFSET).strftime('%d %b · %H:%M CAT')
    except Exception:
        return '—'

def utc_epoch_ms(utc_str: str) -> Optional[int]:
    try:
        dt = datetime.fromisoformat(utc_str.replace('Z', '+00:00'))
        return int(dt.timestamp() * 1000)
    except Exception:
        return None


# ══════════════════════════════════════════════════════════════
#  DATABASE
# ══════════════════════════════════════════════════════════════
@st.cache_resource
def get_db():
    conn = sqlite3.connect('clutch_nba.db', check_same_thread=False)
    conn.execute('''CREATE TABLE IF NOT EXISTS api_cache (
        cache_key TEXT PRIMARY KEY,
        data      TEXT,
        ts        REAL
    )''')
    conn.execute('''CREATE TABLE IF NOT EXISTS predictions_log (
        id          TEXT PRIMARY KEY,
        game_id     TEXT,
        game_label  TEXT,
        bet_type    TEXT,
        pick        TEXT,
        line        REAL,
        confidence  REAL,
        factors     TEXT,
        rationale   TEXT,
        created_at  TEXT,
        result      TEXT DEFAULT 'pending',
        final_score TEXT DEFAULT ''
    )''')
    conn.commit()
    return conn

def db_get(key: str, ttl: int = 300) -> Optional[Any]:
    try:
        row = get_db().execute('SELECT data, ts FROM api_cache WHERE cache_key=?', (key,)).fetchone()
        if row and (time.time() - row[1]) < ttl:
            return json.loads(row[0])
    except Exception:
        pass
    return None

def db_set(key: str, data: Any):
    try:
        conn = get_db()
        conn.execute('INSERT OR REPLACE INTO api_cache VALUES (?,?,?)',
                     (key, json.dumps(data, default=str), time.time()))
        conn.commit()
    except Exception:
        pass

def save_prediction(pred_dict: Dict, game_label: str):
    try:
        pid = hashlib.md5(
            f"{pred_dict['game_id']}{pred_dict['bet_type']}{pred_dict['pick']}".encode()
        ).hexdigest()[:12]
        conn = get_db()
        conn.execute('''INSERT OR IGNORE INTO predictions_log
            (id, game_id, game_label, bet_type, pick, line, confidence, factors, rationale, created_at)
            VALUES (?,?,?,?,?,?,?,?,?,?)''', (
            pid, pred_dict['game_id'], game_label,
            pred_dict['bet_type'], pred_dict['pick'], pred_dict.get('line'),
            pred_dict['confidence'],
            json.dumps(pred_dict.get('factors', []), default=str),
            pred_dict.get('rationale', ''),
            datetime.now().isoformat()
        ))
        conn.commit()
    except Exception:
        pass

def manual_grade(pred_id: str, result: str):
    """Manually set W/L for a prediction."""
    try:
        conn = get_db()
        conn.execute("UPDATE predictions_log SET result=? WHERE id=?", (result, pred_id))
        conn.commit()
    except Exception:
        pass

def get_record_stats() -> Dict:
    try:
        conn = sqlite3.connect('clutch_nba.db', check_same_thread=False)
        rows = conn.execute(
            "SELECT result, created_at FROM predictions_log ORDER BY created_at DESC"
        ).fetchall()
        conn.close()
        won     = sum(1 for r in rows if r[0] == 'WON')
        lost    = sum(1 for r in rows if r[0] == 'LOST')
        pending = sum(1 for r in rows if r[0] == 'pending')
        graded  = [r[0] for r in rows if r[0] in ('WON', 'LOST')]
        streak_char, streak_count = '', 0
        for g in graded:
            if not streak_char:
                streak_char, streak_count = g, 1
            elif g == streak_char:
                streak_count += 1
            else:
                break
        win_rate = (won / (won + lost) * 100) if (won + lost) > 0 else 0.0
        streak_label = f"{streak_char[0]}{streak_count}" if streak_count else '—'
        return {
            'won': won, 'lost': lost, 'pending': pending,
            'total_graded': won + lost,
            'win_rate': win_rate,
            'streak': streak_label,
            'streak_type': streak_char,
        }
    except Exception:
        return {'won': 0, 'lost': 0, 'pending': 0, 'total_graded': 0,
                'win_rate': 0.0, 'streak': '—', 'streak_type': ''}


# ══════════════════════════════════════════════════════════════
#  GRADING ENGINE — Fixed & Enhanced
# ══════════════════════════════════════════════════════════════
def grade_pick(bet_type: str, pick: str, line,
               home_name: str, away_name: str, game: Dict) -> Optional[str]:
    hs    = int(game.get('home_score', 0) or 0)
    as_   = int(game.get('away_score', 0) or 0)
    total = hs + as_
    q1_h  = float(game.get('q1_home', 0) or 0)
    q1_a  = float(game.get('q1_away', 0) or 0)
    q2_h  = float(game.get('q2_home', 0) or 0)
    q2_a  = float(game.get('q2_away', 0) or 0)

    if total < 40 and (q1_h + q1_a) < 10:
        return None  # game not fully recorded yet

    try:
        pick_up = pick.upper()

        if 'WIN Q1' in pick_up or 'Q1 SPREAD' in bet_type:
            if (q1_h + q1_a) < 5:
                return None
            home_names_in_pick = home_name.split()[-1].lower() in pick.lower()
            away_names_in_pick = away_name.split()[-1].lower() in pick.lower()
            if not home_names_in_pick and not away_names_in_pick:
                # generic "to win Q1" — check if pick team matches
                for word in pick.split():
                    if len(word) > 3:
                        if word.lower() in home_name.lower():
                            home_names_in_pick = True
                        elif word.lower() in away_name.lower():
                            away_names_in_pick = True
            if home_names_in_pick:
                correct = q1_h > q1_a
            elif away_names_in_pick:
                correct = q1_a > q1_h
            else:
                return None
            return 'WON' if correct else 'LOST'

        elif 'Q1 TOTAL' in bet_type.upper() or ('Q1' in pick_up and ('OVER' in pick_up or 'UNDER' in pick_up)):
            qt = q1_h + q1_a
            if qt < 5:
                return None
            actual_line = line if line else DEFAULT_Q1_TOTAL
            correct = (qt > actual_line) if 'OVER' in pick_up else (qt < actual_line)
            return 'WON' if correct else 'LOST'

        elif '1ST HALF' in bet_type.upper() or '1H' in pick_up:
            actual = q1_h + q2_h + q1_a + q2_a
            if actual < 30 or line is None:
                return None
            correct = (actual > line) if 'OVER' in pick_up else (actual < line)
            return 'WON' if correct else 'LOST'

        elif 'TOTAL' in bet_type.upper():
            if total < 80 or line is None:
                return None
            correct = (total > line) if 'OVER' in pick_up else (total < line)
            return 'WON' if correct else 'LOST'

        elif 'MONEYLINE' in bet_type.upper():
            if total < 80:
                return None
            picked_home = home_name.split()[-1].lower() in pick.lower()
            correct = (hs > as_) if picked_home else (as_ > hs)
            return 'WON' if correct else 'LOST'

        elif 'SPREAD' in bet_type.upper():
            if total < 80 or line is None:
                return None
            picked_home = home_name.split()[-1].lower() in pick.lower()
            margin = (hs - as_) if picked_home else (as_ - hs)
            correct = margin > abs(line)
            return 'WON' if correct else 'LOST'

    except Exception:
        pass
    return None


def grade_predictions() -> int:
    """Auto-grade pending picks by fetching ESPN game summary directly."""
    conn = get_db()
    pending = conn.execute(
        "SELECT id, game_id, game_label, bet_type, pick, line FROM predictions_log WHERE result='pending'"
    ).fetchall()
    if not pending:
        return 0

    updated = 0
    for pred_id, game_id, game_label, bet_type, pick, line in pending:
        # Parse team names
        parts = re.split(r'\s+@\s+|\s+vs\.?\s+', game_label)
        if len(parts) != 2:
            continue
        away_name = parts[0].strip()
        home_name = parts[1].strip()

        # Strategy 1: Use ESPN event ID directly
        game_data = None
        if game_id and game_id.isdigit():
            summary = safe_get(f"{ESPN_BASE}/summary", HEADERS_ESPN,
                               params={'event': game_id}, timeout=10)
            if summary:
                box = summary.get('boxscore', {})
                competitors = box.get('teams', [])
                if len(competitors) >= 2:
                    # Build a game dict from summary
                    home_box = next((t for t in competitors if t.get('homeAway') == 'home'), None)
                    away_box = next((t for t in competitors if t.get('homeAway') == 'away'), None)
                    if home_box and away_box:
                        def _total(team_obj):
                            try:
                                return int(team_obj.get('score', 0) or 0)
                            except Exception:
                                return 0
                        hs = _total(home_box)
                        as_ = _total(away_box)
                        if hs + as_ > 100:
                            # Extract quarter scores from linescore
                            q1h = q1a = q2h = q2a = 0.0
                            game_status = summary.get('header', {}).get('competitions', [{}])[0]
                            for c in game_status.get('competitors', []):
                                is_home = c.get('homeAway') == 'home'
                                for ls in c.get('linescores', []):
                                    p = str(ls.get('displayValue', ''))
                                    period = ls.get('period', 0)
                                    try:
                                        val = float(ls.get('value', 0) or 0)
                                    except Exception:
                                        val = 0.0
                                    if period == 1:
                                        if is_home: q1h = val
                                        else:       q1a = val
                                    elif period == 2:
                                        if is_home: q2h = val
                                        else:       q2a = val
                            game_data = {
                                'home_score': hs, 'away_score': as_,
                                'q1_home': q1h, 'q1_away': q1a,
                                'q2_home': q2h, 'q2_away': q2a,
                            }

        # Strategy 2: Search team schedule
        if not game_data:
            sched = fetch_team_schedule_by_name(home_name)
            game_data = next(
                (g for g in sched
                 if g.get('status') in STATUS_FINAL
                 and home_name.split()[-1].lower() in g.get('home_team', '').lower()
                 and away_name.split()[-1].lower() in g.get('away_team', '').lower()),
                None
            )

        if not game_data:
            continue

        result = grade_pick(bet_type, pick, line, home_name, away_name, game_data)
        if result:
            hs = game_data.get('home_score', 0)
            as_ = game_data.get('away_score', 0)
            q1h = int(game_data.get('q1_home', 0) or 0)
            q1a = int(game_data.get('q1_away', 0) or 0)
            final_score = f"{as_}–{hs} | Q1: {q1a}–{q1h}"
            conn.execute(
                "UPDATE predictions_log SET result=?, final_score=? WHERE id=?",
                (result, final_score, pred_id)
            )
            updated += 1

    if updated:
        conn.commit()
    return updated


# ══════════════════════════════════════════════════════════════
#  API HELPERS
# ══════════════════════════════════════════════════════════════
def safe_get(url: str, headers: Dict, params: Dict = None, timeout: int = 12) -> Optional[Dict]:
    try:
        r = requests.get(url, headers=headers, params=params, timeout=timeout)
        r.raise_for_status()
        return r.json()
    except Exception:
        return None


@st.cache_data(ttl=120, show_spinner=False)
def fetch_upcoming_events() -> List[Dict]:
    found = []
    for delta in [0, 1, 2]:
        date_str = (datetime.utcnow() + timedelta(days=delta)).strftime('%Y%m%d')
        data = safe_get(f"{ESPN_BASE}/scoreboard", HEADERS_ESPN, params={'dates': date_str})
        if not data:
            continue
        for ev in data.get('events', []):
            comps = ev.get('competitions', [])
            if not comps:
                continue
            st_type = comps[0].get('status', {}).get('type', {})
            if st_type.get('completed') or st_type.get('name', '') in STATUS_FINAL:
                continue
            state = st_type.get('state', '')
            if state == 'in':
                continue
            found.append(ev)
        if found:
            break
    found.sort(key=lambda e: e.get('date', ''))
    return found


@st.cache_data(ttl=60, show_spinner=False)
def fetch_scoreboard() -> Dict:
    return safe_get(f"{ESPN_BASE}/scoreboard", HEADERS_ESPN) or {}


@st.cache_data(ttl=1800, show_spinner=False)
def fetch_injuries() -> List[Dict]:
    key = f"injuries_{datetime.now().strftime('%Y%m%d%H')}"
    cached = db_get(key, ttl=1800)
    if cached:
        return cached
    injuries = []
    data = safe_get(f"{ESPN_BASE}/injuries", HEADERS_ESPN)
    if data:
        for team_entry in data.get('injuries', []):
            team_info = team_entry.get('team', {})
            for inj in team_entry.get('injuries', []):
                athlete = inj.get('athlete', {})
                injuries.append({
                    'team':      team_info.get('displayName', ''),
                    'team_abbr': team_info.get('abbreviation', ''),
                    'team_id':   str(team_info.get('id', '')),
                    'player':    athlete.get('displayName', ''),
                    'player_id': str(athlete.get('id', '')),
                    'position':  athlete.get('position', {}).get('abbreviation', ''),
                    'status':    inj.get('status', ''),
                    'description': inj.get('shortComment', '') or inj.get('longComment', ''),
                    'return_date': inj.get('returnDate', ''),
                })
    if injuries:
        db_set(key, injuries)
    return injuries


@st.cache_data(ttl=3600, show_spinner=False)
def fetch_team_stats(team_id: str) -> Dict:
    if not team_id:
        return {}
    key = f"tstats_{team_id}_{datetime.now().strftime('%Y%m%d')}"
    cached = db_get(key, ttl=3600)
    if cached:
        return cached
    data = safe_get(f"{ESPN_BASE}/teams/{team_id}/statistics", HEADERS_ESPN) or {}
    if data:
        db_set(key, data)
    return data


@st.cache_data(ttl=3600, show_spinner=False)
def fetch_team_schedule(team_id: str) -> List[Dict]:
    if not team_id:
        return []
    key = f"sched_{team_id}_{datetime.now().strftime('%Y%m%d')}"
    cached = db_get(key, ttl=3600)
    if cached:
        return cached
    data = safe_get(f"{ESPN_BASE}/teams/{team_id}/schedule", HEADERS_ESPN)
    if not data:
        return []
    games = _parse_schedule(data)
    db_set(key, games)
    return games


def fetch_team_schedule_by_name(team_name: str) -> List[Dict]:
    """Fetch schedule by team name via all-teams lookup."""
    all_teams = fetch_all_teams()
    for t in all_teams:
        if team_name.split()[-1].lower() in t['name'].lower():
            return fetch_team_schedule(t['id'])
    return []


def _parse_schedule(data: Dict) -> List[Dict]:
    games = []
    for ev in data.get('events', []):
        comps = ev.get('competitions', [])
        if not comps:
            continue
        comp = comps[0]
        competitors = comp.get('competitors', [])
        if len(competitors) < 2:
            continue
        home = next((c for c in competitors if c.get('homeAway') == 'home'), competitors[0])
        away = next((c for c in competitors if c.get('homeAway') == 'away'), competitors[1])

        def _score(c):
            s = c.get('score')
            if isinstance(s, dict): return int(s.get('value', 0) or 0)
            try: return int(s or 0)
            except: return 0

        def _q(comp_obj, period):
            for ls in comp_obj.get('linescores', []):
                p = ls.get('period', ls.get('sequence'))
                if str(p) == str(period):
                    try: return float(ls.get('value', 0) or 0)
                    except: return 0.0
            return 0.0

        games.append({
            'game_id':    ev.get('id', ''),
            'date':       ev.get('date', ''),
            'home_team':  home.get('team', {}).get('displayName', ''),
            'away_team':  away.get('team', {}).get('displayName', ''),
            'home_score': _score(home),
            'away_score': _score(away),
            'home_winner': home.get('winner', False),
            'q1_home':    _q(home, 1),
            'q1_away':    _q(away, 1),
            'q2_home':    _q(home, 2),
            'q2_away':    _q(away, 2),
            'q3_home':    _q(home, 3),
            'q3_away':    _q(away, 3),
            'status':     comp.get('status', {}).get('type', {}).get('name', ''),
        })
    return games


@st.cache_data(ttl=86400, show_spinner=False)
def fetch_nba_advanced_stats() -> Dict[str, Dict]:
    key = f"adv_{datetime.now().strftime('%Y%m%d')}"
    cached = db_get(key, ttl=86400)
    if cached:
        return cached
    data = safe_get(f"{NBA_STATS}/leaguedashteamstats", HEADERS_NBA, params={
        'Season': SEASON, 'SeasonType': 'Regular Season',
        'PerMode': 'PerGame', 'MeasureType': 'Advanced',
        'PaceAdjust': 'N', 'LeagueID': '00',
    }, timeout=20)
    result = {}
    if data:
        try:
            hdrs = data['resultSets'][0]['headers']
            rows = data['resultSets'][0]['rowSet']
            for row in rows:
                d = dict(zip(hdrs, row))
                abbr = d.get('TEAM_ABBREVIATION', '')
                if abbr:
                    result[abbr] = {
                        'team_name': d.get('TEAM_NAME', ''),
                        'ortg': float(d.get('OFF_RATING', 113) or 113),
                        'drtg': float(d.get('DEF_RATING', 113) or 113),
                        'net':  float(d.get('NET_RATING', 0) or 0),
                        'pace': float(d.get('PACE', 99) or 99),
                        'efg':  float(d.get('EFG_PCT', .5) or .5),
                        'ts':   float(d.get('TS_PCT', .55) or .55),
                        'oreb': float(d.get('OREB_PCT', .25) or .25),
                        'ast':  float(d.get('AST_PCT', .6) or .6),
                        'tov':  float(d.get('TM_TOV_PCT', .13) or .13),
                    }
        except Exception:
            pass
    if result:
        db_set(key, result)
    return result


@st.cache_data(ttl=86400, show_spinner=False)
def fetch_nba_base_stats() -> Dict[str, Dict]:
    key = f"base_{datetime.now().strftime('%Y%m%d')}"
    cached = db_get(key, ttl=86400)
    if cached:
        return cached
    data = safe_get(f"{NBA_STATS}/leaguedashteamstats", HEADERS_NBA, params={
        'Season': SEASON, 'SeasonType': 'Regular Season',
        'PerMode': 'PerGame', 'MeasureType': 'Base', 'LeagueID': '00',
    }, timeout=20)
    result = {}
    if data:
        try:
            hdrs = data['resultSets'][0]['headers']
            rows = data['resultSets'][0]['rowSet']
            for row in rows:
                d = dict(zip(hdrs, row))
                abbr = d.get('TEAM_ABBREVIATION', '')
                if abbr:
                    result[abbr] = {
                        'pts':    float(d.get('PTS', 110) or 110),
                        'reb':    float(d.get('REB', 43) or 43),
                        'ast':    float(d.get('AST', 24) or 24),
                        'fgpct':  float(d.get('FG_PCT', .46) or .46),
                        'fg3pct': float(d.get('FG3_PCT', .35) or .35),
                        'blk':    float(d.get('BLK', 4.5) or 4.5),
                        'stl':    float(d.get('STL', 7) or 7),
                        'tov':    float(d.get('TOV', 13) or 13),
                        'w_pct':  float(d.get('W_PCT', .5) or .5),
                        'gp':     int(d.get('GP', 1) or 1),
                    }
        except Exception:
            pass
    if result:
        db_set(key, result)
    return result


@st.cache_data(ttl=3600, show_spinner=False)
def fetch_nba_hustle_stats() -> Dict[str, Dict]:
    """Hustle stats: contested shots, charges, box-outs."""
    key = f"hustle_{datetime.now().strftime('%Y%m%d')}"
    cached = db_get(key, ttl=3600)
    if cached:
        return cached
    data = safe_get(f"{NBA_STATS}/leaguehustlestatsplayer", HEADERS_NBA, params={
        'Season': SEASON, 'SeasonType': 'Regular Season', 'PerMode': 'PerGame', 'LeagueID': '00',
    }, timeout=20)
    result = {}
    if data:
        try:
            hdrs = data['resultSets'][0]['headers']
            rows = data['resultSets'][0]['rowSet']
            for row in rows:
                d = dict(zip(hdrs, row))
                team = d.get('TEAM_ABBREVIATION', '')
                if team:
                    result.setdefault(team, {
                        'cont_shots': 0.0, 'charges': 0.0, 'box_outs': 0.0, 'cnt': 0
                    })
                    result[team]['cont_shots'] += float(d.get('CONTESTED_SHOTS', 0) or 0)
                    result[team]['charges']    += float(d.get('CHARGES_DRAWN', 0) or 0)
                    result[team]['box_outs']   += float(d.get('BOX_OUTS', 0) or 0)
                    result[team]['cnt']        += 1
        except Exception:
            pass
    if result:
        db_set(key, result)
    return result


@st.cache_data(ttl=86400, show_spinner=False)
def fetch_all_teams() -> List[Dict]:
    data = safe_get(f"{ESPN_BASE}/teams", HEADERS_ESPN)
    if not data:
        return []
    teams = []
    for sport in data.get('sports', []):
        for league in sport.get('leagues', []):
            for t_wrap in league.get('teams', []):
                t = t_wrap.get('team', {})
                teams.append({
                    'id':   str(t.get('id', '')),
                    'name': t.get('displayName', ''),
                    'abbr': t.get('abbreviation', ''),
                    'logo': t.get('logos', [{}])[0].get('href', '') if t.get('logos') else '',
                })
    return teams


@st.cache_data(ttl=600, show_spinner=False)
def fetch_game_summary(event_id: str) -> Dict:
    return safe_get(f"{ESPN_BASE}/summary", HEADERS_ESPN, params={'event': event_id}) or {}


@st.cache_data(ttl=3600, show_spinner=False)
def fetch_odds(api_key: str) -> List[Dict]:
    if not api_key:
        return []
    data = safe_get(f"{ODDS_API}/sports/basketball_nba/odds", {}, params={
        'apiKey': api_key, 'regions': 'us,eu',
        'markets': 'spreads,totals', 'oddsFormat': 'decimal'
    })
    return data or []


def extract_espn_odds(comp: Dict) -> Dict:
    result = {}
    odds_list = comp.get('odds', [])
    if not odds_list:
        return result
    od = odds_list[0]
    try:
        ou = float(od.get('overUnder') or 0)
        if ou > 150:
            result['total'] = ou
    except Exception:
        pass
    try:
        sp = abs(float(od.get('spread') or 0))
        if sp > 0:
            result['spread'] = sp
    except Exception:
        pass
    if 'spread' not in result:
        details = od.get('details', '')
        if isinstance(details, str):
            m = re.search(r'[-+]?\d+\.?\d*$', details.strip())
            if m:
                try:
                    result['spread'] = abs(float(m.group()))
                except ValueError:
                    pass
    return result


# ══════════════════════════════════════════════════════════════
#  FACTOR ENGINE
# ══════════════════════════════════════════════════════════════
@dataclass
class Factor:
    name:        str
    weight:      float
    score:       float
    description: str

    @property
    def weighted_score(self) -> float:
        return self.weight * self.score


@dataclass
class Prediction:
    game_id:     str
    game_label:  str
    bet_type:    str
    pick:        str
    line:        Optional[float]
    confidence:  float
    factors:     List[Factor]
    rationale:   str
    value_edge:  float
    tip_off:     str = ""
    tip_off_utc: str = ""
    monte_carlo: float = 0.0   # Monte Carlo win probability %

    def to_dict(self) -> Dict:
        return {
            'game_id':    self.game_id,
            'game_label': self.game_label,
            'bet_type':   self.bet_type,
            'pick':       self.pick,
            'line':       self.line,
            'confidence': round(self.confidence, 2),
            'factors':    [{'name': f.name, 'score': round(f.score, 1),
                            'weight': f.weight, 'description': f.description}
                           for f in self.factors],
            'rationale':  self.rationale,
            'value_edge': round(self.value_edge, 2),
        }


class Factors:

    @staticmethod
    def health(team_id: str, injury_map: Dict) -> Tuple[float, str]:
        inj = injury_map.get(str(team_id), [])
        if not inj:
            return 100.0, "Full strength"
        penalty, flagged = 0.0, []
        for i in inj:
            s = i.get('status', '').upper()
            for kw, p in STAR_IMPACT.items():
                if kw in s:
                    penalty += p
                    flagged.append(f"{i.get('player','?')} {s}")
                    break
        return max(0.0, 100.0 - penalty), ' | '.join(flagged) if flagged else "Full strength"

    @staticmethod
    def form(games: List[Dict], team_name: str, n: int = 10) -> Tuple[float, str]:
        completed = [g for g in games if g.get('status') in STATUS_FINAL]
        last = completed[-n:]
        if not last:
            return 50.0, "No game data"
        weighted_wins, total_wt, margins, wins = 0.0, 0.0, [], 0
        for i, g in enumerate(last):
            wt = 1.0 + (i / max(len(last), 1)) * 1.5
            is_home = g.get('home_team', '') == team_name
            hs, as_ = g.get('home_score', 0), g.get('away_score', 0)
            won = (is_home and hs > as_) or (not is_home and as_ > hs)
            margin = (hs - as_) if is_home else (as_ - hs)
            if won:
                weighted_wins += wt
                wins += 1
            total_wt += wt
            margins.append(margin)
        pct = (weighted_wins / total_wt) * 100 if total_wt else 50
        avg_m = np.mean(margins) if margins else 0
        return pct, f"Last {len(last)}: {wins}W–{len(last)-wins}L | avg margin {avg_m:+.1f}"

    @staticmethod
    def home_court(is_home: bool) -> Tuple[float, str]:
        return (67.0, "Home court advantage (+3.5 pts avg)") if is_home else (36.0, "Road disadvantage")

    @staticmethod
    def offense_from_log(games: List[Dict], team_name: str) -> Tuple[float, str]:
        scores = [float(g.get('home_score' if g.get('home_team','') == team_name else 'away_score', 0))
                  for g in games if g.get('status') in STATUS_FINAL
                  and (g.get('home_score') or g.get('away_score', 0)) > 60]
        if len(scores) < 5:
            return 50.0, "Insufficient data"
        avg = np.mean(scores[-20:])
        return min(100, max(0, (avg - 100) / 30 * 100)), f"Avg {avg:.1f} pts/g (n={min(20,len(scores))})"

    @staticmethod
    def defense_from_log(games: List[Dict], team_name: str) -> Tuple[float, str]:
        allowed = [float(g.get('away_score' if g.get('home_team','') == team_name else 'home_score', 0))
                   for g in games if g.get('status') in STATUS_FINAL
                   and (g.get('away_score') or g.get('home_score', 0)) > 60]
        if len(allowed) < 5:
            return 50.0, "Insufficient data"
        avg = np.mean(allowed[-20:])
        return min(100, max(0, (130 - avg) / 30 * 100)), f"Allows {avg:.1f} pts/g"

    @staticmethod
    def advanced_ortg(adv: Dict, abbr: str) -> Tuple[float, str]:
        d = adv.get(abbr, {})
        ortg = d.get('ortg', 113.0)
        return min(100, max(0, (ortg - 100) / 20 * 100)), f"ORTG: {ortg:.1f}"

    @staticmethod
    def advanced_drtg(adv: Dict, abbr: str) -> Tuple[float, str]:
        d = adv.get(abbr, {})
        drtg = d.get('drtg', 113.0)
        return min(100, max(0, (125 - drtg) / 25 * 100)), f"DRTG: {drtg:.1f}"

    @staticmethod
    def advanced_net(adv: Dict, abbr: str) -> Tuple[float, str]:
        d = adv.get(abbr, {})
        net = d.get('net', 0.0)
        return min(100, max(0, 50 + net * 4)), f"Net: {net:+.1f}"

    @staticmethod
    def advanced_pace(adv: Dict, abbr: str) -> Tuple[float, str]:
        d = adv.get(abbr, {})
        pace = d.get('pace', 99.0)
        return min(100, max(0, (pace - 90) / 20 * 100)), f"Pace: {pace:.1f}"

    @staticmethod
    def efg(adv: Dict, abbr: str) -> Tuple[float, str]:
        d = adv.get(abbr, {})
        efg = d.get('efg', .5)
        return min(100, max(0, (efg - .40) / .20 * 100)), f"eFG%: {efg:.1%}"

    @staticmethod
    def win_pct(base: Dict, abbr: str) -> Tuple[float, str]:
        d = base.get(abbr, {})
        wpct = d.get('w_pct', .5)
        gp = d.get('gp', 1)
        return wpct * 100, f"Win%: {wpct:.1%} ({gp}g)"

    @staticmethod
    def rest(team_games: List[Dict]) -> Tuple[float, str]:
        completed = [g for g in team_games
                     if g.get('date') and g.get('status') in STATUS_FINAL]
        if not completed:
            return 50.0, "Rest unknown"
        try:
            last_dt = datetime.fromisoformat(completed[-1]['date'].replace('Z', '+00:00'))
            days = (datetime.now().astimezone() - last_dt).days
            if days == 0:   return 22.0, "Back-to-back — fatigue risk"
            if days == 1:   return 55.0, "1 day rest"
            if days >= 3:   return 82.0, f"{days}d rest — fresh legs"
            return 65.0, f"{days}d rest"
        except Exception:
            return 50.0, "Rest unavailable"

    @staticmethod
    def q1_avg(games: List[Dict], team_name: str) -> Tuple[float, str]:
        q1s = [float(g.get('q1_home' if g.get('home_team','') == team_name else 'q1_away', 0))
               for g in games if g.get('status') in STATUS_FINAL
               and (g.get('q1_home') or g.get('q1_away', 0)) > 0]
        if len(q1s) < 5:
            return 50.0, "Insufficient Q1 data"
        avg, std = np.mean(q1s), np.std(q1s)
        score = min(100, max(0, (avg - 22) / 14 * 100))
        return score, f"Q1 avg: {avg:.1f} (σ={std:.1f}, n={len(q1s)})"

    @staticmethod
    def h2h(home_games: List, away_games: List,
            home_name: str, away_name: str) -> Tuple[float, str]:
        h2h_games = [g for g in home_games + away_games
                     if g.get('home_team', '') in (home_name, away_name)
                     and g.get('away_team', '') in (home_name, away_name)
                     and g.get('status') in STATUS_FINAL]
        if not h2h_games:
            return 50.0, "No H2H data this season"
        hw = sum(1 for g in h2h_games
                 if g.get('home_team') == home_name and g.get('home_winner'))
        return hw / len(h2h_games) * 100, f"H2H: {home_name} {hw}/{len(h2h_games)} home"

    @staticmethod
    def b2b_check(games: List) -> Tuple[bool, str]:
        completed = sorted([g for g in games if g.get('date')], key=lambda x: x.get('date', ''))
        if not completed:
            return False, "Not on B2B"
        try:
            last_dt = datetime.fromisoformat(completed[-1]['date'].replace('Z', '+00:00'))
            days = (datetime.now().astimezone() - last_dt).days
            return days == 0, f"{'ON' if days == 0 else 'NOT ON'} B2B"
        except Exception:
            return False, "B2B unknown"

    @staticmethod
    def ats_coverage(games: List, team_name: str, spread: Optional[float]) -> Tuple[float, str]:
        if spread is None:
            return 50.0, "No spread data"
        margins = []
        for g in games:
            if g.get('status') not in STATUS_FINAL:
                continue
            is_home = g.get('home_team', '') == team_name
            hs, as_ = g.get('home_score', 0), g.get('away_score', 0)
            margins.append((hs - as_) if is_home else (as_ - hs))
        if not margins:
            return 50.0, "No margin data"
        covers = sum(1 for m in margins if m > spread)
        return covers / len(margins) * 100, f"Covers {spread:+.1f} in {covers}/{len(margins)}g"

    @staticmethod
    def shooting_efficiency(base: Dict, abbr: str) -> Tuple[float, str]:
        d = base.get(abbr, {})
        fgpct  = d.get('fgpct', .46)
        fg3pct = d.get('fg3pct', .35)
        score  = (fgpct * 60 + fg3pct * 40)
        return min(100, score), f"FG%: {fgpct:.1%} | 3P%: {fg3pct:.1%}"

    @staticmethod
    def turnover_risk(base: Dict, abbr: str) -> Tuple[float, str]:
        """Lower TOV = better. League avg ~14."""
        d = base.get(abbr, {})
        tov = d.get('tov', 14)
        score = min(100, max(0, (20 - tov) / 10 * 100))
        return score, f"TOV/g: {tov:.1f}"


# ══════════════════════════════════════════════════════════════
#  MONTE CARLO ENGINE
# ══════════════════════════════════════════════════════════════
def monte_carlo_q1(home_q1_avg: float, home_q1_std: float,
                   away_q1_avg: float, away_q1_std: float,
                   simulations: int = 10000) -> Tuple[float, float]:
    """Return (home_win_pct, total_over_pct) from Monte Carlo sim."""
    np.random.seed(42)
    home_q1 = np.random.normal(home_q1_avg, max(home_q1_std, 2), simulations)
    away_q1 = np.random.normal(away_q1_avg, max(away_q1_std, 2), simulations)
    home_q1 = np.clip(home_q1, 15, 50)
    away_q1 = np.clip(away_q1, 15, 50)
    home_wins = np.mean(home_q1 > away_q1) * 100
    total_avg = (home_q1_avg + away_q1_avg)
    return home_wins, total_avg


def get_q1_stats(games: List[Dict], team_name: str) -> Tuple[float, float]:
    """Return (mean, std) for Q1 scores."""
    q1s = [float(g.get('q1_home' if g.get('home_team','') == team_name else 'q1_away', 0))
           for g in games if g.get('status') in STATUS_FINAL
           and (g.get('q1_home') or g.get('q1_away', 0)) > 5]
    if len(q1s) < 3:
        return 28.5, 4.5
    return float(np.mean(q1s[-20:])), float(np.std(q1s[-20:]))


# ══════════════════════════════════════════════════════════════
#  PREDICTION ENGINE
# ══════════════════════════════════════════════════════════════
class Engine:
    def __init__(self, injury_map: Dict, adv_stats: Dict = None,
                 base_stats: Dict = None, hustle_stats: Dict = None):
        self.inj    = injury_map
        self.adv    = adv_stats or {}
        self.base   = base_stats or {}
        self.hustle = hustle_stats or {}

    @staticmethod
    def _confidence(factors: List[Factor]) -> float:
        tw = sum(f.weight for f in factors)
        if tw == 0:
            return 0.0
        wav = sum(f.weighted_score for f in factors) / tw
        conf = 50.0 + (wav - 50.0) * 1.85
        return min(99.0, max(0.0, conf))

    @staticmethod
    def _top_reasons(factors: List[Factor], n: int = 3) -> str:
        top = sorted(factors, key=lambda f: f.weighted_score, reverse=True)[:n]
        return " · ".join(f"{f.name}: {f.description}" for f in top)

    def _abbr(self, name: str) -> str:
        nl = name.lower()
        for abbr, d in self.adv.items():
            if nl in d.get('team_name', '').lower():
                return abbr
        last = name.split()[-1].lower()
        for abbr, d in self.adv.items():
            if last in d.get('team_name', '').lower():
                return abbr
        return ''

    def q1_spread(self, home: Dict, away: Dict, hg: List, ag: List,
                  q1_line: Optional[float]) -> Optional[Prediction]:
        f = []
        h_abbr = self._abbr(home['name'])
        a_abbr = self._abbr(away['name'])

        # Core factors
        hca_s, hca_d = Factors.home_court(True)
        f.append(Factor("Home court",       1.3, hca_s + 5, hca_d))

        hq_s, hq_d = Factors.q1_avg(hg, home['name'])
        aq_s, aq_d = Factors.q1_avg(ag, away['name'])
        f.append(Factor("Home Q1 scoring",  2.5, hq_s, hq_d))
        f.append(Factor("Away Q1 scoring",  2.2, 100 - aq_s, f"Opp: {aq_d}"))

        hi_s, hi_d = Factors.health(home['id'], self.inj)
        ai_s, ai_d = Factors.health(away['id'], self.inj)
        f.append(Factor("Home health",      3.0, hi_s, hi_d))
        f.append(Factor("Away injuries",    2.5, 100 - ai_s, f"Opp: {ai_d}"))

        hf_s, hf_d = Factors.form(hg, home['name'], 5)
        f.append(Factor("Home momentum",    1.5, hf_s, hf_d))

        hr_s, hr_d = Factors.rest(hg)
        ar_s, ar_d = Factors.rest(ag)
        f.append(Factor("Home rest",        1.5, hr_s, hr_d))
        f.append(Factor("Away rest",        1.2, 100 - ar_s, f"Opp: {ar_d}"))

        # Advanced
        if h_abbr:
            ho_s, ho_d = Factors.advanced_ortg(self.adv, h_abbr)
            f.append(Factor("Home ORTG",    1.8, ho_s, ho_d))
            hn_s, hn_d = Factors.advanced_net(self.adv, h_abbr)
            f.append(Factor("Home net rtg", 1.3, hn_s, hn_d))
        if a_abbr:
            ad_s, ad_d = Factors.advanced_drtg(self.adv, a_abbr)
            f.append(Factor("Away DRTG",    1.5, 100 - ad_s, ad_d))
            ae_s, ae_d = Factors.efg(self.adv, a_abbr)
            f.append(Factor("Away eFG%",    1.0, 100 - ae_s, f"Opp: {ae_d}"))
        if h_abbr and self.base:
            se_s, se_d = Factors.shooting_efficiency(self.base, h_abbr)
            f.append(Factor("Home shooting",1.0, se_s, se_d))
            tv_s, tv_d = Factors.turnover_risk(self.base, h_abbr)
            f.append(Factor("Home TOV ctrl",0.8, tv_s, tv_d))

        # B2B penalty
        b2b_h, _ = Factors.b2b_check(hg)
        b2b_a, _ = Factors.b2b_check(ag)
        if b2b_h:
            f.append(Factor("Home B2B",     2.0, 18.0, "Q1 pace hurt on B2B"))
        if b2b_a:
            f.append(Factor("Away B2B",     1.5, 82.0, "Opponent fatigued on B2B"))

        # H2H
        h2h_s, h2h_d = Factors.h2h(hg, ag, home['name'], away['name'])
        f.append(Factor("H2H",              1.2, h2h_s, h2h_d))

        # ATS
        ats_s, ats_d = Factors.ats_coverage(hg, home['name'], q1_line)
        f.append(Factor("Q1 ATS cover",     1.0, ats_s, ats_d))

        conf = self._confidence(f)

        # Monte Carlo
        hq_mean, hq_std = get_q1_stats(hg, home['name'])
        aq_mean, aq_std = get_q1_stats(ag, away['name'])
        mc_home_win, _ = monte_carlo_q1(hq_mean, hq_std, aq_mean, aq_std)

        home_edge = (hq_s * 2.5 + hi_s * 3.0 + hca_s * 1.3) / 6.8
        away_edge = (aq_s * 2.2 + ai_s * 2.5) / 4.7

        pick_team   = home['name'] if home_edge >= away_edge else away['name']
        margin_est  = round(abs(home_edge - away_edge) / 5, 1)
        pick        = f"{pick_team} to win Q1 by ~{margin_est:.0f}pts"

        return Prediction(
            game_id=ev_id(home['id'], away['id']),
            game_label=f"{away['name']} @ {home['name']}",
            bet_type="Q1 Spread", pick=pick, line=q1_line,
            confidence=conf, factors=f,
            rationale=self._top_reasons(f),
            value_edge=conf - 50.0,
            monte_carlo=mc_home_win
        )

    def q1_total(self, home: Dict, away: Dict, hg: List, ag: List,
                 q1_line: Optional[float]) -> Optional[Prediction]:
        f = []
        h_abbr = self._abbr(home['name'])
        a_abbr = self._abbr(away['name'])

        hq_s, hq_d = Factors.q1_avg(hg, home['name'])
        aq_s, aq_d = Factors.q1_avg(ag, away['name'])
        f.append(Factor("Home Q1 avg",      2.0, hq_s, hq_d))
        f.append(Factor("Away Q1 avg",      2.0, aq_s, aq_d))
        f.append(Factor("Combined Q1 pace", 1.5, (hq_s + aq_s) / 2, "Both teams"))

        hi_s, _ = Factors.health(home['id'], self.inj)
        ai_s, _ = Factors.health(away['id'], self.inj)
        f.append(Factor("Combined health",  2.0, (hi_s + ai_s) / 2, "H+A"))

        if h_abbr and a_abbr:
            hp, hp_d = Factors.advanced_pace(self.adv, h_abbr)
            ap, ap_d = Factors.advanced_pace(self.adv, a_abbr)
            f.append(Factor("Pace matchup",   2.0, (hp + ap) / 2,
                            f"H:{self.adv.get(h_abbr,{}).get('pace',99):.0f} A:{self.adv.get(a_abbr,{}).get('pace',99):.0f}"))
            se_s, se_d = Factors.shooting_efficiency(self.base, h_abbr)
            f.append(Factor("Home shooting eff", 1.2, se_s, se_d))

        b2b_h, _ = Factors.b2b_check(hg)
        b2b_a, _ = Factors.b2b_check(ag)
        if b2b_h or b2b_a:
            f.append(Factor("B2B sluggish", 2.5, 18.0, "B2B → Q1 typically 2–4 pts below avg"))

        h2h_s, h2h_d = Factors.h2h(hg, ag, home['name'], away['name'])
        f.append(Factor("H2H tendency",     1.0, h2h_s, h2h_d))

        conf = self._confidence(f)

        # Monte Carlo
        hq_mean, hq_std = get_q1_stats(hg, home['name'])
        aq_mean, aq_std = get_q1_stats(ag, away['name'])
        _, mc_total_avg = monte_carlo_q1(hq_mean, hq_std, aq_mean, aq_std)
        actual_line = q1_line or DEFAULT_Q1_TOTAL
        mc_over_pct = min(100, max(0, 50 + (mc_total_avg - actual_line) * 5))

        pick = f"Q1 OVER {actual_line:.1f}" if mc_total_avg > actual_line else f"Q1 UNDER {actual_line:.1f}"

        return Prediction(
            game_id=ev_id(home['id'], away['id']),
            game_label=f"{away['name']} @ {home['name']}",
            bet_type="Q1 Total OVER", pick=pick, line=actual_line,
            confidence=conf, factors=f,
            rationale=self._top_reasons(f),
            value_edge=conf - 50.0,
            monte_carlo=mc_over_pct
        )

    def analyze_game(self, home: Dict, away: Dict,
                     home_stats: Dict, away_stats: Dict,
                     home_games: List, away_games: List,
                     odds_markets: Optional[Dict] = None) -> List[Prediction]:
        spread_line = odds_markets.get('spread') if odds_markets else None
        total_line  = odds_markets.get('total')  if odds_markets else None
        q1_line     = round(spread_line * 0.25, 1) if spread_line else None
        q1_total    = round(total_line  * 0.25, 1) if total_line  else None

        preds = []
        for fn, kw in [
            (self.q1_spread, {'q1_line': q1_line}),
            (self.q1_total,  {'q1_line': q1_total}),
        ]:
            try:
                p = fn(home, away, home_games, away_games, **kw)
                if p:
                    preds.append(p)
            except Exception:
                pass
        return preds


def ev_id(home_id: str, away_id: str) -> str:
    return f"{home_id}v{away_id}"


# ══════════════════════════════════════════════════════════════
#  COUNTDOWN COMPONENT
# ══════════════════════════════════════════════════════════════
def render_countdown(tip_off_utc: str, game_label: str, compact: bool = False):
    epoch_ms = utc_epoch_ms(tip_off_utc)
    if not epoch_ms:
        return
    uid = hashlib.md5((game_label + str(compact)).encode()).hexdigest()[:8]
    size = "1.3rem" if compact else "1.6rem"
    html = f"""
<div style="display:flex;align-items:center;gap:12px;margin:5px 0;">
  <span style="font-family:'JetBrains Mono',monospace;font-size:.65rem;
               color:#666;letter-spacing:.14em;text-transform:uppercase;">
    TIP-OFF IN
  </span>
  <span id="cd_{uid}" style="font-family:'JetBrains Mono',monospace;
    font-size:{size};font-weight:700;color:#FF6B35;letter-spacing:.06em;">
    --:--:--
  </span>
  <span style="font-family:'JetBrains Mono',monospace;font-size:.6rem;color:#444;letter-spacing:.1em;">CAT</span>
</div>
<script>
(function(){{
  var T={epoch_ms};
  var el=document.getElementById('cd_{uid}');
  if(!el)return;
  function f(n){{return n<10?'0'+n:''+n;}}
  function tick(){{
    var d=T-Date.now();
    if(d<=0){{
      el.textContent='🏀 LIVE';
      el.style.color='#FF1744';
      el.style.animation='pulse 1s ease infinite';
      return;
    }}
    var days=Math.floor(d/86400000);
    var h=Math.floor((d%86400000)/3600000);
    var m=Math.floor((d%3600000)/60000);
    var s=Math.floor((d%60000)/1000);
    var txt=days>0?days+'d '+f(h)+'h '+f(m)+'m':f(h)+':'+f(m)+':'+f(s);
    el.textContent=txt;
    if(d<3600000)el.style.color='#FFB800';
    if(d<600000)el.style.color='#FF1744';
    if(d<60000){{el.style.animation='tickBounce 1s ease infinite';}}
    setTimeout(tick,1000);
  }}
  tick();
}})();
</script>"""
    components.html(html, height=38 if compact else 44)


# ══════════════════════════════════════════════════════════════
#  PREDICTION CARD
# ══════════════════════════════════════════════════════════════
def conf_tier(c: float) -> str:
    if c >= 78: return "🔥 ELITE"
    if c >= 68: return "✅ STRONG"
    if c >= 58: return "⚡ SOLID"
    return "⚪ LEAN"

def conf_class(c: float) -> str:
    if c >= 78: return "tier-strong"
    if c >= 68: return "tier-solid"
    return "tier-lean"


def render_pred(pred: Prediction):
    icon      = BET_ICONS.get(pred.bet_type, "🎯")
    tier      = conf_tier(pred.confidence)
    cls       = conf_class(pred.confidence)
    is_elite  = pred.confidence >= 78
    card_class = "pred-card elite" if is_elite else "pred-card"

    col1, col2, col3 = st.columns([4, 1.5, 1])
    with col1:
        mc_html = (f'<span class="dpill" style="background:rgba(178,75,243,.1);color:#B24BF3;'
                   f'border-color:rgba(178,75,243,.25);">🎲 MC: {pred.monte_carlo:.0f}%</span>'
                   if pred.monte_carlo > 0 else '')
        st.markdown(f"""
<div class="{card_class}">
  <div class="game-label">{icon} {pred.bet_type} &nbsp;·&nbsp; {pred.game_label}</div>
  <div class="pick-label">{pred.pick}</div>
  <div style="font-family:'Inter',sans-serif;font-size:.8rem;color:#999;margin-top:5px;line-height:1.5;">
    {pred.rationale[:150]}{"…" if len(pred.rationale) > 150 else ""}
  </div>
  <div style="margin-top:8px;">
    <span class="dpill">ESPN</span>
    <span class="dpill">NBA Stats</span>
    <span class="dpill">Advanced</span>
    {mc_html}
    {"<span class='dpill' style='background:rgba(255,184,0,.08);color:#FFB800;border-color:rgba(255,184,0,.2);'>🔥 ELITE</span>" if is_elite else ""}
    {f'<span class="ai-tag" style="margin-left:6px;">🕐 {pred.tip_off}</span>' if pred.tip_off else ""}
  </div>
</div>""", unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
<div style="text-align:center;padding:12px 0;">
  <div class="conf-num {cls}">{pred.confidence:.1f}%</div>
  <div style="font-family:'JetBrains Mono',monospace;font-size:.68rem;
              color:#777;letter-spacing:.1em;margin-top:3px;">{tier}</div>
  <div style="font-family:'Inter',sans-serif;font-size:.72rem;color:#555;margin-top:4px;">
    edge +{pred.value_edge:.1f}%
  </div>
</div>""", unsafe_allow_html=True)

    with col3:
        with st.popover("📊"):
            st.markdown(f"**{pred.bet_type}** · {pred.game_label}")
            if pred.tip_off:
                st.caption(f"🕐 {pred.tip_off}")
            if pred.tip_off_utc:
                render_countdown(pred.tip_off_utc, pred.game_label, compact=True)
            if pred.monte_carlo > 0:
                st.caption(f"🎲 Monte Carlo: {pred.monte_carlo:.1f}%")
            st.divider()
            for fac in sorted(pred.factors, key=lambda f: f.weighted_score, reverse=True):
                bar_val = min(1.0, max(0.0, fac.score / 100))
                st.progress(bar_val, text=f"**{fac.name}** {fac.score:.0f}/100 — {fac.description}")

    if pred.tip_off_utc:
        render_countdown(pred.tip_off_utc, pred.game_label + "_m")
    st.markdown('<div style="height:2px;"></div>', unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════
#  RESULTS TAB — Fixed W/L with manual grading
# ══════════════════════════════════════════════════════════════
def render_results_tab(tab):
    with tab:
        st.markdown('<div class="section-title">RESULTS · FULL TRANSPARENCY</div>',
                    unsafe_allow_html=True)

        col_r, col_m, _ = st.columns([1, 1, 4])
        with col_r:
            if st.button("🔄 Auto-Grade", use_container_width=True):
                with st.spinner("Grading…"):
                    n = grade_predictions()
                if n > 0:
                    st.toast(f"✅ {n} pick(s) graded!", icon="🏀")
                st.rerun()
        with col_m:
            st.caption("Manual grade below ↓")

        # Fresh DB read
        try:
            conn = sqlite3.connect('clutch_nba.db', check_same_thread=False)
            all_rows = conn.execute(
                '''SELECT id, game_label, bet_type, pick, line, confidence,
                          result, rationale, created_at, final_score
                   FROM predictions_log ORDER BY created_at DESC'''
            ).fetchall()
            conn.close()
            cols = ['id','game_label','bet_type','pick','line','confidence',
                    'result','rationale','created_at','final_score']
            df_all = pd.DataFrame(all_rows, columns=cols) if all_rows else pd.DataFrame(columns=cols)
        except Exception as e:
            st.error(f"DB error: {e}")
            return

        if df_all.empty:
            st.info("No predictions logged yet. Go to Predictions tab to generate picks.")
            return

        won_df     = df_all[df_all['result'] == 'WON']
        lost_df    = df_all[df_all['result'] == 'LOST']
        pending_df = df_all[df_all['result'] == 'pending']
        graded_df  = df_all[df_all['result'].isin(['WON','LOST'])]
        total_g    = len(graded_df)
        win_rate   = len(won_df) / total_g * 100 if total_g else 0.0

        results_list = graded_df['result'].tolist()
        streak_char, streak_count = '', 0
        for r in results_list:
            if not streak_char:
                streak_char, streak_count = r, 1
            elif r == streak_char:
                streak_count += 1
            else:
                break
        streak_label = f"{streak_char[0]}{streak_count}" if streak_count else '—'
        streak_css   = 'streak-w' if streak_char == 'WON' else ('streak-l' if streak_char == 'LOST' else '')

        # ── Record board ─────────────────────────────────────
        wr_color = '#00E676' if win_rate >= 55 else ('#FFB800' if win_rate >= 50 else '#FF6B35')
        st.markdown(f"""
<div style="background:#0F0F1A;border:1px solid rgba(255,107,53,.14);
            border-radius:14px;padding:28px;text-align:center;margin-bottom:20px;">
  <div style="font-family:'JetBrains Mono',monospace;font-size:.68rem;color:#555;
              letter-spacing:.2em;text-transform:uppercase;margin-bottom:8px;">All-Time Record</div>
  <div class="record-big">
    <span class="rec-w">{len(won_df)}</span>
    <span class="rec-sep">–</span>
    <span class="rec-l">{len(lost_df)}</span>
  </div>
  <div style="font-family:'Bebas Neue',sans-serif;font-size:1.7rem;
              color:{wr_color};letter-spacing:.1em;margin-top:4px;">
    {win_rate:.1f}% WIN RATE
  </div>
  <div style="margin-top:10px;display:flex;gap:8px;justify-content:center;flex-wrap:wrap;">
    <span class="streak-pill {streak_css}">STREAK {streak_label}</span>
    <span class="badge-pending">{len(pending_df)} PENDING</span>
    <span style="font-family:'JetBrains Mono',monospace;font-size:.7rem;
                 color:#555;padding:3px 10px;border:1px solid #222;border-radius:4px;">
      {total_g} GRADED
    </span>
  </div>
</div>""", unsafe_allow_html=True)

        # Metrics row
        m1, m2, m3, m4, m5 = st.columns(5)
        m1.metric("✅ Won",     len(won_df))
        m2.metric("❌ Lost",    len(lost_df))
        m3.metric("⏳ Pending", len(pending_df))
        m4.metric("📊 Graded",  total_g)
        m5.metric("🎯 Win%",    f"{win_rate:.1f}%" if total_g else "—")

        # Win rate progress bar
        if total_g > 0:
            st.markdown(f"""
<div style="margin:8px 0 16px;">
  <div style="font-family:'JetBrains Mono',monospace;font-size:.65rem;color:#555;
              letter-spacing:.12em;text-transform:uppercase;margin-bottom:4px;">
    WIN RATE METER
  </div>
  <div class="mbar-outer" style="height:10px;">
    <div class="mbar-inner" style="width:{min(100,win_rate):.1f}%;height:10px;"></div>
  </div>
  <div style="font-family:'JetBrains Mono',monospace;font-size:.65rem;
              color:#555;margin-top:3px;text-align:right;">50% breakeven →</div>
</div>""", unsafe_allow_html=True)

        # By bet type
        if total_g > 0:
            st.markdown('<div class="section-title" style="font-size:1.1rem;">BY BET TYPE</div>',
                        unsafe_allow_html=True)
            bt_stats = []
            for bt in sorted(graded_df['bet_type'].unique()):
                bt_df = graded_df[graded_df['bet_type'] == bt]
                w  = len(bt_df[bt_df['result'] == 'WON'])
                l  = len(bt_df[bt_df['result'] == 'LOST'])
                wr = w / len(bt_df) * 100
                bt_stats.append({'Bet Type': bt, '✅ W': w, '❌ L': l,
                                  'Total': len(bt_df), 'Win%': f"{wr:.0f}%"})
            st.dataframe(pd.DataFrame(bt_stats), hide_index=True, use_container_width=True)

        # Recent form dots
        if len(results_list) >= 3:
            last10 = results_list[:10]
            st.markdown("**Recent Form** (newest → oldest)")
            dots = ""
            for r in last10:
                dots += (f'<span class="badge-won" style="font-size:.7rem;padding:2px 9px;margin:2px;">'
                         f'W</span>' if r == 'WON' else
                         f'<span class="badge-lost" style="font-size:.7rem;padding:2px 9px;margin:2px;">'
                         f'L</span>')
            st.markdown(dots, unsafe_allow_html=True)

        st.divider()

        # ── WON list ─────────────────────────────────────────
        st.markdown(f"### ✅ Wins ({len(won_df)})")
        if won_df.empty:
            st.info("No graded wins yet. Wins appear automatically after games finish.")
        else:
            for _, r in won_df.iterrows():
                sc = str(r.get('final_score','') or '').strip()
                st.markdown(f"""
<div style="background:rgba(0,230,118,.04);border:1px solid rgba(0,230,118,.18);
            border-radius:10px;padding:14px 18px;margin:6px 0;animation:slideUp .3s ease;">
  <div style="display:flex;justify-content:space-between;align-items:flex-start;">
    <div>
      <div style="font-family:'Inter',sans-serif;font-weight:700;font-size:.9rem;color:#F0F0F5;">
        {r['bet_type']} · {r['game_label']}</div>
      <div style="font-family:'Bebas Neue',sans-serif;font-size:1.4rem;
                  color:#FF6B35;letter-spacing:.05em;">{r['pick']}</div>
      <div style="font-size:.75rem;color:#555;margin-top:2px;">
        {str(r.get('rationale',''))[:100]}
        {f'<br><span style="color:#4ade80;">📊 {sc}</span>' if sc else ''}
      </div>
    </div>
    <div style="text-align:right;flex-shrink:0;padding-left:14px;">
      <span class="badge-won">WON</span>
      <div style="font-family:'Bebas Neue',sans-serif;font-size:1.4rem;
                  color:#00E676;margin-top:4px;">{float(r['confidence']):.1f}%</div>
      <div style="font-size:.68rem;color:#555;">
        {str(r.get('created_at',''))[:16].replace('T',' ')}
      </div>
    </div>
  </div>
</div>""", unsafe_allow_html=True)

        st.divider()

        # ── LOST list ─────────────────────────────────────────
        st.markdown(f"### ❌ Losses ({len(lost_df)})")
        if lost_df.empty:
            st.info("No graded losses yet.")
        else:
            for _, r in lost_df.iterrows():
                sc = str(r.get('final_score','') or '').strip()
                st.markdown(f"""
<div style="background:rgba(255,23,68,.03);border:1px solid rgba(255,23,68,.16);
            border-radius:10px;padding:14px 18px;margin:6px 0;">
  <div style="display:flex;justify-content:space-between;align-items:flex-start;">
    <div>
      <div style="font-family:'Inter',sans-serif;font-weight:700;font-size:.9rem;color:#F0F0F5;">
        {r['bet_type']} · {r['game_label']}</div>
      <div style="font-family:'Bebas Neue',sans-serif;font-size:1.4rem;
                  color:#777;letter-spacing:.05em;">{r['pick']}</div>
      <div style="font-size:.75rem;color:#555;margin-top:2px;">
        {str(r.get('rationale',''))[:100]}
        {f'<br><span style="color:#f87171;">📊 {sc}</span>' if sc else ''}
      </div>
    </div>
    <div style="text-align:right;flex-shrink:0;padding-left:14px;">
      <span class="badge-lost">LOST</span>
      <div style="font-family:'Bebas Neue',sans-serif;font-size:1.4rem;
                  color:#FF6B35;margin-top:4px;">{float(r['confidence']):.1f}%</div>
      <div style="font-size:.68rem;color:#555;">
        {str(r.get('created_at',''))[:16].replace('T',' ')}
      </div>
    </div>
  </div>
</div>""", unsafe_allow_html=True)

        # ── PENDING with manual grade buttons ─────────────────
        if not pending_df.empty:
            st.divider()
            st.markdown(f"### ⏳ Pending ({len(pending_df)}) — Manual Grade")
            st.caption("Auto-grading runs on Refresh. Use buttons below to grade manually for full transparency.")

            for _, r in pending_df.iterrows():
                with st.container():
                    c1, c2, c3 = st.columns([5, 1, 1])
                    with c1:
                        st.markdown(f"""
<div style="background:rgba(0,176,255,.03);border:1px solid rgba(0,176,255,.14);
            border-radius:8px;padding:10px 14px;margin:4px 0;">
  <div style="font-family:'Inter',sans-serif;font-weight:600;font-size:.85rem;color:#ddd;">
    {r['bet_type']} · {r['game_label']}</div>
  <div style="font-family:'Bebas Neue',sans-serif;font-size:1.3rem;
              color:#FF6B35;letter-spacing:.04em;">{r['pick']}</div>
  <div style="font-size:.7rem;color:#555;">
    Conf: {float(r['confidence']):.1f}% · Line: {r['line'] if r['line'] else '—'} ·
    {str(r.get('created_at',''))[:16].replace('T',' ')}
  </div>
</div>""", unsafe_allow_html=True)
                    with c2:
                        if st.button("✅ WIN", key=f"w_{r['id']}", use_container_width=True):
                            manual_grade(r['id'], 'WON')
                            st.toast("Marked as WON ✅")
                            st.rerun()
                    with c3:
                        if st.button("❌ LOSS", key=f"l_{r['id']}", use_container_width=True):
                            manual_grade(r['id'], 'LOST')
                            st.toast("Marked as LOST ❌")
                            st.rerun()


# ══════════════════════════════════════════════════════════════
#  MAIN APP
# ══════════════════════════════════════════════════════════════
def main():
    try:
        from streamlit_autorefresh import st_autorefresh
        st_autorefresh(interval=60_000, key="clutch_refresh")
    except ImportError:
        pass

    # ── Sidebar ───────────────────────────────────────────────
    with st.sidebar:
        st.markdown("## ⚙️ Settings")
        odds_key = st.text_input("The Odds API Key", type="password",
                                  placeholder="optional — free at the-odds-api.com")
        if not odds_key:
            try:
                odds_key = st.secrets.get("ODDS_API_KEY", "")
            except Exception:
                pass

        st.divider()
        rec = get_record_stats()
        wr_c = '#00E676' if rec['win_rate'] >= 55 else ('#FFB800' if rec['win_rate'] >= 50 else '#FF6B35')
        st.markdown(f"""
<div style="text-align:center;">
  <div style="font-family:'Bebas Neue',sans-serif;font-size:.75rem;
              letter-spacing:.18em;color:#444;margin-bottom:2px;">RECORD</div>
  <div style="font-family:'Bebas Neue',sans-serif;font-size:2.8rem;letter-spacing:.06em;">
    <span style="color:#00E676;">{rec['won']}</span>
    <span style="color:#333;">–</span>
    <span style="color:#FF1744;">{rec['lost']}</span>
  </div>
  <div style="font-family:'JetBrains Mono',monospace;font-size:.72rem;color:{wr_c};">
    {rec['win_rate']:.1f}% · {rec['streak']}
  </div>
  <div style="font-family:'JetBrains Mono',monospace;font-size:.65rem;color:#444;margin-top:2px;">
    {rec['pending']} pending
  </div>
</div>""", unsafe_allow_html=True)
        st.divider()
        st.caption(f"🕐 {datetime.now().strftime('%H:%M:%S')} · {SEASON}")
        st.caption("💡 No API key needed. Odds API = optional.")

    # ── Hero ──────────────────────────────────────────────────
    rec = get_record_stats()
    wr_color = '#00E676' if rec['win_rate'] >= 55 else ('#FFB800' if rec['win_rate'] >= 50 else '#FF6B35')
    st.markdown(f"""
<div class="hero">
  <div style="display:flex;justify-content:space-between;align-items:flex-start;flex-wrap:wrap;gap:16px;">
    <div>
      <div class="brand">CLUTCH</div>
      <div class="brand-sub">NBA · Intelligence · System · 2024-25</div>
      <div class="brand-tag">
        Monte Carlo · Advanced AI · 14+ factors · Live data · Full W/L transparency
      </div>
    </div>
    <div style="text-align:right;">
      <div style="font-family:'Bebas Neue',sans-serif;font-size:.72rem;
                  letter-spacing:.2em;color:#444;margin-bottom:3px;">ALL-TIME</div>
      <div style="font-family:'Bebas Neue',sans-serif;font-size:3rem;
                  letter-spacing:.06em;line-height:1;">
        <span style="color:#00E676;">{rec['won']}</span>
        <span style="color:#2a2a2a;">–</span>
        <span style="color:#FF1744;">{rec['lost']}</span>
      </div>
      <div style="font-family:'JetBrains Mono',monospace;font-size:.78rem;color:{wr_color};">
        {rec['win_rate']:.1f}% win rate
      </div>
    </div>
  </div>
  <div style="margin-top:12px;display:flex;gap:6px;flex-wrap:wrap;">
    <span class="dpill">ESPN Scoreboard</span>
    <span class="dpill">NBA Stats API</span>
    <span class="dpill">ORTG · DRTG · PACE</span>
    <span class="dpill">eFG% · TS%</span>
    <span class="dpill">Injury Reports</span>
    <span class="dpill">H2H Records</span>
    <span class="dpill">B2B Fatigue</span>
    <span class="dpill">Hustle Stats</span>
    <span class="dpill">Monte Carlo</span>
    <span class="dpill">Live Odds</span>
  </div>
</div>""", unsafe_allow_html=True)

    # ── Data load ─────────────────────────────────────────────
    with st.spinner("Syncing live data…"):
        scoreboard      = fetch_scoreboard()
        upcoming_events = fetch_upcoming_events()
        injuries        = fetch_injuries()
        adv_stats       = fetch_nba_advanced_stats()
        base_stats      = fetch_nba_base_stats()
        hustle_stats    = fetch_nba_hustle_stats()
        odds_data       = fetch_odds(odds_key) if odds_key else []

    games = scoreboard.get('events', [])

    inj_map: Dict[str, List] = {}
    for inj in injuries:
        tid = inj.get('team_id', '')
        if tid:
            inj_map.setdefault(tid, []).append(inj)

    odds_map: Dict[str, Dict] = {}
    for od in odds_data:
        home_key = od.get('home_team', '').lower()
        entry = {}
        for bm in od.get('bookmakers', [])[:2]:
            for mkt in bm.get('markets', []):
                key = mkt.get('key', '')
                if key == 'spreads':
                    for out in mkt.get('outcomes', []):
                        if od.get('home_team','').lower() in out.get('name','').lower():
                            entry['spread'] = abs(float(out.get('point', 0)))
                elif key == 'totals':
                    for out in mkt.get('outcomes', [])[:1]:
                        entry['total'] = float(out.get('point', DEFAULT_TOTAL))
        if entry:
            odds_map[home_key] = entry

    # ── Tabs ──────────────────────────────────────────────────
    tab_preds, tab_live, tab_injuries, tab_teams, tab_history, tab_results = st.tabs([
        "🎯 Predictions", "🟢 Live", "🏥 Injuries", "📊 Teams", "📖 Log", "🏆 Results"
    ])

    engine = Engine(inj_map, adv_stats, base_stats, hustle_stats)

    # ════════════════════════════════════════════════════════
    #  TAB 1 — PREDICTIONS
    # ════════════════════════════════════════════════════════
    with tab_preds:
        st.markdown("<div class='section-title'>TODAY'S PICKS</div>", unsafe_allow_html=True)

        if not upcoming_events:
            st.info("No upcoming games in the next 48 hours, or ESPN data is loading.")
            st.caption("Could be an off-day, All-Star break, or end of season.")
        else:
            cat_now = datetime.utcnow() + CAT_OFFSET
            with st.expander(f"📅 {len(upcoming_events)} game(s) on slate", expanded=True):
                for ev in upcoming_events:
                    comps = ev.get('competitions', [])
                    if not comps:
                        continue
                    cptrs = comps[0].get('competitors', [])
                    if len(cptrs) < 2:
                        continue
                    home_c = next((c for c in cptrs if c.get('homeAway') == 'home'), cptrs[0])
                    away_c = next((c for c in cptrs if c.get('homeAway') == 'away'), cptrs[1])
                    h_name = home_c.get('team', {}).get('displayName', 'Home')
                    a_name = away_c.get('team', {}).get('displayName', 'Away')
                    tip_utc = ev.get('date', '')
                    tip_cat = to_cat(tip_utc)
                    st.markdown(f"""
<div class="slate-row">
  <div>
    <div class="slate-teams">🏀 {a_name} <span style="color:#333;">@</span> {h_name}</div>
    <div class="slate-time">🕐 {tip_cat}</div>
  </div>
</div>""", unsafe_allow_html=True)
                    render_countdown(tip_utc, f"{a_name}@{h_name}")

            all_preds: List[Prediction] = []
            prog = st.progress(0, "Analysing matchups…")

            for idx, event in enumerate(upcoming_events):
                prog.progress((idx + 1) / len(upcoming_events),
                              f"Processing {idx+1}/{len(upcoming_events)}…")
                comps = event.get('competitions', [])
                if not comps:
                    continue
                comp = comps[0]
                competitors = comp.get('competitors', [])
                if len(competitors) < 2:
                    continue

                home_c = next((c for c in competitors if c.get('homeAway') == 'home'), competitors[0])
                away_c = next((c for c in competitors if c.get('homeAway') == 'away'), competitors[1])

                home = {'id': str(home_c.get('team', {}).get('id', '')),
                        'name': home_c.get('team', {}).get('displayName', 'Home')}
                away = {'id': str(away_c.get('team', {}).get('id', '')),
                        'name': away_c.get('team', {}).get('displayName', 'Away')}

                tip_utc     = event.get('date', '')
                tip_cat_s   = to_cat_short(tip_utc)
                event_id    = event.get('id', '')

                home_stats  = fetch_team_stats(home['id'])
                away_stats  = fetch_team_stats(away['id'])
                home_games  = fetch_team_schedule(home['id'])
                away_games  = fetch_team_schedule(away['id'])

                espn_lines  = extract_espn_odds(comp)
                matched_odds = {}
                for kf, od in odds_map.items():
                    if kf in home['name'].lower() or home['name'].lower().split()[-1] in kf:
                        matched_odds = od
                        break
                final_odds = {**matched_odds, **espn_lines}
                if not final_odds.get('total'):
                    final_odds['total'] = DEFAULT_TOTAL

                preds = engine.analyze_game(home, away, home_stats, away_stats,
                                             home_games, away_games, final_odds or None)

                for p in preds:
                    p.tip_off     = tip_cat_s
                    p.tip_off_utc = tip_utc
                    # Use ESPN event ID directly for reliable grading
                    p.game_id     = event_id if event_id else p.game_id
                    if p.bet_type in ["Q1 Spread", "Q1 Total OVER"]:
                        all_preds.append(p)
                        save_prediction(p.to_dict(), p.game_label)

            prog.empty()
            all_preds.sort(key=lambda x: x.confidence, reverse=True)

            if not all_preds:
                st.info("No predictions generated — ESPN data may still be loading.")
            else:
                elite  = [p for p in all_preds if p.confidence >= 78]
                strong = [p for p in all_preds if 68 <= p.confidence < 78]
                solid  = [p for p in all_preds if p.confidence < 68]

                m1, m2, m3, m4 = st.columns(4)
                m1.metric("Games Analysed",  len(upcoming_events))
                m2.metric("🔥 Elite",        len(elite))
                m3.metric("✅ Strong",        len(strong))
                m4.metric("⚡ Solid",         len(solid))

                st.markdown("""
<div style="font-family:'JetBrains Mono',monospace;font-size:.68rem;color:#555;
            letter-spacing:.08em;margin:8px 0;">
  🔥 ELITE ≥78% · ✅ STRONG 68–77% · ⚡ SOLID &lt;68% · sorted by confidence · Monte Carlo included
</div>""", unsafe_allow_html=True)
                st.divider()
                for pred in all_preds:
                    render_pred(pred)

    # ════════════════════════════════════════════════════════
    #  TAB 2 — LIVE
    # ════════════════════════════════════════════════════════
    with tab_live:
        st.markdown(f'<div class="section-title">LIVE · {datetime.now().strftime("%d %b %Y")}</div>',
                    unsafe_allow_html=True)
        if not games:
            st.info("No games today or scoreboard loading…")
        else:
            for event in games:
                comps = event.get('competitions', [])
                if not comps:
                    continue
                comp = comps[0]
                competitors = comp.get('competitors', [])
                if len(competitors) < 2:
                    continue
                home_c = next((c for c in competitors if c.get('homeAway') == 'home'), competitors[0])
                away_c = next((c for c in competitors if c.get('homeAway') == 'away'), competitors[1])
                home_name = home_c.get('team', {}).get('displayName', 'Home')
                away_name = away_c.get('team', {}).get('displayName', 'Away')

                def _s(c):
                    s = c.get('score')
                    if isinstance(s, dict): return s.get('displayValue', '—')
                    return str(s) if s is not None else '—'

                hs       = _s(home_c)
                as_      = _s(away_c)
                status   = comp.get('status', {}).get('type', {}).get('description', 'Scheduled')
                game_utc = event.get('date', '')
                is_live  = comp.get('status', {}).get('type', {}).get('state', '') == 'in'
                live_html = '<span class="live-dot"></span><span class="live-text">LIVE</span>' if is_live else ''

                od = (comp.get('odds', [{}]) or [{}])[0]
                odds_str = ''
                if od.get('details'): odds_str += f"Spread: <b>{od['details']}</b>"
                if od.get('overUnder'): odds_str += f"  ·  O/U: <b>{od['overUnder']}</b>"

                st.markdown(f"""
<div class="score-card">
  <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px;">
    <div style="flex:1;min-width:110px;">
      <div class="score-team">{away_name}</div>
      <div class="score-big" style="color:#F0F0F5;">{as_}</div>
    </div>
    <div style="text-align:center;padding:0 8px;">
      <div style="font-family:'Bebas Neue',sans-serif;font-size:.95rem;color:#333;letter-spacing:.1em;">VS</div>
      <div style="margin-top:4px;">{live_html}</div>
      <div style="font-family:'JetBrains Mono',monospace;font-size:.65rem;color:#555;margin-top:3px;">{status}</div>
    </div>
    <div style="flex:1;min-width:110px;text-align:right;">
      <div class="score-team">{home_name}</div>
      <div class="score-big" style="color:#FF6B35;">{hs}</div>
    </div>
  </div>
  {f"<div style='font-family:JetBrains Mono,monospace;font-size:.7rem;color:#555;margin-top:8px;'>{odds_str}</div>" if odds_str else ""}
</div>""", unsafe_allow_html=True)
                if not is_live and game_utc:
                    render_countdown(game_utc, f"live_{home_name}", compact=True)

    # ════════════════════════════════════════════════════════
    #  TAB 3 — INJURIES
    # ════════════════════════════════════════════════════════
    with tab_injuries:
        st.markdown('<div class="section-title">INJURY REPORT</div>', unsafe_allow_html=True)
        if not injuries:
            st.info("Injury data unavailable from ESPN.")
        else:
            STATUS_ICONS = {
                'OUT': ('🔴', 'inj-out'), 'DOUBTFUL': ('🟠', 'inj-doubt'),
                'QUESTIONABLE': ('🟡', 'inj-question'), 'PROBABLE': ('🟢', 'inj-probable'),
                'DAY-TO-DAY': ('🟡', 'inj-question'),
            }
            teams_inj: Dict[str, List] = {}
            for inj in injuries:
                teams_inj.setdefault(inj.get('team', 'Unknown'), []).append(inj)

            sev_filter = st.multiselect("Status filter",
                ["OUT","DOUBTFUL","QUESTIONABLE","PROBABLE","DAY-TO-DAY"],
                default=["OUT","DOUBTFUL","QUESTIONABLE"])

            for team_name in sorted(teams_inj.keys()):
                inj_list = [i for i in teams_inj[team_name]
                            if any(kw in i.get('status','').upper() for kw in sev_filter)]
                if not inj_list:
                    continue
                with st.expander(f"🏀 {team_name}  ({len(inj_list)})"):
                    for inj in inj_list:
                        s  = inj.get('status', '').upper()
                        ic, css = next(((v, c) for k, (v, c) in STATUS_ICONS.items() if k in s), ('⚪', ''))
                        pos = f"[{inj.get('position','')}]" if inj.get('position') else ""
                        st.markdown(f"{ic} **{inj.get('player','?')}** {pos} — "
                                    f"<span class='{css}'>{s}</span>", unsafe_allow_html=True)
                        if inj.get('description'):
                            st.caption(f"  {inj['description']}")
                        if inj.get('return_date'):
                            st.caption(f"  Expected: {inj['return_date']}")

    # ════════════════════════════════════════════════════════
    #  TAB 4 — TEAMS
    # ════════════════════════════════════════════════════════
    with tab_teams:
        st.markdown('<div class="section-title">TEAM DEEP DIVE</div>', unsafe_allow_html=True)
        all_teams = fetch_all_teams()
        if not all_teams:
            st.warning("Teams loading…")
        else:
            name_to_id   = {t['name']: t['id']  for t in all_teams}
            team_abbrs   = {t['name']: t.get('abbr', '') for t in all_teams}
            sel = st.selectbox("Select team", sorted(name_to_id.keys()))
            if sel:
                tid  = name_to_id[sel]
                abbr = team_abbrs.get(sel, '')
                with st.spinner(f"Loading {sel}…"):
                    t_stats = fetch_team_stats(tid)
                    t_games = fetch_team_schedule(tid)
                    t_inj   = [i for i in injuries if i.get('team') == sel]
                    t_adv   = adv_stats.get(abbr, {})
                    t_base  = base_stats.get(abbr, {})

                col_a, col_b = st.columns(2)
                with col_a:
                    st.markdown("#### Last 10 Games")
                    completed = [g for g in t_games if g.get('status') in STATUS_FINAL]
                    last10 = completed[-10:]
                    if last10:
                        rows = []
                        for g in reversed(last10):
                            is_h = g.get('home_team', '') == sel
                            hs, as_ = g.get('home_score', 0), g.get('away_score', 0)
                            won = (is_h and hs > as_) or (not is_h and as_ > hs)
                            margin = (hs - as_) if is_h else (as_ - hs)
                            opp = g.get('away_team' if is_h else 'home_team', '?')
                            rows.append({'Result': '✅' if won else '❌', 'Opponent': opp[:18],
                                         'Score': f"{hs}–{as_}", 'Margin': f"{margin:+d}",
                                         'Q1': f"{g.get('q1_home' if is_h else 'q1_away', 0):.0f}"})
                        st.dataframe(pd.DataFrame(rows), hide_index=True, use_container_width=True)
                    else:
                        st.info("No completed games.")
                    if t_adv:
                        st.markdown("#### Advanced Metrics")
                        adv_rows = [
                            {'Metric': 'Offensive Rating', 'Value': f"{t_adv.get('ortg',0):.1f}"},
                            {'Metric': 'Defensive Rating', 'Value': f"{t_adv.get('drtg',0):.1f}"},
                            {'Metric': 'Net Rating',       'Value': f"{t_adv.get('net',0):+.1f}"},
                            {'Metric': 'Pace',             'Value': f"{t_adv.get('pace',0):.1f}"},
                            {'Metric': 'eFG%',             'Value': f"{t_adv.get('efg',0):.1%}"},
                        ]
                        st.dataframe(pd.DataFrame(adv_rows), hide_index=True, use_container_width=True)

                with col_b:
                    st.markdown("#### Health Status")
                    if t_inj:
                        for inj in t_inj:
                            s  = inj.get('status', '').upper()
                            ic = '🔴' if 'OUT' in s else ('🟠' if 'DOUBT' in s else '🟡')
                            st.markdown(f"{ic} **{inj.get('player','?')}** — {s}")
                            if inj.get('description'):
                                st.caption(f"  {inj['description']}")
                    else:
                        st.success("✅ Full squad available")
                    if t_base:
                        st.markdown("#### Season Averages")
                        base_rows = [
                            {'Stat': 'Points/g',   'Value': f"{t_base.get('pts',0):.1f}"},
                            {'Stat': 'Rebounds/g', 'Value': f"{t_base.get('reb',0):.1f}"},
                            {'Stat': 'Assists/g',  'Value': f"{t_base.get('ast',0):.1f}"},
                            {'Stat': 'FG%',        'Value': f"{t_base.get('fgpct',0):.1%}"},
                            {'Stat': '3P%',        'Value': f"{t_base.get('fg3pct',0):.1%}"},
                            {'Stat': 'Win%',       'Value': f"{t_base.get('w_pct',0):.1%}"},
                            {'Stat': 'TOV/g',      'Value': f"{t_base.get('tov',0):.1f}"},
                        ]
                        st.dataframe(pd.DataFrame(base_rows), hide_index=True, use_container_width=True)

                st.markdown("#### Q1 Scoring — Last 20 Games")
                q1_vals = []
                for g in completed[-20:]:
                    is_h = g.get('home_team', '') == sel
                    v = g.get('q1_home' if is_h else 'q1_away', 0)
                    if v and v > 0:
                        q1_vals.append({'Game': g.get('date', '')[:10], 'Q1': float(v)})
                if q1_vals:
                    st.line_chart(pd.DataFrame(q1_vals).set_index('Game')['Q1'],
                                  use_container_width=True)

    # ════════════════════════════════════════════════════════
    #  TAB 5 — LOG
    # ════════════════════════════════════════════════════════
    with tab_history:
        st.markdown('<div class="section-title">PREDICTION LOG</div>', unsafe_allow_html=True)
        try:
            conn = get_db()
            rows = conn.execute(
                '''SELECT game_label, bet_type, pick, confidence, result, created_at
                   FROM predictions_log ORDER BY created_at DESC LIMIT 300'''
            ).fetchall()
            if rows:
                df = pd.DataFrame(rows, columns=['Game','Bet Type','Pick','Confidence%','Result','Logged'])
                df['Confidence%'] = df['Confidence%'].apply(lambda x: f"{x:.2f}%")
                def _color(v):
                    if v == 'WON':  return 'background-color:#0a2a0a;color:#4ade80'
                    if v == 'LOST': return 'background-color:#2a0a0a;color:#f87171'
                    return ''
                st.dataframe(df.style.map(_color, subset=['Result']),
                             hide_index=True, use_container_width=True)
            else:
                st.info("No predictions logged yet.")
        except Exception as e:
            st.info(f"Log: {e}")

    # ════════════════════════════════════════════════════════
    #  TAB 6 — RESULTS
    # ════════════════════════════════════════════════════════
    render_results_tab(tab_results)


if __name__ == "__main__":
    main()
