"""
NovaTech AI — AI-Powered Branding Platform
CRS AI Capstone 2025-26 | Scenario 1
"""
import streamlit as st
import base64, os

st.set_page_config(
    page_title="NovaTech AI",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="collapsed",
)

from utils.session import init_session
from utils.gemini  import call_gemini_json, call_gemini
init_session()

# ── Load logo ──────────────────────────────────────────────────────────────────
def _load_logo():
    p = os.path.join(os.path.dirname(__file__), "assets", "novatech-logo.svg")
    if not os.path.exists(p):
        return "", ""
    with open(p) as f:
        raw = f.read()
    white = (raw
        .replace('fill="#1A1A1A"', 'fill="#F5F2EB"')
        .replace("fill='#1A1A1A'", "fill='#F5F2EB'")
        .replace('fill="#F9F9F7"/>', 'fill="#09090700"/>')
        .replace('rect width="400" height="400" fill="#F9F9F7"',
                 'rect width="400" height="400" fill="none"'))
    b64 = base64.b64encode(white.encode()).decode()
    return f'data:image/svg+xml;base64,{b64}', b64

LOGO_URI, LOGO_B64 = _load_logo()
L36 = f'<img src="{LOGO_URI}" width="34" height="34" style="display:block;flex-shrink:0">' if LOGO_URI else ""
L20 = f'<img src="{LOGO_URI}" width="20" height="20" style="display:block;flex-shrink:0">' if LOGO_URI else ""
L_BIG = f'<img src="{LOGO_URI}" style="width:480px;height:480px;opacity:0.04;display:block;pointer-events:none">' if LOGO_URI else ""

# ═══════════════════════════════════════════════════════════════════════════════
# CSS — targets Streamlit's actual DOM, fixed sizes, no vw/clamp
# ═══════════════════════════════════════════════════════════════════════════════
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,300;0,400;1,300;1,400&family=DM+Sans:wght@300;400;500&family=DM+Mono:wght@300;400&display=swap');

:root {
  --bg:    #09090700;
  --bg2:   #0e0e0c;
  --bg3:   #141412;
  --e1:    #1e1e1b;
  --e2:    #282825;
  --e3:    #333330;
  --wh:    #F5F2EB;
  --wh2:   #C0BDB5;
  --dim:   #6A6A62;
  --faint: #333330;
  --gold:  #C8A94A;
  --serif: 'Playfair Display', Georgia, serif;
  --sans:  'DM Sans', system-ui, sans-serif;
  --mono:  'DM Mono', 'Courier New', monospace;
}

/* ── Nuke all Streamlit chrome ─────────────────────────────────── */
#MainMenu, footer, header,
[data-testid="stHeader"],
[data-testid="stDecoration"],
[data-testid="stToolbar"],
[data-testid="stSidebar"],
[data-testid="stStatusWidget"] { display: none !important; }

/* ── Full page black — target every wrapper Streamlit uses ──────── */
html, body { background: var(--bg) !important; }

[data-testid="stApp"],
[data-testid="stAppViewContainer"],
[data-testid="stAppViewBlockContainer"],
[data-testid="stMain"],
[data-testid="stMainBlockContainer"],
.main, section.main,
[data-testid="block-container"],
.block-container {
  background: var(--bg) !important;
  color: var(--wh) !important;
  font-family: var(--sans) !important;
  padding: 0 !important;
  max-width: 100% !important;
  width: 100% !important;
}

/* Remove ALL default Streamlit spacing */
[data-testid="stVerticalBlock"] > [data-testid="stVerticalBlockBorderWrapper"],
[data-testid="stVerticalBlock"] > div { gap: 0 !important; }
[data-testid="stVerticalBlockBorderWrapper"] { padding: 0 !important; }
div[data-testid="stMarkdownContainer"] > p { margin: 0 !important; }

