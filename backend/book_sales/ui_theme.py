"""Centralised design tokens and stylesheet for the Haribol Book Distribution UI.

Presentation only: nothing here reads or changes application data.
"""

import re

PALETTE = {
    "forest": "#164B38",
    "deep": "#205C46",
    "green": "#2C805A",
    "gold": "#D6AD58",
    "gold_deep": "#B8892F",
    "cream": "#F7F8F5",
    "white": "#FFFFFF",
    "ink": "#24332C",
    "muted": "#7B8580",
    "line": "#E3E9E4",
    "track": "#E9EEEA",
    "success": "#1F7A4D",
    "success_bg": "#E3F3EA",
    "critical": "#B3261E",
    "critical_bg": "#FBE4E2",
}

# Coordinated, muted accents for the KPI cards.
ACCENTS = {
    "green": "#2C805A",
    "gold": "#C79A38",
    "copper": "#C0773E",
    "blue": "#5878B0",
    "teal": "#2A8F8A",
    "violet": "#8070B5",
}

CHART_COLORS = {
    "copies": "#2C805A",
    "laxmi": "#D6AD58",
    "shastra": "#4F7FC0",
}

CATEGORY_COLORS = {
    "Small Books": "#E8912D",
    "Medium Books": "#2A8F8A",
    "Big Books": "#4F7FC0",
    "Maha Big Books": "#B8892F",
    "Srimad Bhagavatam": "#8070B5",
    "Caitanya Caritamrita": "#C0773E",
    "Other": "#7B8580",
}

# (background, text, accent) shared by the readiness table and the summary tiles.
READINESS_STYLES = {
    "Extremely critical": ("#FDE2E2", "#8A1C1C", "#D64545"),
    "Slightly critical": ("#FFE5C2", "#804000", "#E8912D"),
    "Warning": ("#FFF3B0", "#665000", "#D9B23A"),
}

FONT_IMPORT = (
    "@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700"
    "&family=Poppins:wght@500;600;700&display=swap');"
)


def _root_tokens():
    return (
        ":root{"
        f"--forest:{PALETTE['forest']};"
        f"--green-950:{PALETTE['forest']};"
        f"--deep:{PALETTE['deep']};"
        f"--green-900:{PALETTE['deep']};"
        f"--green-800:{PALETTE['deep']};"
        f"--green-700:{PALETTE['green']};"
        f"--gold:{PALETTE['gold']};"
        f"--gold-deep:{PALETTE['gold_deep']};"
        f"--off-white:{PALETTE['cream']};"
        f"--cream:{PALETTE['cream']};"
        f"--ink:{PALETTE['ink']};"
        f"--muted:{PALETTE['muted']};"
        f"--line:{PALETTE['line']};"
        f"--track:{PALETTE['track']};"
        "--font-body:'Inter','Segoe UI',system-ui,-apple-system,sans-serif;"
        "--font-head:'Poppins','Inter','Segoe UI',system-ui,sans-serif;"
        "--shadow-sm:0 1px 2px rgba(22,75,56,.05),0 6px 18px rgba(22,75,56,.06);"
        "--shadow-md:0 2px 6px rgba(22,75,56,.08),0 18px 40px rgba(22,75,56,.14);"
        "--radius:18px;"
        "}"
    )