/* ── Buttons ────────────────────────────────────────────────────── */
[data-testid="stButton"] > button {
  background: transparent !important; color: var(--dim) !important;
  border: 1px solid var(--e2) !important; border-radius: 2px !important;
  font-family: var(--mono) !important; font-size: 0.62rem !important;
  letter-spacing: 0.08em !important; text-transform: uppercase !important;
  padding: 0.5rem 0.9rem !important; transition: all 0.15s !important;
}
[data-testid="stButton"] > button:hover {
  border-color: var(--wh2) !important; color: var(--wh) !important;
  background: rgba(245,242,235,0.03) !important;
}
[data-testid="stButton"] > button[kind="primary"] {
  background: var(--wh) !important; color: var(--bg) !important;
  border-color: var(--wh) !important; font-weight: 500 !important;
}
[data-testid="stButton"] > button[kind="primary"]:hover { background: var(--wh2) !important; }

/* ── Download ───────────────────────────────────────────────────── */
[data-testid="stDownloadButton"] > button {
  background: transparent !important; color: var(--gold) !important;
  border: 1px solid rgba(200,169,74,0.3) !important; border-radius: 2px !important;
  font-family: var(--mono) !important; font-size: 0.62rem !important;
  letter-spacing: 0.08em !important; text-transform: uppercase !important;
}
[data-testid="stDownloadButton"] > button:hover {
  background: rgba(200,169,74,0.06) !important; border-color: var(--gold) !important;
}

/* ── Inputs ─────────────────────────────────────────────────────── */
[data-testid="stTextInput"] input,
[data-testid="stTextArea"] textarea {
  background: var(--bg2) !important; border: 1px solid var(--e2) !important;
  border-radius: 2px !important; color: var(--wh) !important;
  font-family: var(--sans) !important; font-size: 0.88rem !important; font-weight: 300 !important;
}
[data-testid="stTextInput"] input:focus,
[data-testid="stTextArea"] textarea:focus {
  border-color: var(--wh2) !important; box-shadow: none !important; outline: none !important;
}
[data-testid="stTextInput"] label, [data-testid="stTextArea"] label,
[data-testid="stSelectbox"] label, [data-testid="stSlider"] label,
[data-testid="stMultiSelect"] label {
  color: var(--dim) !important; font-family: var(--mono) !important;
  font-size: 0.56rem !important; letter-spacing: 0.12em !important; text-transform: uppercase !important;
}
[data-testid="stSelectbox"] > div > div {
  background: var(--bg2) !important; border: 1px solid var(--e2) !important;
  border-radius: 2px !important; color: var(--wh) !important;
}
[data-testid="stMultiSelect"] > div > div {
  background: var(--bg2) !important; border: 1px solid var(--e2) !important; border-radius: 2px !important;
}
[data-testid="stMultiSelect"] span[data-baseweb="tag"] {
  background: var(--bg3) !important; color: var(--gold) !important;
  border: 1px solid var(--e2) !important; font-family: var(--mono) !important;
  font-size: 0.62rem !important; border-radius: 2px !important;
}

/* ── Slider ─────────────────────────────────────────────────────── */
[data-testid="stSlider"] > div > div > div { background: var(--e2) !important; }
[data-testid="stSlider"] > div > div > div > div { background: var(--wh) !important; }

/* ── Metrics ────────────────────────────────────────────────────── */
[data-testid="stMetric"] {
  background: var(--bg2) !important; border: 1px solid var(--e1) !important;
  border-radius: 2px !important; padding: 1.4rem 1.6rem !important;
}
[data-testid="stMetricLabel"] {
  color: var(--dim) !important; font-family: var(--mono) !important;
  font-size: 0.56rem !important; letter-spacing: 0.12em !important; text-transform: uppercase !important;
}
[data-testid="stMetricValue"] {
  color: var(--wh) !important; font-family: var(--serif) !important;
  font-size: 1.9rem !important; font-weight: 300 !important;
}
[data-testid="stMetricDelta"] { color: var(--dim) !important; font-size: 0.66rem !important; }

/* ── Dataframe ──────────────────────────────────────────────────── */
[data-testid="stDataFrame"] {
  border: 1px solid var(--e1) !important; border-radius: 2px !important; overflow: hidden !important;
}

/* ── Alerts ─────────────────────────────────────────────────────── */
[data-testid="stAlert"] {
  background: var(--bg2) !important; border-left: 2px solid var(--e2) !important;
  color: var(--dim) !important; font-size: 0.82rem !important; border-radius: 0 !important;
}
[data-testid="stSuccess"] { border-left-color: #4a7c5a !important; }
[data-testid="stWarning"]  { border-left-color: var(--gold) !important; }

/* ── Code ───────────────────────────────────────────────────────── */
pre, [data-testid="stCode"] {
  background: #060605 !important; border: 1px solid var(--e1) !important;
  border-radius: 2px !important; font-family: var(--mono) !important; font-size: 0.74rem !important;
}
code { color: var(--gold) !important; }

/* ── Expander ───────────────────────────────────────────────────── */
[data-testid="stExpander"] {
  background: transparent !important; border: 1px solid var(--e1) !important; border-radius: 0 !important;
}
[data-testid="stExpander"] summary {
  font-family: var(--mono) !important; font-size: 0.6rem !important;
  letter-spacing: 0.1em !important; text-transform: uppercase !important; color: var(--dim) !important;
}

/* ── Divider ────────────────────────────────────────────────────── */
hr { border: none !important; border-top: 1px solid var(--e1) !important; margin: 0 !important; }

/* ── Streamlit headings override ────────────────────────────────── */
h1, h2, h3, h4 {
  font-family: var(--serif) !important; font-weight: 300 !important; color: var(--wh) !important;
}
p { color: var(--wh2) !important; font-weight: 300 !important; line-height: 1.7 !important; }

/* ── Form ───────────────────────────────────────────────────────── */
[data-testid="stForm"] {
  background: var(--bg2) !important; border: 1px solid var(--e1) !important;
  border-radius: 2px !important; padding: 1.8rem !important;
}
[data-testid="stFormSubmitButton"] > button {
  background: var(--wh) !important; color: #09090700 !important; border: none !important;
  font-family: var(--mono) !important; font-size: 0.62rem !important;
  letter-spacing: 0.1em !important; text-transform: uppercase !important;
  padding: 0.7rem 2rem !important; border-radius: 2px !important; width: 100% !important;
}
[data-testid="stFormSubmitButton"] > button:hover { background: var(--wh2) !important; }

/* ── Chat ───────────────────────────────────────────────────────── */
[data-testid="stChatMessage"] {
  background: var(--bg2) !important; border: 1px solid var(--e1) !important; border-radius: 2px !important;
}
[data-testid="stChatInput"] textarea {
  background: var(--bg2) !important; border: 1px solid var(--e2) !important;
  color: var(--wh) !important; border-radius: 2px !important;
}
[data-testid="stImage"] img { border-radius: 2px !important; }

/* ── Pyplot background ──────────────────────────────────────────── */
[data-testid="stPyplot"] { background: transparent !important; }
[data-testid="stPyplot"] > div { background: transparent !important; }
</style>
""", unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════════
# NAV — rendered as plain HTML (Streamlit ignores position:sticky on inner HTML)
# We inject it via st.markdown at the very top so it stays fixed visually
# ═══════════════════════════════════════════════════════════════════════════════
company_name = st.session_state.get("company") or "NovaTech"

st.markdown(f"""
<style>
.nt-nav {{
  position: fixed !important;
  top: 0 !important;
  left: 0 !important;
  right: 0 !important;
  z-index: 99999 !important;
  height: 58px !important;
  background: rgba(9,9,7,0.97) !important;
  backdrop-filter: blur(24px) !important;
  -webkit-backdrop-filter: blur(24px) !important;
  border-bottom: 1px solid #1e1e1b !important;
  display: flex !important;
  align-items: center !important;
  justify-content: space-between !important;
  padding: 0 40px !important;
  box-sizing: border-box !important;
}}
.nt-nav a {{ text-decoration: none !important; }}
.nt-nav-logo {{
  display: flex; align-items: center; gap: 10px;
}}
.nt-nav-links {{
  display: flex; align-items: center; gap: 28px;
}}
.nt-nav-link {{
  font-family: 'DM Mono', monospace !important;
  font-size: 0.56rem !important; letter-spacing: 0.12em !important;
  color: #6A6A62 !important; text-transform: uppercase !important;
  transition: color 0.15s !important;
}}
.nt-nav-link:hover {{ color: #F5F2EB !important; }}
.nt-nav-cta {{
  font-family: 'DM Mono', monospace !important;
  font-size: 0.56rem !important; letter-spacing: 0.12em !important;
  color: #F5F2EB !important; text-transform: uppercase !important;
  border: 1px solid #282825 !important; padding: 0.38rem 0.9rem !important;
  border-radius: 2px !important;
}}
.nt-spacer {{ height: 58px; }}
</style>
<div class="nt-nav">
  <a href="#" class="nt-nav-logo">
    {L36}
    <span style="font-family:'DM Mono',monospace;font-size:0.6rem;letter-spacing:0.2em;color:#F5F2EB;text-transform:uppercase">{company_name}</span>
  </a>
  <div class="nt-nav-links">
    <a href="#configure"  class="nt-nav-link">Configure</a>
    <a href="#logo"       class="nt-nav-link">Logo &amp; Font</a>
    <a href="#slogans"    class="nt-nav-link">Slogans</a>
    <a href="#colour"     class="nt-nav-link">Colour</a>
    <a href="#campaign"   class="nt-nav-link">Campaign</a>
    <a href="#kit"        class="nt-nav-cta">Brand Kit ↓</a>
  </div>
</div>
<div class="nt-spacer"></div>
""", unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════════
# HERO
# ═══════════════════════════════════════════════════════════════════════════════
st.markdown(f"""
<div id="hero" style="
  position: relative;
  background: #09090700;
  padding: 120px 52px 100px;
  overflow: hidden;
  border-bottom: 1px solid #1e1e1b;
">
  <!-- Gold ambient glow -->
  <div style="
    position:absolute; top:-200px; right:-100px;
    width:700px; height:700px; border-radius:50%;
    background:radial-gradient(circle, rgba(200,169,74,0.07) 0%, transparent 65%);
    pointer-events:none;
  "></div>
  <!-- Bottom-left soft glow -->
  <div style="
    position:absolute; bottom:-150px; left:-150px;
    width:500px; height:500px; border-radius:50%;
    background:radial-gradient(circle, rgba(245,242,235,0.025) 0%, transparent 65%);
    pointer-events:none;
  "></div>
  <!-- Grain noise SVG -->
  <svg style="position:absolute;inset:0;width:100%;height:100%;opacity:0.025;pointer-events:none" xmlns='http://www.w3.org/2000/svg'>
    <filter id='g'><feTurbulence type='fractalNoise' baseFrequency='0.8' numOctaves='4' stitchTiles='stitch'/>
    <feColorMatrix type='saturate' values='0'/></filter>
    <rect width='100%' height='100%' filter='url(#g)'/>
  </svg>
  <!-- Logo watermark -->
  <div style="position:absolute;top:50%;left:55%;transform:translate(-50%,-50%);pointer-events:none;z-index:0">
    {L_BIG}
  </div>
  <!-- Content -->
  <div style="position:relative;z-index:1;max-width:1000px">
    <div style="
      font-family:'DM Mono',monospace; font-size:0.56rem;
      letter-spacing:0.2em; color:#3A3A36; text-transform:uppercase; margin-bottom:32px;
    ">✦ &nbsp; CRS AI Capstone 2025–26 · Scenario 1</div>

    <div style="
      font-family:'Playfair Display',Georgia,serif;
      font-size:88px; font-weight:300;
      color:#F5F2EB; line-height:0.92; letter-spacing:-0.03em;
      margin-bottom:48px;
    ">Build your<br>brand with<br><em style='color:#C8A94A'>intelligence.</em></div>

    <div style="display:flex;align-items:center;gap:64px;flex-wrap:wrap">
      <p style="
        font-size:0.9rem; font-weight:300; color:#6A6A62;
        max-width:380px; line-height:1.75; margin:0;
        font-family:'DM Sans',sans-serif;
      ">CNN · KNN · KMeans · Random Forest · Gemini API.<br>From identity to launch, in one platform.</p>

      <div style="display:flex;gap:48px">
        <div>
          <div style="font-family:'Playfair Display',serif;font-size:3rem;font-weight:300;color:#F5F2EB;line-height:1">9+</div>
          <div style="font-family:'DM Mono',monospace;font-size:0.48rem;letter-spacing:0.14em;color:#333330;text-transform:uppercase;margin-top:4px">AI Models</div>
        </div>
        <div>
          <div style="font-family:'Playfair Display',serif;font-size:3rem;font-weight:300;color:#F5F2EB;line-height:1">5</div>
          <div style="font-family:'DM Mono',monospace;font-size:0.48rem;letter-spacing:0.14em;color:#333330;text-transform:uppercase;margin-top:4px">Datasets</div>
        </div>
        <div>
          <div style="font-family:'Playfair Display',serif;font-size:3rem;font-weight:300;color:#F5F2EB;line-height:1">10+</div>
          <div style="font-family:'DM Mono',monospace;font-size:0.48rem;letter-spacing:0.14em;color:#333330;text-transform:uppercase;margin-top:4px">Languages</div>
        </div>
      </div>
    </div>
  </div>
</div>
""", unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════════
# PLATFORM STRIP
# ═══════════════════════════════════════════════════════════════════════════════
st.markdown("""
<div style="background:#0e0e0c;border-bottom:1px solid #1e1e1b">
  <div style="display:grid;grid-template-columns:repeat(5,1fr)">
    <div style="padding:28px 24px;border-right:1px solid #1e1e1b">
      <div style="font-family:'DM Mono',monospace;font-size:0.46rem;letter-spacing:0.12em;color:#282825;text-transform:uppercase;margin-bottom:6px">Week 02–03</div>
      <div style="font-family:'Playfair Display',serif;font-size:0.92rem;font-weight:300;color:#F5F2EB;margin-bottom:4px">Logo &amp; Typography</div>
      <div style="font-family:'DM Sans',sans-serif;font-size:0.71rem;color:#282825;font-weight:300">CNN · KNN font engine</div>
    </div>
    <div style="padding:28px 24px;border-right:1px solid #1e1e1b">
      <div style="font-family:'DM Mono',monospace;font-size:0.46rem;letter-spacing:0.12em;color:#282825;text-transform:uppercase;margin-bottom:6px">Week 04</div>
      <div style="font-family:'Playfair Display',serif;font-size:0.92rem;font-weight:300;color:#F5F2EB;margin-bottom:4px">Slogans &amp; Copy</div>
      <div style="font-family:'DM Sans',sans-serif;font-size:0.71rem;color:#282825;font-weight:300">Gemini API · NLTK</div>
    </div>
    <div style="padding:28px 24px;border-right:1px solid #1e1e1b">
      <div style="font-family:'DM Mono',monospace;font-size:0.46rem;letter-spacing:0.12em;color:#282825;text-transform:uppercase;margin-bottom:6px">Week 05–06</div>
      <div style="font-family:'Playfair Display',serif;font-size:0.92rem;font-weight:300;color:#F5F2EB;margin-bottom:4px">Colour &amp; Animation</div>
      <div style="font-family:'DM Sans',sans-serif;font-size:0.71rem;color:#282825;font-weight:300">KMeans · GIF export</div>
    </div>
    <div style="padding:28px 24px;border-right:1px solid #1e1e1b">
      <div style="font-family:'DM Mono',monospace;font-size:0.46rem;letter-spacing:0.12em;color:#282825;text-transform:uppercase;margin-bottom:6px">Week 07–08</div>
      <div style="font-family:'Playfair Display',serif;font-size:0.92rem;font-weight:300;color:#F5F2EB;margin-bottom:4px">Campaign &amp; Global</div>
      <div style="font-family:'DM Sans',sans-serif;font-size:0.71rem;color:#282825;font-weight:300">Random Forest · 10+ langs</div>
    </div>
    <div style="padding:28px 24px">
      <div style="font-family:'DM Mono',monospace;font-size:0.46rem;letter-spacing:0.12em;color:#282825;text-transform:uppercase;margin-bottom:6px">Week 10</div>
      <div style="font-family:'Playfair Display',serif;font-size:0.92rem;font-weight:300;color:#F5F2EB;margin-bottom:4px">Brand Kit</div>
      <div style="font-family:'DM Sans',sans-serif;font-size:0.71rem;color:#282825;font-weight:300">ZIP · Cloud deploy</div>
    </div>
  </div>
</div>
""", unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════════════════
# HELPERS
# ═══════════════════════════════════════════════════════════════════════════════
def sec(anchor, step, headline, sub="", bg="#09090700"):
    st.markdown(f"""
<div id="{anchor}" style="background:{bg};border-top:1px solid #1e1e1b;padding:80px 52px 56px">
  <div style="font-family:'DM Mono',monospace;font-size:0.5rem;letter-spacing:0.18em;
    color:#282825;text-transform:uppercase;margin-bottom:14px">{step}</div>
  <div style="font-family:'Playfair Display',Georgia,serif;font-size:52px;font-weight:300;
    color:#F5F2EB;letter-spacing:-0.02em;line-height:1.0;margin-bottom:14px">{headline}</div>
  {'<div style="font-size:0.87rem;color:#6A6A62;font-weight:300;max-width:480px;line-height:1.75;margin-bottom:44px;font-family:DM Sans,sans-serif">'+sub+'</div>' if sub else '<div style="height:36px"></div>'}
""", unsafe_allow_html=True)

def sec_end():
    st.markdown("</div>", unsafe_allow_html=True)

def fl(text):
    st.markdown(f"""<div style="font-family:'DM Mono',monospace;font-size:0.54rem;
      letter-spacing:0.12em;text-transform:uppercase;color:#6A6A62;
      margin-bottom:3px;margin-top:18px">{text}</div>""", unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════════════════
# CONFIGURE
# ═══════════════════════════════════════════════════════════════════════════════
sec("configure","Step 01 · Foundation",
    "Configure your brand.",
    "Set your company, industry, tone, and audience. Every AI output is personalised to these inputs.")

INDUSTRIES = ["Technology","Finance","Healthcare","Retail","Education",
              "Food & Beverage","Real Estate","Fashion","Travel","Sustainability"]
TONES = ["Minimalist","Bold","Luxury","Playful","Professional","Innovative","Trustworthy","Creative"]

col1, col2 = st.columns([1,1], gap="large")
with col1:
    fl("Company Name")
    company = st.text_input("co", value=st.session_state.get("company","NovaTech"),
                             placeholder="e.g. NovaTech", label_visibility="collapsed")
    st.session_state.company = company
    fl("Target Audience")
    audience = st.text_input("aud", value=st.session_state.get("audience",""),
                              placeholder="e.g. B2B founders 28–45", label_visibility="collapsed")
    st.session_state.audience = audience
    fl("Target Region")
    region = st.text_input("reg", value=st.session_state.get("region",""),
                            placeholder="e.g. India, Europe, Global", label_visibility="collapsed")
    st.session_state.region = region
with col2:
    fl("Product / Service Description")
    desc = st.text_area("dsc", value=st.session_state.get("description",""),
                         placeholder="Describe what your brand offers…",
                         height=164, label_visibility="collapsed")
    st.session_state.description = desc

st.markdown("<div style='height:28px'></div>", unsafe_allow_html=True)
fl("Industry")
ind_cols = st.columns(5, gap="small")
for i, ind in enumerate(INDUSTRIES):
    with ind_cols[i % 5]:
        active = st.session_state.get("industry") == ind
        if st.button(ind, key=f"ind_{ind}", use_container_width=True,
                     type="primary" if active else "secondary"):
            st.session_state.industry = ind; st.rerun()

st.markdown("<div style='height:10px'></div>", unsafe_allow_html=True)
fl("Brand Tone")
tone_cols = st.columns(4, gap="small")
for i, tone in enumerate(TONES):
    with tone_cols[i % 4]:
        active = st.session_state.get("tone") == tone
        if st.button(tone, key=f"tn_{tone}", use_container_width=True,
                     type="primary" if active else "secondary"):
            st.session_state.tone = tone; st.rerun()

if st.session_state.get("company") and st.session_state.get("industry") and st.session_state.get("tone"):
    st.markdown(f"""
<div style="margin-top:32px;padding:18px 22px;background:#0e0e0c;border:1px solid #1e1e1b;
  display:flex;align-items:center;gap:12px">
  <div style="width:5px;height:5px;background:#F5F2EB;border-radius:50%;flex-shrink:0"></div>
  <div style="font-family:'Playfair Display',serif;font-size:0.95rem;font-weight:300;color:#F5F2EB">
    {st.session_state.company} is configured.
    <span style="font-family:'DM Mono',monospace;font-size:0.5rem;color:#333330;
      letter-spacing:0.1em;margin-left:12px">
      {st.session_state.get("industry","—")} · {st.session_state.get("tone","—")} · {st.session_state.get("region","Global")}
    </span>
  </div>
  <div style="margin-left:auto;font-family:'DM Mono',monospace;font-size:0.5rem;color:#282825;letter-spacing:0.1em">Scroll ↓</div>
</div>""", unsafe_allow_html=True)
sec_end()


# ═══════════════════════════════════════════════════════════════════════════════
# LOGO & FONT
# ═══════════════════════════════════════════════════════════════════════════════
sec("logo","Step 02–03 · Identity",
    "Logo &amp; typography.",
    "CNN classification with PCA clusters. KNN font engine trained on 2,400 samples.",
    bg="#0e0e0c")
from modules.week2_logo import render_logo
from modules.week3_font import render_font
render_logo()
st.markdown("<div style='height:48px'></div>", unsafe_allow_html=True)
render_font()
sec_end()


# ═══════════════════════════════════════════════════════════════════════════════
# SLOGANS
# ═══════════════════════════════════════════════════════════════════════════════
sec("slogans","Step 04 · Voice",
    "Slogans &amp; taglines.",
    "Gemini API generation with NLTK preprocessing. Export TXT + JSON.")
from modules.week4_slogan import render_slogan
render_slogan()
sec_end()


# ═══════════════════════════════════════════════════════════════════════════════
# COLOUR
# ═══════════════════════════════════════════════════════════════════════════════
sec("colour","Step 05 · Palette",
    "Colour palette engine.",
    "KMeans pixel extraction mapped to industry colour psychology.",
    bg="#0e0e0c")
from modules.week5_colour import render_colour
render_colour()
sec_end()


# ═══════════════════════════════════════════════════════════════════════════════
# ANIMATION
# ═══════════════════════════════════════════════════════════════════════════════
sec("animation","Step 06 · Motion",
    "Animation studio.",
    "Matplotlib FuncAnimation storyboards with one-click GIF export.")
from modules.week6_animation import render_animation
render_animation()
sec_end()


# ═══════════════════════════════════════════════════════════════════════════════
# CAMPAIGN + MULTILINGUAL
# ═══════════════════════════════════════════════════════════════════════════════
sec("campaign","Step 07–08 · Reach",
    "Campaign &amp; global copy.",
    "Trained Random Forest + GBM predict CTR, ROI, engagement. Gemini API translates to 10+ languages.",
    bg="#0e0e0c")
from modules.week7_campaign  import render_campaign
from modules.week8_multilang import render_multilang
render_campaign()
st.markdown("<div style='height:52px'></div>", unsafe_allow_html=True)
render_multilang()
sec_end()


# ═══════════════════════════════════════════════════════════════════════════════
# FEEDBACK
# ═══════════════════════════════════════════════════════════════════════════════
sec("feedback","Step 09 · Refinement",
    "Feedback &amp; model tuning.",
    "VADER sentiment analysis on ratings. Radar chart. Model refinement plan.")
from modules.week9_feedback import render_feedback
render_feedback()
sec_end()


# ═══════════════════════════════════════════════════════════════════════════════
# BRAND KIT
# ═══════════════════════════════════════════════════════════════════════════════
sec("kit","Step 10 · Export",
    "Your brand kit.",
    "Logo, palette, slogans, campaign copy — everything in one ZIP.",
    bg="#0e0e0c")
from modules.week10_kit import render_kit
render_kit()
sec_end()


# ═══════════════════════════════════════════════════════════════════════════════
# AI CHAT
# ═══════════════════════════════════════════════════════════════════════════════
sec("chat","Optional · AI Assistant",
    "Ask NovaTech AI.",
    "Gemini-powered assistant with full brand context.")
if "chat_history" not in st.session_state:
    st.session_state.chat_history = [{"role":"assistant",
        "content":"Hi — I'm the NovaTech AI assistant. Ask me anything about your brand, AI models, or strategy."}]
for msg in st.session_state.chat_history:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
if user_input := st.chat_input("Ask NovaTech AI…"):
    st.session_state.chat_history.append({"role":"user","content":user_input})
    with st.chat_message("user"):
        st.markdown(user_input)
    with st.chat_message("assistant"):
        with st.spinner(""):
            ctx = f"Brand: {st.session_state.get('company','NovaTech')}, Industry: {st.session_state.get('industry','—')}, Tone: {st.session_state.get('tone','—')}."
            reply = call_gemini(user_input,
                system=f"You are NovaTech AI, an expert branding assistant. Context: {ctx} Be concise and authoritative.",
                temperature=0.7, max_tokens=400)
            st.markdown(reply)
            st.session_state.chat_history.append({"role":"assistant","content":reply})
sec_end()


# ═══════════════════════════════════════════════════════════════════════════════
# FOOTER
# ═══════════════════════════════════════════════════════════════════════════════
st.markdown(f"""
<div style="background:#060605;border-top:1px solid #1e1e1b;
  padding:40px 52px;display:flex;align-items:center;justify-content:space-between">
  <div style="display:flex;align-items:center;gap:9px">
    {L20}
    <span style="font-family:'DM Mono',monospace;font-size:0.48rem;
      letter-spacing:0.2em;color:#1e1e1b;text-transform:uppercase">NovaTech AI</span>
  </div>
  <span style="font-family:'DM Mono',monospace;font-size:0.46rem;
    letter-spacing:0.1em;color:#1e1e1b;text-transform:uppercase">CRS AI Capstone 2025–26 · Scenario 1</span>
  <span style="font-family:'DM Mono',monospace;font-size:0.46rem;
    letter-spacing:0.1em;color:#1e1e1b">Streamlit · Gemini API · scikit-learn</span>
</div>
""", unsafe_allow_html=True)