STATIC_CSS = """
/* ---------- Base & typography ---------- */
.stApp{
  background:
    radial-gradient(900px 380px at 100% -5%, rgba(214,173,88,.10), transparent 62%),
    var(--cream);
  color:var(--ink);
  font-family:var(--font-body);
  font-size:15px;
}
.stApp [data-testid="stMarkdownContainer"],
.stApp [data-testid="stMarkdownContainer"] p,
.stApp [data-testid="stCaptionContainer"],
.stApp [data-testid="stWidgetLabel"] p,
.stApp label, .stApp button, .stApp input, .stApp textarea,
.stApp [data-baseweb="select"], .stApp [data-baseweb="tab"]{
  font-family:var(--font-body);
}
.stApp h1,.stApp h2,.stApp h3,.stApp h4,.stApp h5,.stApp h6{
  font-family:var(--font-head) !important;
  color:var(--forest) !important;
  letter-spacing:-.01em;
}
[data-testid="stHeader"]{background:transparent;}
[data-testid="stMainBlockContainer"]{
  box-sizing:border-box; width:100%; max-width:1480px; margin:0 auto;
  padding:1.6rem clamp(1rem,2.6vw,2.6rem) 3rem;
}
[data-testid="stCaptionContainer"]{color:var(--muted);}

/* ---------- Sidebar ---------- */
[data-testid="stSidebar"]{
  background:linear-gradient(185deg,#164B38 0%,#123C2E 100%);
  border-right:1px solid rgba(214,173,88,.28);
}
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"],
[data-testid="stSidebar"] p, [data-testid="stSidebar"] span{color:#F2F7F3;}
.brand-mark{
  width:54px;height:54px;border-radius:16px;display:grid;place-items:center;
  font-size:1.7rem;line-height:1;margin:.3rem 0 .9rem;
  background:linear-gradient(145deg,rgba(214,173,88,.30),rgba(214,173,88,.10));
  border:1px solid rgba(214,173,88,.55);
  box-shadow:0 8px 22px rgba(0,0,0,.18);
}
.brand-name{
  font-family:var(--font-head);font-size:1.18rem;line-height:1.25;font-weight:700;
  color:#fff;letter-spacing:.005em;
}
.brand-caption{color:#CFE0D5;font-size:.8rem;margin:.45rem 0 1.1rem;line-height:1.45;}
[data-testid="stSidebar"] [data-testid="stExpander"]{
  background:transparent !important;border:0 !important;box-shadow:none !important;
  border-radius:0 !important;
}
[data-testid="stSidebar"] [data-testid="stExpander"] summary{
  background:transparent !important;padding:.35rem .35rem .25rem !important;
}
[data-testid="stSidebar"] [data-testid="stExpander"] summary,
[data-testid="stSidebar"] [data-testid="stExpander"] summary *{
  color:var(--gold) !important;text-transform:uppercase;letter-spacing:.14em;
  font-size:.7rem !important;font-weight:700 !important;
}
[data-testid="stSidebar"] [data-testid^="stBaseButton-"]{
  justify-content:flex-start !important;text-align:left !important;
  gap:.65rem;width:100%;min-height:2.7rem;padding:.5rem .85rem !important;
  border:0 !important;border-radius:12px !important;box-shadow:none !important;
  background:transparent !important;color:#EAF2ED !important;font-weight:500;
  transition:background .15s ease,transform .15s ease;
}
[data-testid="stSidebar"] [data-testid^="stBaseButton-"] > div,
[data-testid="stSidebar"] [data-testid^="stBaseButton-"] [data-testid="stMarkdownContainer"]{
  justify-content:flex-start !important;text-align:left !important;
}
[data-testid="stSidebar"] [data-testid^="stBaseButton-"] p{
  color:inherit !important;font-weight:inherit;font-size:.93rem;margin:0;
}
[data-testid="stSidebar"] [data-testid="stBaseButton-secondary"]:hover{
  background:rgba(255,255,255,.09) !important;color:#fff !important;transform:translateX(2px);
}
[data-testid="stSidebar"] [data-testid="stBaseButton-primary"]{
  background:linear-gradient(90deg,rgba(214,173,88,.30),rgba(214,173,88,.06)) !important;
  color:#fff !important;font-weight:650;
  box-shadow:inset 3px 0 0 var(--gold) !important;
}
[data-testid="stSidebar"] hr{border-color:rgba(255,255,255,.12);}
[data-testid="stSidebar"] [data-testid="stCaptionContainer"],
[data-testid="stSidebar"] [data-testid="stCaptionContainer"] *{
  color:#B9CFC1 !important;letter-spacing:.06em;font-size:.72rem;
}

/* ---------- Cards (keyed containers) ---------- */
[class*="st-key-card_"]{
  background:#fff;border:1px solid var(--line);border-radius:var(--radius);
  padding:1.15rem 1.3rem 1.05rem;box-shadow:var(--shadow-sm);
}
[class*="st-key-card_"] h4{
  position:relative;margin:0 !important;padding:0 0 0 .8rem !important;
  font-size:1.05rem !important;font-weight:650 !important;
}
[class*="st-key-card_"] h4::before{
  content:"";position:absolute;left:0;top:.18em;bottom:.18em;width:4px;border-radius:4px;
  background:var(--gold);
}
.hbd-card-sub{color:var(--muted);font-size:.82rem;margin:-.15rem 0 .1rem .8rem;}

/* ---------- Hero ---------- */
.st-key-hero{
  position:relative;overflow:hidden;color:#fff;border-radius:26px;
  padding:1.35rem 1.7rem;
  background:linear-gradient(120deg,#164B38 0%,#1D5640 55%,#2A6B52 100%);
  border:1px solid rgba(214,173,88,.45);box-shadow:var(--shadow-md);
}
.st-key-hero::after{
  content:"";position:absolute;inset:0;pointer-events:none;
  background:
    radial-gradient(520px 260px at 92% -10%, rgba(214,173,88,.30), transparent 60%),
    radial-gradient(380px 220px at -5% 110%, rgba(214,173,88,.14), transparent 60%);
}
.st-key-hero > *{position:relative;z-index:1;}
.st-key-hero [data-testid="stImage"]{max-width:200px;margin:0 auto;}
.st-key-hero [data-testid="stImage"] img{
  border-radius:18px;border:3px solid var(--gold);
  box-shadow:0 14px 30px rgba(0,0,0,.32);
}
.st-key-hero [data-testid="stImageCaption"],.st-key-hero figcaption{
  color:#E4EEE7 !important;text-align:center;font-size:.78rem;letter-spacing:.04em;margin-top:.35rem;
}
.hbd-hero-brand{display:flex;align-items:center;gap:.6rem;flex-wrap:wrap;margin-bottom:.7rem;}
.hbd-hero-brand__name{
  font-family:var(--font-head);font-weight:700;font-size:.95rem;color:var(--gold);
  letter-spacing:.04em;text-transform:uppercase;
}
.hbd-hero-brand__tag{color:#D4E4DA;font-size:.85rem;}
.hbd-quote{position:relative;padding-left:2.6rem;}
.hbd-quote::before{
  content:"\\201C";position:absolute;left:0;top:-.55rem;font-family:Georgia,serif;
  font-size:4.2rem;line-height:1;color:var(--gold);opacity:.95;
}
.hbd-quote__text{
  font-family:var(--font-body);font-size:clamp(1.02rem,1.5vw,1.28rem);line-height:1.6;
  font-weight:500;color:#fff;font-style:italic;
}
.hbd-quote__attr{margin-top:.7rem;font-size:.88rem;color:var(--gold);font-weight:600;line-height:1.5;}
.hbd-mantra{
  text-align:center;line-height:1.85;font-family:var(--font-head);font-weight:500;
  font-size:clamp(.95rem,1.25vw,1.12rem);color:var(--forest);
  background:linear-gradient(180deg,#FFFDF6,#F7F1DE);
  border:1px solid rgba(214,173,88,.65);border-radius:20px;padding:1.1rem 1rem;
  box-shadow:0 10px 26px rgba(0,0,0,.18);
}

/* ---------- Dashboard header ---------- */
.hbd-eyebrow{
  text-transform:uppercase;letter-spacing:.14em;font-size:.72rem;font-weight:700;
  color:var(--green-700);margin-bottom:.2rem;
}
.hbd-title{
  font-family:var(--font-head);font-weight:700;color:var(--forest);margin:0;
  font-size:clamp(1.65rem,2.6vw,2rem);line-height:1.15;letter-spacing:-.02em;
}
.hbd-datechip{
  display:inline-flex;align-items:center;gap:.45rem;margin-top:.55rem;
  padding:.32rem .75rem;border-radius:999px;background:#fff;border:1px solid var(--line);
  color:var(--ink);font-size:.84rem;font-weight:600;box-shadow:var(--shadow-sm);
}
.hbd-datechip svg{color:var(--gold-deep);}
.hbd-datechip span{color:var(--muted);font-weight:500;}
.hbd-pagehead{margin:.15rem 0 1.15rem;}
.hbd-pagehead__sub{color:var(--muted);font-size:.95rem;line-height:1.6;margin-top:.45rem;max-width:90ch;}

/* ---------- KPI cards ---------- */
.hbd-kpi-wrap{container-type:inline-size;width:100%;margin:1rem 0 .35rem;}
.hbd-kpi-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;}
@container (min-width: 900px){.hbd-kpi-grid{grid-template-columns:repeat(6,minmax(0,1fr));}}
@container (max-width: 480px){.hbd-kpi-grid{grid-template-columns:repeat(2,minmax(0,1fr));}}
.hbd-kpi{
  position:relative;overflow:hidden;display:flex;flex-direction:column;gap:.55rem;
  min-height:142px;padding:1rem 1rem .9rem;background:#fff;border:1px solid var(--line);
  border-radius:var(--radius);box-shadow:var(--shadow-sm);
  transition:transform .18s ease,box-shadow .18s ease;
}
.hbd-kpi::before{
  content:"";position:absolute;left:0;right:0;top:0;height:4px;background:var(--accent);
}
.hbd-kpi:hover{transform:translateY(-3px);box-shadow:var(--shadow-md);}
.hbd-kpi__top{display:flex;align-items:center;gap:.6rem;min-height:2.3rem;}
.hbd-kpi__icon{
  flex:none;width:36px;height:36px;border-radius:11px;display:grid;place-items:center;
  background:var(--tint);color:var(--accent);
}
.hbd-kpi__label{font-size:.78rem;font-weight:600;color:var(--muted);line-height:1.25;letter-spacing:.01em;}
.hbd-kpi__value{
  font-family:var(--font-head);font-weight:700;color:var(--forest);line-height:1.1;
  font-size:clamp(1.3rem,2.35cqi,1.85rem);overflow-wrap:anywhere;letter-spacing:-.02em;
}
.hbd-kpi__foot{margin-top:auto;font-size:.74rem;color:var(--muted);min-height:1.5rem;display:flex;align-items:center;flex-wrap:wrap;gap:.2rem .4rem;}
.hbd-vs{font-size:.7rem;color:var(--muted);font-weight:500;}
.hbd-delta{
  display:inline-flex;align-items:center;gap:.3rem;padding:.2rem .5rem;border-radius:999px;
  font-size:.72rem;font-weight:650;line-height:1.2;white-space:nowrap;
}
.hbd-delta--up{background:var(--ok-bg,#E3F3EA);color:#1F7A4D;}
.hbd-delta--down{background:#FBE4E2;color:#B3261E;}
.hbd-delta--flat{background:#EEF1EF;color:#5E6B64;}
.hbd-kpi--stat{min-height:118px;}
.hbd-kpi--stat .hbd-kpi__value{font-size:clamp(1.4rem,2.4cqi,1.8rem);}

/* ---------- Seva readiness ---------- */
.hbd-status-grid{display:grid;grid-template-columns:1fr;gap:8px;margin:.7rem 0 1rem;}
.hbd-status{
  border-radius:14px;padding:.65rem .85rem;display:flex;flex-direction:row-reverse;
  align-items:center;justify-content:space-between;gap:.6rem;
  border:1px solid rgba(0,0,0,.04);
}
.hbd-status__count{font-family:var(--font-head);font-weight:700;font-size:1.6rem;line-height:1.1;}
.hbd-status__label{font-size:.76rem;font-weight:650;display:flex;align-items:center;gap:.4rem;line-height:1.25;}
.hbd-dot{width:9px;height:9px;border-radius:50%;display:inline-block;flex:none;}
.hbd-lowlist{display:flex;flex-direction:column;gap:.55rem;}
.hbd-lowlist__title{font-size:.72rem;font-weight:700;color:var(--muted);text-transform:uppercase;letter-spacing:.1em;}
.hbd-low{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:.15rem .6rem;align-items:center;}
.hbd-low__name{font-size:.86rem;font-weight:600;color:var(--ink);overflow:hidden;text-overflow:ellipsis;white-space:nowrap;}
.hbd-low__name small{color:var(--muted);font-weight:500;}
.hbd-low__qty{font-family:var(--font-head);font-weight:700;font-size:.9rem;color:var(--forest);}
.hbd-low__bar{grid-column:1 / -1;height:6px;border-radius:6px;background:var(--track);overflow:hidden;}
.hbd-low__bar i{display:block;height:100%;border-radius:6px;}
.hbd-empty{color:var(--muted);font-size:.86rem;padding:.4rem 0;}

/* ---------- Target progress ---------- */
.hbd-target{display:flex;align-items:center;gap:2rem;flex-wrap:wrap;margin-top:.9rem;}
.hbd-target__body{flex:1 1 320px;min-width:0;}
.hbd-donut{
  --p:0;position:relative;flex:none;width:168px;height:168px;border-radius:50%;
  display:grid;place-items:center;margin:0 auto;
  background:conic-gradient(from 0deg,#2C805A 0%,var(--gold) calc(var(--p)*1%),var(--track) 0);
}
.hbd-donut::before{
  content:"";position:absolute;inset:16px;border-radius:50%;background:#fff;
  box-shadow:inset 0 0 0 1px var(--line);
}
.hbd-donut__label{position:relative;text-align:center;line-height:1.1;}
.hbd-donut__pct{font-family:var(--font-head);font-weight:700;font-size:1.9rem;color:var(--forest);}
.hbd-donut__cap{font-size:.7rem;color:var(--muted);font-weight:600;letter-spacing:.06em;text-transform:uppercase;margin-top:.2rem;}
.hbd-stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:1rem 1.5rem;}
.hbd-stat__label{font-size:.72rem;font-weight:700;color:var(--muted);text-transform:uppercase;letter-spacing:.08em;}
.hbd-stat__value{font-family:var(--font-head);font-weight:700;font-size:1.5rem;color:var(--forest);line-height:1.25;}
.hbd-period{
  display:inline-flex;align-items:center;gap:.4rem;padding:.3rem .7rem;border-radius:999px;
  background:#FBF5E3;border:1px solid rgba(214,173,88,.55);color:#6B5320;font-size:.78rem;font-weight:600;
  margin:0 0 1rem;
}
.hbd-bar{height:12px;border-radius:12px;background:var(--track);overflow:hidden;margin-top:1.2rem;}
.hbd-bar i{display:block;height:100%;border-radius:12px;background:linear-gradient(90deg,#2C805A,var(--gold));}
.hbd-bar__scale{display:flex;justify-content:space-between;font-size:.72rem;color:var(--muted);margin-top:.35rem;}

/* ---------- Leaderboard ---------- */
.hbd-lb{display:flex;flex-direction:column;gap:8px;container-type:inline-size;margin-top:.7rem;}
.hbd-lb__head,.hbd-lb__row{
  display:grid;gap:.9rem;align-items:center;
  grid-template-columns:minmax(190px,1.9fr) repeat(4,minmax(96px,.9fr)) minmax(150px,1.3fr);
}
.hbd-lb__head{font-size:.68rem;text-transform:uppercase;letter-spacing:.08em;color:var(--muted);font-weight:700;padding:0 .9rem;}
.hbd-lb__row{padding:.7rem .9rem;border:1px solid var(--line);border-radius:14px;background:#fff;transition:border-color .15s ease,box-shadow .15s ease;}
.hbd-lb__row:hover{border-color:var(--gold);box-shadow:var(--shadow-sm);}
.hbd-lb__who{display:flex;align-items:center;gap:.7rem;min-width:0;}
.hbd-lb__who>div{min-width:0;}
.hbd-lb__name{font-weight:650;color:var(--forest);overflow:hidden;text-overflow:ellipsis;white-space:nowrap;}
.hbd-lb__sub{font-size:.72rem;color:var(--muted);}
.hbd-rank{flex:none;width:34px;height:34px;border-radius:50%;display:grid;place-items:center;font-family:var(--font-head);font-weight:700;font-size:.9rem;background:#EEF3EF;color:var(--forest);}
.hbd-rank--1{background:linear-gradient(135deg,#F6DE9B,#D6AD58);color:#5A4210;}
.hbd-rank--2{background:linear-gradient(135deg,#EEF1F0,#C9D1CC);color:#3C4A43;}
.hbd-rank--3{background:linear-gradient(135deg,#F1D3B5,#CC8F57);color:#5C3515;}
.hbd-num{font-family:var(--font-head);font-weight:600;text-align:right;color:var(--ink);font-variant-numeric:tabular-nums;}
.hbd-num small{display:none;}
.hbd-lb__pct{font-family:var(--font-head);font-weight:650;font-size:.86rem;color:var(--forest);margin-bottom:.25rem;}
.hbd-lb__pct small{font-family:var(--font-body);font-weight:500;color:var(--muted);font-size:.7rem;}
.hbd-bar--sm{height:7px;margin-top:0;}
.hbd-bar--done i{background:linear-gradient(90deg,#1F7A4D,#2C805A);}
@container (max-width:760px){
  .hbd-lb__head{display:none;}
  .hbd-lb__row{grid-template-columns:repeat(2,minmax(0,1fr));gap:.6rem 1rem;}
  .hbd-lb__who,.hbd-lb__target{grid-column:1 / -1;}
  .hbd-lb__name{white-space:normal;overflow-wrap:anywhere;}
  .hbd-num{text-align:left;}
  .hbd-num small{display:block;font-family:var(--font-body);font-weight:600;font-size:.66rem;color:var(--muted);text-transform:uppercase;letter-spacing:.06em;}
}

/* ---------- Daily report ---------- */
@media (min-width: 769px){
  /* Streamlit's image wrapper otherwise stays narrow and left-aligned. */
  .st-key-card_report [data-testid="stFullScreenFrame"] > div:has(> [data-testid="stImage"]){
    width:100% !important;
  }
  .st-key-card_report [data-testid="stImage"]{
    width:100%;max-width:320px;margin-left:auto;margin-right:auto;
  }
}
.hbd-rt-wrap{overflow-x:auto;border:1px solid var(--line);border-radius:14px;}
.hbd-rt{width:100%;border-collapse:collapse;font-size:.88rem;min-width:560px;}
.hbd-rt th{background:var(--forest);color:#fff;font-weight:650;font-size:.7rem;text-transform:uppercase;letter-spacing:.07em;padding:.7rem .8rem;text-align:left;white-space:nowrap;}
.hbd-rt th.hbd-num{text-align:right;}
.hbd-rt td{padding:.6rem .8rem;border-top:1px solid var(--line);color:var(--ink);}
.hbd-rt tbody tr:nth-child(even){background:#FAFBF8;}
.hbd-rt tbody td:first-child{font-weight:600;white-space:nowrap;}
.hbd-rt .hbd-dot{margin-right:.5rem;}
.hbd-rt__sep{border-left:1px dashed var(--line);}
.hbd-rt__share{min-width:130px;}
.hbd-rt__sharebox{display:flex;align-items:center;gap:.5rem;}
.hbd-rt__sharebox .hbd-low__bar{flex:1;}
.hbd-rt__sharebox span{font-size:.74rem;color:var(--muted);width:2.4rem;text-align:right;}
[class*="st-key-card_"] [data-testid="stDownloadButton"]{margin:1rem 0 .4rem;}
[class*="st-key-card_"] h5{margin:1.1rem 0 .5rem !important;font-size:.95rem !important;color:var(--forest) !important;}
.hbd-rt tfoot td{background:#FBF5E3;font-weight:700;color:var(--forest);border-top:2px solid rgba(214,173,88,.6);font-family:var(--font-head);}
.hbd-kpi-grid--4{grid-template-columns:repeat(2,minmax(0,1fr));}
@container (min-width: 640px){.hbd-kpi-grid--4{grid-template-columns:repeat(4,minmax(0,1fr));}}
.hbd-kpi-stack{display:flex;flex-direction:column;gap:12px;}
.hbd-kpi-stack .hbd-kpi{min-height:108px;}

.hbd-legend{display:flex;align-items:center;gap:.45rem;color:var(--muted);font-size:.8rem;margin:.1rem 0 .15rem .8rem;}
.hbd-legend .hbd-dot{width:10px;height:10px;border-radius:3px;}
[data-testid="stVegaLiteChart"]{border:0 !important;box-shadow:none !important;padding:0 !important;background:transparent !important;}

/* ---------- Section label ---------- */
.hbd-section{display:flex;align-items:baseline;justify-content:space-between;gap:1rem;margin:.35rem 0 .1rem;}
.hbd-section__title{font-family:var(--font-head);font-weight:650;font-size:1.2rem;color:var(--forest);}
.hbd-section__note{color:var(--muted);font-size:.82rem;}

/* ---------- Native widgets ---------- */
[data-testid="stExpander"]{
  border:1px solid var(--line) !important;border-radius:var(--radius) !important;
  background:#fff !important;box-shadow:var(--shadow-sm);overflow:hidden;
}
[data-testid="stExpander"] summary{padding:.8rem 1.1rem !important;}
[data-testid="stExpander"] summary p{font-weight:650;color:var(--forest);font-family:var(--font-head);}
[data-testid="stDataFrame"],[data-testid="stTable"]{
  border:1px solid var(--line);border-radius:14px;overflow:hidden;background:#fff;
}
[data-baseweb="input"],[data-baseweb="base-input"],[data-baseweb="select"] > div,
[data-testid="stDateInput"] [data-baseweb="input"]{
  background:#fff !important;border-radius:11px !important;
  border:1px solid #D4DDD6 !important;box-shadow:none !important;
}
[data-baseweb="input"]:focus-within,[data-baseweb="select"] > div:focus-within{
  border-color:var(--gold) !important;box-shadow:0 0 0 3px rgba(214,173,88,.22) !important;
}
[data-testid^="stBaseButton-"]:focus-visible,a:focus-visible,input:focus-visible{
  outline:3px solid var(--gold) !important;outline-offset:2px;
}
.stApp [data-testid="stMain"] [data-testid="stBaseButton-secondary"],
.stApp [data-testid="stMain"] [data-testid="stBaseButton-secondaryFormSubmit"],
.stApp [data-testid="stMain"] [data-testid="stDownloadButton"] button{
  border-radius:11px;border:1px solid #CFD9D1;background:#fff;color:var(--forest);
  font-weight:600;min-height:2.6rem;transition:all .15s ease;
}
.stApp [data-testid="stMain"] [data-testid="stBaseButton-secondary"]:hover,
.stApp [data-testid="stMain"] [data-testid="stDownloadButton"] button:hover{
  border-color:var(--gold);color:var(--forest);background:#FFFBF0;
}
.stApp [data-testid="stMain"] [data-testid^="stBaseButton-primary"]{
  border-radius:11px;border:0;color:#fff;font-weight:650;min-height:2.6rem;
  background:linear-gradient(135deg,var(--deep),var(--forest));box-shadow:0 6px 16px rgba(22,75,56,.25);
}
.stApp [data-testid="stMain"] [data-testid^="stBaseButton-primary"]:hover{filter:brightness(1.08);}
[data-testid="stTabs"] [role="tablist"]{gap:.3rem;border-bottom:1px solid var(--line);}
[data-testid="stTabs"] [role="tab"]{font-weight:650;color:var(--muted);padding:.65rem .95rem;}
[data-testid="stTabs"] [role="tab"][aria-selected="true"]{color:var(--forest);}
[data-testid="stAlert"]{border-radius:14px;border:1px solid rgba(22,75,56,.10);}
[data-testid="stCheckbox"] label[data-selected="true"] > div:first-of-type{
  background-color:var(--deep) !important;border-color:var(--deep) !important;
}
[data-testid="stImage"] img{border-radius:14px;}
.page-eyebrow{text-transform:uppercase;letter-spacing:.14em;font-size:.72rem;font-weight:700;color:var(--green-700);margin-bottom:.2rem;}
.page-title{
  font-family:var(--font-head);font-weight:700;color:var(--forest);margin:0 0 .4rem;
  font-size:clamp(1.65rem,2.6vw,2rem);line-height:1.15;letter-spacing:-.02em;overflow-wrap:anywhere;
}
.page-subtitle{
  color:var(--deep);font-size:.98rem;line-height:1.6;background:#fff;border:1px solid var(--line);
  border-left:4px solid var(--gold);border-radius:14px;padding:.8rem 1rem;margin:0 0 1.25rem;
  box-shadow:var(--shadow-sm);overflow-wrap:anywhere;
}

/* ---------- Motion & responsiveness ---------- */
@media (prefers-reduced-motion: reduce){
  .hbd-kpi,.hbd-kpi:hover,[data-testid="stSidebar"] [data-testid^="stBaseButton-"]{transition:none;transform:none;}
}
@media (max-width: 1000px){
  .st-key-hero [data-testid="stHorizontalBlock"],
  .st-key-dash_header [data-testid="stHorizontalBlock"],
  .st-key-dash_pair [data-testid="stHorizontalBlock"],
  [class*="st-key-card_"] [data-testid="stHorizontalBlock"]{flex-wrap:wrap !important;}
  .st-key-hero [data-testid="stColumn"],
  .st-key-dash_header [data-testid="stColumn"],
  .st-key-dash_pair [data-testid="stColumn"],
  [class*="st-key-card_"] [data-testid="stColumn"]{
    flex:1 1 min(100%,300px) !important;min-width:min(100%,300px) !important;width:auto !important;
  }
  .st-key-hero [data-testid="stColumn"]:has([data-testid="stImage"]){flex:1 1 100% !important;}
  .st-key-dash_header [data-testid="stColumn"]:not(:first-child){
    flex:1 1 min(100%,170px) !important;min-width:min(100%,170px) !important;
  }
}
@media (max-width: 900px){
  .st-key-hero{padding:1.1rem;}
  [data-testid="stMainBlockContainer"]{padding-top:1rem;}
}
@media (max-width: 640px){
  .hbd-quote{padding-left:2.1rem;}
  .hbd-status-grid{grid-template-columns:1fr;}
  .hbd-donut{width:140px;height:140px;}
  [class*="st-key-card_"]{padding:1rem;}
}
"""


def build_css():
    """Return the stylesheet as a single-line <style> block for st.markdown.

    Markdown would otherwise interpret blank lines, indentation and ``*`` in a
    multi-line block, so comments and whitespace are collapsed.
    """
    css = re.sub(r"/\*.*?\*/", "", STATIC_CSS, flags=re.DOTALL)
    css = re.sub(r"\s+", " ", css).strip()
    return f"<style>{FONT_IMPORT}{_root_tokens()}{css}</style>"
