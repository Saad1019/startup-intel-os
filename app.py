"""
◈ Startup Intel OS v2.0
Powered by Groq (100% FREE) — No credit card needed
Get your free key at: https://console.groq.com
"""

import streamlit as st
import json
import io
import os
from datetime import datetime, date
import pandas as pd
from groq import Groq

# ─── Page Config ─────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Startup Intel · Outreach OS",
    page_icon="◈",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── CSS Styling ─────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@300;400;500;600&family=IBM+Plex+Sans:wght@300;400;500;600;700&display=swap');

:root {
    --bg:      #0a0c0f;
    --surface: #111418;
    --border:  #1e2329;
    --accent:  #00d4aa;
    --accent2: #0088ff;
    --warn:    #ff6b35;
    --text:    #e2e8f0;
    --muted:   #64748b;
    --mono:    'IBM Plex Mono', monospace;
    --sans:    'IBM Plex Sans', sans-serif;
}

html, body, [data-testid="stAppViewContainer"] {
    background: var(--bg) !important;
    font-family: var(--sans) !important;
    color: var(--text) !important;
}
[data-testid="stSidebar"] {
    background: var(--surface) !important;
    border-right: 1px solid var(--border) !important;
}
[data-testid="stSidebar"] * { color: var(--text) !important; }

h1, h2, h3, h4 {
    font-family: var(--mono) !important;
    font-weight: 500 !important;
    letter-spacing: -0.02em !important;
}
h1 {
    font-size: 1.5rem !important;
    color: var(--accent) !important;
    border-bottom: 1px solid var(--border);
    padding-bottom: 0.5rem;
    margin-bottom: 1.5rem !important;
}
h2 { font-size: 1.05rem !important; color: var(--accent2) !important; margin-top: 1.5rem !important; }
h3 { font-size: 0.95rem !important; color: var(--accent) !important; }

[data-testid="stTabs"] [role="tab"] {
    font-family: var(--mono) !important;
    font-size: 0.75rem !important;
    font-weight: 500 !important;
    color: var(--muted) !important;
    background: var(--surface) !important;
    border: 1px solid var(--border) !important;
    border-radius: 4px 4px 0 0 !important;
    padding: 0.4rem 0.9rem !important;
    letter-spacing: 0.04em !important;
}
[data-testid="stTabs"] [role="tab"][aria-selected="true"] {
    color: var(--accent) !important;
    border-bottom-color: var(--bg) !important;
    background: var(--bg) !important;
}

textarea, input[type="text"], input[type="number"],
.stTextInput input, .stTextArea textarea {
    background: var(--surface) !important;
    border: 1px solid var(--border) !important;
    color: var(--text) !important;
    font-family: var(--mono) !important;
    font-size: 0.82rem !important;
    border-radius: 4px !important;
}

.stButton > button {
    background: var(--accent) !important;
    color: #0a0c0f !important;
    border: none !important;
    font-family: var(--mono) !important;
    font-weight: 600 !important;
    font-size: 0.82rem !important;
    letter-spacing: 0.06em !important;
    border-radius: 4px !important;
    padding: 0.5rem 1.4rem !important;
    transition: all 0.15s ease !important;
}
.stButton > button:hover {
    background: #00b894 !important;
    box-shadow: 0 4px 20px rgba(0,212,170,0.25) !important;
}

.card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 6px;
    padding: 1.1rem 1.3rem;
    margin-bottom: 1rem;
}
.card:hover { border-color: var(--accent); }

.tag {
    display: inline-block;
    background: rgba(0,212,170,0.1);
    color: var(--accent);
    border: 1px solid rgba(0,212,170,0.3);
    border-radius: 3px;
    font-family: var(--mono);
    font-size: 0.67rem;
    font-weight: 500;
    padding: 2px 7px;
    letter-spacing: 0.05em;
    margin-right: 4px;
    margin-bottom: 4px;
}
.tag.blue { background: rgba(0,136,255,0.1); color: var(--accent2); border-color: rgba(0,136,255,0.3); }
.tag.warn { background: rgba(255,107,53,0.1); color: var(--warn);   border-color: rgba(255,107,53,0.3); }

.score-high { color: #00d4aa; font-weight: 700; font-family: var(--mono); }
.score-med  { color: #f59e0b; font-weight: 700; font-family: var(--mono); }
.score-low  { color: #ef4444; font-weight: 700; font-family: var(--mono); }

.metric-row {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 0.7rem;
    margin: 1rem 0;
}
.metric-box {
    background: var(--bg);
    border: 1px solid var(--border);
    border-radius: 4px;
    padding: 0.8rem;
    text-align: center;
}
.metric-val   { font-family: var(--mono); font-size: 1.4rem; font-weight: 600; color: var(--accent); display: block; }
.metric-label { font-size: 0.68rem; color: var(--muted); font-family: var(--mono); letter-spacing: 0.08em; text-transform: uppercase; }

.outreach-box {
    background: #0d1117;
    border: 1px solid var(--border);
    border-left: 3px solid var(--accent);
    border-radius: 0 4px 4px 0;
    padding: 1rem 1.2rem;
    font-family: var(--mono);
    font-size: 0.79rem;
    line-height: 1.75;
    white-space: pre-wrap;
    margin-bottom: 0.8rem;
}
.outreach-box.blue { border-left-color: var(--accent2); }
.outreach-box.warn { border-left-color: var(--warn); }

.sidebar-section {
    font-family: var(--mono);
    font-size: 0.67rem;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: var(--muted);
    margin: 1.2rem 0 0.4rem;
    border-bottom: 1px solid var(--border);
    padding-bottom: 3px;
}
.free-badge {
    display: inline-block;
    background: rgba(0,212,170,0.12);
    color: var(--accent);
    border: 1px solid rgba(0,212,170,0.35);
    border-radius: 20px;
    font-family: var(--mono);
    font-size: 0.63rem;
    font-weight: 600;
    padding: 2px 10px;
    letter-spacing: 0.1em;
    text-transform: uppercase;
}
.save-badge {
    display: inline-block;
    background: rgba(0,136,255,0.1);
    color: var(--accent2);
    border: 1px solid rgba(0,136,255,0.3);
    border-radius: 3px;
    font-family: var(--mono);
    font-size: 0.62rem;
    padding: 1px 7px;
    margin-left: 6px;
}

::-webkit-scrollbar { width: 4px; height: 4px; }
::-webkit-scrollbar-track { background: var(--bg); }
::-webkit-scrollbar-thumb { background: var(--border); border-radius: 2px; }

details {
    background: var(--surface) !important;
    border: 1px solid var(--border) !important;
    border-radius: 4px !important;
    padding: 0.2rem !important;
}
summary {
    font-family: var(--mono) !important;
    font-size: 0.82rem !important;
    color: var(--text) !important;
    padding: 0.4rem 0.6rem !important;
    cursor: pointer;
}
</style>
""", unsafe_allow_html=True)


# ════════════════════════════════════════════════════════════════════════════
# PERSISTENCE — Save & Load from disk automatically
# All data saved in "saved_data" folder next to app.py
# ════════════════════════════════════════════════════════════════════════════
SAVE_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "saved_data")
os.makedirs(SAVE_DIR, exist_ok=True)

PATHS = {
    "config":          os.path.join(SAVE_DIR, "config.json"),
    "startups":        os.path.join(SAVE_DIR, "startups.json"),
    "outreach":        os.path.join(SAVE_DIR, "outreach.json"),
    "tracking":        os.path.join(SAVE_DIR, "tracking.json"),
    "strategy":        os.path.join(SAVE_DIR, "strategy.json"),
    "diff":            os.path.join(SAVE_DIR, "diff.json"),
}

def load(key, default):
    path = PATHS.get(key)
    if path and os.path.exists(path):
        try:
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
            if key == "config":
                return data.get("groq_api_key", default)
            return data
        except Exception:
            return default
    return default

def save(key, value):
    path = PATHS.get(key)
    if not path:
        return
    try:
        with open(path, "w", encoding="utf-8") as f:
            if key == "config":
                json.dump({"groq_api_key": value}, f)
            else:
                json.dump(value, f, indent=2, ensure_ascii=False)
    except Exception as e:
        st.toast(f"Save warning: {e}", icon="⚠️")


# ════════════════════════════════════════════════════════════════════════════
# SESSION STATE — loaded from disk on first run
# ════════════════════════════════════════════════════════════════════════════
defaults = {
    "groq_api_key":  load("config", ""),
    "startups":      load("startups", []),
    "outreach":      load("outreach", {}),
    "tracking":      load("tracking", []),
    "strategy":      load("strategy", []),
    "diff":          load("diff", {}),
}
for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v


# ════════════════════════════════════════════════════════════════════════════
# GROQ API HELPERS
# ════════════════════════════════════════════════════════════════════════════
def get_groq_client():
    key = st.session_state.get("groq_api_key", "")
    if not key:
        return None
    return Groq(api_key=key)

def call_groq(prompt: str, system: str = "") -> str:
    client = get_groq_client()
    if not client:
        return ""
    model = st.session_state.get("model", "llama-3.3-70b-versatile")
    messages = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": prompt})
    resp = client.chat.completions.create(
        model=model,
        messages=messages,
        max_tokens=4096,
        temperature=0.7,
    )
    return resp.choices[0].message.content

def parse_json(raw: str):
    """Strip markdown fences and parse JSON safely."""
    raw = raw.strip()
    # Remove ```json or ``` fences
    if "```" in raw:
        parts = raw.split("```")
        for p in parts:
            p = p.strip()
            if p.startswith("json"):
                p = p[4:].strip()
            try:
                return json.loads(p)
            except Exception:
                continue
    try:
        return json.loads(raw)
    except Exception as e:
        st.error(f"Could not parse response. Error: {e}")
        st.code(raw)
        return None

def require_key():
    """Show warning if no API key. Returns True if key exists."""
    if not st.session_state.get("groq_api_key", ""):
        st.markdown("""
        <div style="background:#111418;border:1px solid #ff6b35;border-left:3px solid #ff6b35;
        border-radius:0 6px 6px 0;padding:1.2rem 1.4rem;margin:1rem 0;">
        <div style="font-family:'IBM Plex Mono',monospace;font-size:0.9rem;color:#ff6b35;
        font-weight:600;margin-bottom:0.6rem;">⟶ Groq API Key Required</div>
        <div style="font-size:0.82rem;color:#94a3b8;line-height:1.8;">
        1. Go to <b style="color:#00d4aa;">console.groq.com</b><br>
        2. Sign up free (email only — no credit card)<br>
        3. Click API Keys → Create API Key<br>
        4. Copy and paste it in the <b>sidebar on the left</b>
        </div></div>
        """, unsafe_allow_html=True)
        return False
    return True


# ════════════════════════════════════════════════════════════════════════════
# PROMPTS
# ════════════════════════════════════════════════════════════════════════════
SYS_JSON = "You are an expert analyst. Return ONLY valid JSON. No markdown fences. No extra text."

PROMPT_DISCOVER = """Find 6 early-stage startups (under 25 employees, pre-Series A/Seed/Bootstrapped)
in: Data Analytics, BI platforms, AI SaaS, ML infrastructure, Predictive analytics, Data engineering.

Niche filter: {niche}
Remote filter: {remote}
Stage filter: {stage}

Return a JSON array of 6 objects. Each object must have ALL these exact keys:
[{{
  "name": "Company Name",
  "website": "url or null",
  "niche": "one line description",
  "employees": "~10",
  "stage": "Seed",
  "remote_policy": "Remote-first",
  "founder_name": "Full Name",
  "founder_background": "Technical",
  "founder_type": "Builder-first",
  "growth_signals": ["signal 1", "signal 2"],
  "hiring_probability": "High",
  "why_data_talent": "2-3 sentences explaining why they need data talent",
  "internal_problem": "2-3 sentences about their internal data problem",
  "data_bottleneck": "2-3 sentences about specific bottleneck",
  "plug_in_opportunity": "2-3 sentences on where you can help",
  "message_style": "what communication style works for this founder",
  "turn_offs": "what to avoid when messaging",
  "approach": "Concise",
  "rejection_risk": "Low",
  "time_to_hire": "4-8 weeks",
  "response_rate": "20-30%",
  "dashboard_idea": "specific dashboard you could build for them",
  "analytics_improvement": "specific analytics improvement to suggest",
  "ml_opportunity": "specific ML use case for their product",
  "quick_win": "something achievable in 7-14 days to show value"
}}]"""

PROMPT_OUTREACH = """Write 3 outreach messages for this startup.

Rules:
- No "I am passionate about". No fluff. No emojis. No corporate language.
- Sound like a real person talking to a founder.
- Max 150 words each.

Startup: {name}
Niche: {niche}
Founder: {founder} ({founder_type})
Message style they prefer: {message_style}
Their main problem: {internal_problem}
Data bottleneck: {bottleneck}
Quick win I can offer: {quick_win}
Dashboard idea: {dashboard}

Return this exact JSON:
{{
  "version_a": {{
    "label": "Direct Founder Pitch",
    "subject": "email subject line",
    "body": "message body here",
    "channel": "LinkedIn or Email",
    "best_day": "Tuesday",
    "best_time": "9-11am"
  }},
  "version_b": {{
    "label": "Problem-Solution",
    "subject": "email subject line",
    "body": "message body here",
    "channel": "LinkedIn or Email",
    "best_day": "Wednesday",
    "best_time": "9-11am"
  }},
  "version_c": {{
    "label": "Insight Hook",
    "subject": "email subject line",
    "body": "message body here",
    "channel": "LinkedIn or Email",
    "best_day": "Thursday",
    "best_time": "9-11am"
  }}
}}"""

PROMPT_STRATEGY = """Create a 12-week job search strategy for a Data Analyst targeting remote early-stage startups.

Return a JSON array of 12 week objects:
[{{
  "week": 1,
  "theme": "short 3-5 word theme",
  "startups_to_research": 3,
  "outreach_count": 2,
  "followup_count": 0,
  "portfolio_task": "specific task to do this week",
  "oss_contribution": "open source contribution idea",
  "linkedin_post_idea": "post topic for LinkedIn",
  "x_post_idea": "post topic for X/Twitter",
  "compound_effect": "how this week builds long-term momentum"
}}]"""

PROMPT_DIFF = """Give a competitive differentiation analysis for a Data Analyst targeting early-stage startups.

Return this exact JSON:
{{
  "positioning_statement": "3-4 sentence personal positioning statement",
  "why_most_fail": ["reason 1", "reason 2", "reason 3", "reason 4"],
  "what_founders_look_for": ["signal 1", "signal 2", "signal 3", "signal 4"],
  "demonstrate_execution": [
    {{"action": "specific action", "example": "concrete example"}},
    {{"action": "specific action", "example": "concrete example"}},
    {{"action": "specific action", "example": "concrete example"}}
  ],
  "reduce_hiring_risk": [
    {{"tactic": "tactic name", "explanation": "how it works"}},
    {{"tactic": "tactic name", "explanation": "how it works"}},
    {{"tactic": "tactic name", "explanation": "how it works"}}
  ]
}}"""


# ════════════════════════════════════════════════════════════════════════════
# SIDEBAR
# ════════════════════════════════════════════════════════════════════════════
with st.sidebar:
    st.markdown("""
    <div style="font-family:'IBM Plex Mono',monospace;font-size:1.05rem;
    font-weight:600;color:#00d4aa;letter-spacing:-0.02em;padding:0.6rem 0 0.2rem;">
    ◈ STARTUP INTEL OS
    </div>
    <div style="font-family:'IBM Plex Mono',monospace;font-size:0.62rem;
    color:#64748b;letter-spacing:0.1em;text-transform:uppercase;margin-bottom:0.5rem;">
    Outreach Intelligence Platform v2.0
    </div>
    <span class="free-badge">Powered by Groq · 100% Free</span>
    """, unsafe_allow_html=True)

    # ── API Key ──────────────────────────────────────────────────────────────
    st.markdown('<div class="sidebar-section">API Key</div>', unsafe_allow_html=True)

    api_key = st.text_input(
        "Groq API Key",
        type="password",
        value=st.session_state.get("groq_api_key", ""),
        placeholder="gsk_...",
        help="Get free key at console.groq.com",
    )
    if api_key and api_key != st.session_state.get("groq_api_key", ""):
        st.session_state["groq_api_key"] = api_key
        save("config", api_key)   # ← saved instantly to disk

    if st.session_state.get("groq_api_key"):
        st.markdown("""
        <div style="font-size:0.72rem;color:#00d4aa;font-family:'IBM Plex Mono',monospace;margin-top:3px;">
        ✓ Key saved — won't need to enter again
        </div>""", unsafe_allow_html=True)
    else:
        st.markdown("""
        <div style="font-size:0.72rem;color:#ff6b35;font-family:'IBM Plex Mono',monospace;margin-top:3px;">
        ✗ No key — get free one at console.groq.com
        </div>""", unsafe_allow_html=True)

    # ── Model ────────────────────────────────────────────────────────────────
    st.markdown('<div class="sidebar-section">AI Model (all free)</div>', unsafe_allow_html=True)
    model = st.selectbox(
        "Model",
        ["llama-3.3-70b-versatile", "mixtral-8x7b-32768", "llama-3.1-8b-instant", "gemma2-9b-it"],
        index=0,
        help="llama-3.3-70b recommended for best quality",
    )
    st.session_state["model"] = model

    # ── Filters ──────────────────────────────────────────────────────────────
    st.markdown('<div class="sidebar-section">Discovery Filters</div>', unsafe_allow_html=True)
    niche_filter  = st.selectbox("Niche", ["All", "BI / Data Analytics", "ML Infrastructure",
                                            "AI SaaS", "Predictive Analytics",
                                            "Data Engineering Automation", "LLM / GenAI Tools"])
    remote_filter = st.selectbox("Remote", ["Any", "Remote-first", "Remote-friendly"])
    stage_filter  = st.selectbox("Stage",  ["Any", "Pre-Seed", "Seed", "Bootstrapped"])

    # ── Skills ───────────────────────────────────────────────────────────────
    st.markdown('<div class="sidebar-section">Your Skills</div>', unsafe_allow_html=True)
    st.multiselect("Skills", ["Python", "SQL", "Power BI", "Tableau", "Excel",
                               "EDA", "Regression", "Time Series", "ML", "Statistics", "dbt"],
                   default=["Python", "SQL", "Power BI", "Tableau", "EDA"])

    # ── Stats ────────────────────────────────────────────────────────────────
    st.markdown('<div class="sidebar-section">Pipeline Stats</div>', unsafe_allow_html=True)
    s_count  = len(st.session_state.startups)
    o_count  = len(st.session_state.outreach)
    t_count  = len(st.session_state.tracking)
    st.markdown(f"""
    <div class="metric-row">
      <div class="metric-box"><span class="metric-val">{s_count}</span><span class="metric-label">Startups</span></div>
      <div class="metric-box"><span class="metric-val">{o_count}</span><span class="metric-label">Outreach</span></div>
      <div class="metric-box"><span class="metric-val">{t_count}</span><span class="metric-label">Tracked</span></div>
    </div>""", unsafe_allow_html=True)

    # ── Save status ──────────────────────────────────────────────────────────
    if os.path.exists(SAVE_DIR) and os.listdir(SAVE_DIR):
        st.markdown(f"""
        <div style="font-size:0.68rem;color:#64748b;font-family:'IBM Plex Mono',monospace;
        padding:0.4rem 0.5rem;border:1px solid #1e2329;border-radius:4px;margin-top:0.5rem;">
        💾 Auto-save ON<br>
        <span style="color:#1e2329;">Folder: saved_data/</span>
        </div>""", unsafe_allow_html=True)

    # ── Free tier info ───────────────────────────────────────────────────────
    st.markdown("""
    <div style="font-size:0.67rem;color:#64748b;font-family:'IBM Plex Mono',monospace;
    margin-top:0.5rem;padding:0.5rem;border:1px solid #1e2329;border-radius:4px;line-height:1.8;">
    <b style="color:#00d4aa;">Free Tier</b><br>
    14,400 requests/day<br>
    6,000 tokens/min<br>
    Cost: $0.00
    </div>""", unsafe_allow_html=True)


# ════════════════════════════════════════════════════════════════════════════
# TABS
# ════════════════════════════════════════════════════════════════════════════
tabs = st.tabs([
    "◈ DISCOVER",
    "◈ ANALYZE",
    "◈ OUTREACH",
    "◈ STRATEGY",
    "◈ DIFFERENTIATE",
    "◈ TRACKER",
    "◈ EXPORT",
])

# ─────────────────────────────────────────────────────────────────────────────
# TAB 1 · DISCOVER (Phase 1, 2, 3)
# ─────────────────────────────────────────────────────────────────────────────
with tabs[0]:
    st.markdown("# Phase 1–3 · Startup Discovery + Signal Detection + Founder Profiling")
    st.markdown("""
    <div class="card">
    Finds early-stage startups matching your filters → detects hidden hiring signals → 
    profiles each founder's psychology so you know exactly how to approach them.
    </div>""", unsafe_allow_html=True)

    col_left, col_right = st.columns([3, 1])
    with col_right:
        run_btn = st.button("⟶ RUN DISCOVERY", use_container_width=True)

    if run_btn:
        if require_key():
            with st.spinner("Scanning with Llama 3.3 70B — takes ~15 seconds..."):
                prompt = PROMPT_DISCOVER.format(
                    niche=niche_filter, remote=remote_filter, stage=stage_filter
                )
                raw = call_groq(prompt, SYS_JSON)
                result = parse_json(raw)
                if result:
                    st.session_state.startups = result
                    st.session_state.outreach = {}
                    save("startups", result)
                    save("outreach", {})
                    st.success(f"✓ Found {len(result)} startups — saved automatically!")

    if st.session_state.startups:
        st.markdown("## Discovered Startups")
        for i, s in enumerate(st.session_state.startups):
            prob = s.get("hiring_probability", "")
            prob_cls = "score-high" if "High" in prob else ("score-med" if "Med" in prob else "score-low")

            with st.expander(f"{s.get('name','?')}  ·  {s.get('niche','')}", expanded=(i == 0)):
                c1, c2, c3 = st.columns([2, 2, 1])

                with c1:
                    st.markdown(f"""
                    <div style="margin-bottom:0.6rem;">
                    <span class="tag">{s.get('stage','')}</span>
                    <span class="tag blue">{s.get('remote_policy','')}</span>
                    <span class="tag">{s.get('employees','')} employees</span>
                    </div>
                    <div style="font-size:0.82rem;line-height:1.8;">
                    <b>Founder:</b> {s.get('founder_name','')}<br>
                    <b>Background:</b> {s.get('founder_background','')}<br>
                    <b>Type:</b> {s.get('founder_type','')}
                    </div>""", unsafe_allow_html=True)

                with c2:
                    for sig in s.get("growth_signals", []):
                        st.markdown(f'<span class="tag">{sig}</span>', unsafe_allow_html=True)
                    st.markdown(f"""
                    <div style="font-family:'IBM Plex Mono',monospace;font-size:0.72rem;
                    color:var(--muted);margin-top:0.5rem;line-height:1.8;">
                    Rejection risk: {s.get('rejection_risk','')}<br>
                    Response rate: {s.get('response_rate','')}<br>
                    Time to hire: {s.get('time_to_hire','')}
                    </div>""", unsafe_allow_html=True)

                with c3:
                    st.markdown(f"""
                    <div style="text-align:center;padding:1rem 0;">
                    <div style="font-family:'IBM Plex Mono',monospace;font-size:0.65rem;
                    color:var(--muted);letter-spacing:0.1em;text-transform:uppercase;">
                    Hire Prob.</div>
                    <div class="{prob_cls}" style="font-size:1.4rem;margin-top:4px;">
                    {prob}</div></div>""", unsafe_allow_html=True)

                st.markdown("---")
                col_a, col_b = st.columns(2)
                with col_a:
                    st.markdown("**Why They Need Data Talent**")
                    st.write(s.get("why_data_talent", ""))
                    st.markdown("**Internal Problem**")
                    st.write(s.get("internal_problem", ""))
                with col_b:
                    st.markdown("**Data Bottleneck**")
                    st.write(s.get("data_bottleneck", ""))
                    st.markdown("**Where You Plug In**")
                    st.write(s.get("plug_in_opportunity", ""))

                st.markdown("**Founder Psychology**")
                st.markdown(f"""
                <div style="font-size:0.82rem;line-height:1.8;background:var(--bg);
                padding:0.8rem;border-radius:4px;border:1px solid var(--border);">
                <b>Message Style:</b> {s.get('message_style','')}<br>
                <b>Turn-offs:</b> {s.get('turn_offs','')}<br>
                <b>Best Approach:</b> {s.get('approach','')}
                </div>""", unsafe_allow_html=True)
    else:
        st.info("Click RUN DISCOVERY above to find startups.")


# ─────────────────────────────────────────────────────────────────────────────
# TAB 2 · ANALYZE (Phase 4)
# ─────────────────────────────────────────────────────────────────────────────
with tabs[1]:
    st.markdown("# Phase 4 · Micro-Value Proposals")
    st.markdown("Specific ideas you can bring to each startup to show immediate value.")

    if not st.session_state.startups:
        st.info("Run Discovery first to see proposals.")
    else:
        for s in st.session_state.startups:
            st.markdown(f"### {s.get('name','')}")
            c1, c2 = st.columns(2)
            with c1:
                st.markdown('<div class="card">', unsafe_allow_html=True)
                st.markdown("**📊 Dashboard Idea**")
                st.write(s.get("dashboard_idea", "—"))
                st.markdown("**📈 Analytics Improvement**")
                st.write(s.get("analytics_improvement", "—"))
                st.markdown('</div>', unsafe_allow_html=True)
            with c2:
                st.markdown('<div class="card">', unsafe_allow_html=True)
                st.markdown("**🤖 ML Opportunity**")
                st.write(s.get("ml_opportunity", "—"))
                st.markdown("**⚡ Quick Win (7–14 days)**")
                st.write(s.get("quick_win", "—"))
                st.markdown('</div>', unsafe_allow_html=True)
            st.markdown("---")


# ─────────────────────────────────────────────────────────────────────────────
# TAB 3 · OUTREACH (Phase 5)
# ─────────────────────────────────────────────────────────────────────────────
with tabs[2]:
    st.markdown("# Phase 5 · Outreach Message Generator")
    st.markdown("3 different message angles — pick the one that fits the founder best.")

    if not st.session_state.startups:
        st.info("Run Discovery first.")
    else:
        names = [s["name"] for s in st.session_state.startups]
        selected_name = st.selectbox("Pick a Startup", names)
        sel = st.session_state.startups[names.index(selected_name)]

        st.markdown(f"""
        <div style="font-size:0.8rem;color:var(--muted);font-family:'IBM Plex Mono',monospace;
        margin-bottom:0.8rem;">
        Founder: {sel.get('founder_name','')} · Type: {sel.get('founder_type','')} · 
        Approach: {sel.get('approach','')}
        </div>""", unsafe_allow_html=True)

        c1, c2 = st.columns([3, 1])
        with c2:
            gen_btn = st.button("⟶ GENERATE", use_container_width=True)

        if gen_btn:
            if require_key():
                with st.spinner(f"Writing 3 messages for {selected_name}..."):
                    prompt = PROMPT_OUTREACH.format(
                        name=sel.get("name",""),
                        niche=sel.get("niche",""),
                        founder=sel.get("founder_name",""),
                        founder_type=sel.get("founder_type",""),
                        message_style=sel.get("message_style",""),
                        internal_problem=sel.get("internal_problem",""),
                        bottleneck=sel.get("data_bottleneck",""),
                        quick_win=sel.get("quick_win",""),
                        dashboard=sel.get("dashboard_idea",""),
                    )
                    raw = call_groq(prompt, SYS_JSON)
                    result = parse_json(raw)
                    if result:
                        st.session_state.outreach[selected_name] = result
                        save("outreach", st.session_state.outreach)  # ← auto-saved
                        st.success("✓ Messages generated and saved!")

        msgs = st.session_state.outreach.get(selected_name)
        if msgs:
            versions = [
                ("version_a", "",     "Version A — Direct Founder Pitch"),
                ("version_b", "blue", "Version B — Problem-Solution"),
                ("version_c", "warn", "Version C — Insight Hook"),
            ]
            for key, style, label in versions:
                v = msgs.get(key, {})
                if not v:
                    continue
                st.markdown(f"**{label}**")
                st.markdown(f"""
                <div style="font-family:'IBM Plex Mono',monospace;font-size:0.7rem;
                color:var(--muted);margin-bottom:5px;">
                Subject: <b>{v.get('subject','')}</b> &nbsp;·&nbsp;
                Channel: {v.get('channel','')} &nbsp;·&nbsp;
                Send on: {v.get('best_day','')} at {v.get('best_time','')}
                </div>""", unsafe_allow_html=True)
                st.markdown(
                    f'<div class="outreach-box {style}">{v.get("body","")}</div>',
                    unsafe_allow_html=True
                )

            if st.button(f"+ Add {selected_name} to Tracker"):
                new_entry = {
                    "startup": selected_name,
                    "outreach_date": str(date.today()),
                    "channel": "—",
                    "response": "Pending",
                    "followup_date": "",
                    "outcome": "In Progress",
                    "notes": "",
                }
                st.session_state.tracking.append(new_entry)
                save("tracking", st.session_state.tracking)  # ← auto-saved
                st.success(f"✓ Added to Tracker and saved!")
        else:
            st.info("Click GENERATE to create messages for this startup.")


# ─────────────────────────────────────────────────────────────────────────────
# TAB 4 · STRATEGY (Phase 6)
# ─────────────────────────────────────────────────────────────────────────────
with tabs[3]:
    st.markdown("# Phase 6 · 12-Week Pipeline Strategy")
    st.markdown("A week-by-week plan that compounds your visibility over time.")

    if st.button("⟶ GENERATE 12-WEEK PLAN"):
        if require_key():
            with st.spinner("Building your 12-week plan..."):
                raw = call_groq(PROMPT_STRATEGY, SYS_JSON)
                result = parse_json(raw)
                if result:
                    st.session_state.strategy = result
                    save("strategy", result)  # ← auto-saved
                    st.success("✓ Strategy saved!")

    if st.session_state.strategy:
        total_r = sum(w.get("startups_to_research", 0) for w in st.session_state.strategy)
        total_o = sum(w.get("outreach_count", 0) for w in st.session_state.strategy)
        total_f = sum(w.get("followup_count", 0) for w in st.session_state.strategy)
        st.markdown(f"""
        <div class="metric-row">
          <div class="metric-box"><span class="metric-val">{total_r}</span>
          <span class="metric-label">Startups to Research</span></div>
          <div class="metric-box"><span class="metric-val">{total_o}</span>
          <span class="metric-label">Outreach Messages</span></div>
          <div class="metric-box"><span class="metric-val">{total_f}</span>
          <span class="metric-label">Follow-ups</span></div>
        </div>""", unsafe_allow_html=True)

        for w in st.session_state.strategy:
            wn = w.get("week", 0)
            with st.expander(f"Week {wn:02d}  ·  {w.get('theme','')}", expanded=(wn <= 2)):
                c1, c2, c3 = st.columns(3)
                with c1:
                    st.markdown(
                        f"**Research:** {w.get('startups_to_research',0)} startups  \n"
                        f"**Outreach:** {w.get('outreach_count',0)} messages  \n"
                        f"**Follow-ups:** {w.get('followup_count',0)}"
                    )
                with c2:
                    st.markdown(f"**Portfolio Task**  \n{w.get('portfolio_task','')}")
                    st.markdown(f"**OSS**  \n{w.get('oss_contribution','')}")
                with c3:
                    st.markdown(f"**LinkedIn**  \n{w.get('linkedin_post_idea','')}")
                    st.markdown(f"**X/Twitter**  \n{w.get('x_post_idea','')}")
                st.markdown(f"""
                <div style="background:rgba(0,212,170,0.05);border:1px solid rgba(0,212,170,0.15);
                border-radius:4px;padding:0.6rem 0.8rem;margin-top:0.5rem;
                font-family:'IBM Plex Mono',monospace;font-size:0.78rem;color:#00d4aa;">
                ⟶ {w.get('compound_effect','')}
                </div>""", unsafe_allow_html=True)
    else:
        st.info("Click the button above to generate your 12-week strategy.")


# ─────────────────────────────────────────────────────────────────────────────
# TAB 5 · DIFFERENTIATE (Phase 7 + 8)
# ─────────────────────────────────────────────────────────────────────────────
with tabs[4]:
    st.markdown("# Phase 7–8 · Competitive Differentiation + Guardrails")

    if st.button("⟶ GENERATE ANALYSIS"):
        if require_key():
            with st.spinner("Generating analysis..."):
                raw = call_groq(PROMPT_DIFF, SYS_JSON)
                result = parse_json(raw)
                if result:
                    st.session_state.diff = result
                    save("diff", result)  # ← auto-saved
                    st.success("✓ Analysis saved!")

    diff = st.session_state.diff
    if diff:
        if diff.get("positioning_statement"):
            st.markdown(f"""
            <div style="background:rgba(0,136,255,0.06);border-left:3px solid var(--accent2);
            border:1px solid rgba(0,136,255,0.2);border-radius:0 4px 4px 0;
            padding:1rem 1.2rem;font-size:0.88rem;line-height:1.75;margin-bottom:1.5rem;">
            {diff['positioning_statement']}
            </div>""", unsafe_allow_html=True)

        c1, c2 = st.columns(2)
        with c1:
            st.markdown("## Why Most People Fail")
            for r in diff.get("why_most_fail", []):
                st.markdown(f"""
                <div style="display:flex;gap:0.5rem;margin-bottom:0.5rem;font-size:0.82rem;">
                <span style="color:#ff6b35;font-family:'IBM Plex Mono',monospace;">✗</span>
                <span>{r}</span></div>""", unsafe_allow_html=True)

            st.markdown("## What Founders Look For")
            for s in diff.get("what_founders_look_for", []):
                st.markdown(f"""
                <div style="display:flex;gap:0.5rem;margin-bottom:0.5rem;font-size:0.82rem;">
                <span style="color:#00d4aa;font-family:'IBM Plex Mono',monospace;">✓</span>
                <span>{s}</span></div>""", unsafe_allow_html=True)

        with c2:
            st.markdown("## Show Execution (Not Resume)")
            for item in diff.get("demonstrate_execution", []):
                st.markdown(f"""
                <div class="card" style="padding:0.7rem 0.9rem;margin-bottom:0.4rem;">
                <div style="font-weight:600;font-size:0.82rem;color:var(--accent2);">{item.get('action','')}</div>
                <div style="font-size:0.77rem;color:var(--muted);margin-top:2px;">{item.get('example','')}</div>
                </div>""", unsafe_allow_html=True)

            st.markdown("## Reduce Their Hiring Risk")
            for item in diff.get("reduce_hiring_risk", []):
                st.markdown(f"""
                <div class="card" style="padding:0.7rem 0.9rem;margin-bottom:0.4rem;">
                <div style="font-weight:600;font-size:0.82rem;">{item.get('tactic','')}</div>
                <div style="font-size:0.77rem;color:var(--muted);margin-top:2px;">{item.get('explanation','')}</div>
                </div>""", unsafe_allow_html=True)

        st.markdown("## Phase 8 — What You Must Never Do")
        st.markdown("""
        <div class="card">
        <div style="display:grid;grid-template-columns:1fr 1fr;gap:1.2rem;font-size:0.81rem;">
        <div>
        <div style="color:#ff6b35;font-family:'IBM Plex Mono',monospace;font-size:0.68rem;
        letter-spacing:0.1em;text-transform:uppercase;margin-bottom:0.5rem;">Never Do</div>
        <div style="color:var(--muted);line-height:1.9;">
        ✗ Mass automated messaging<br>
        ✗ Bot comments / fake engagement<br>
        ✗ Platform ToS violations<br>
        ✗ Scraping private data<br>
        ✗ Paid connection lists<br>
        ✗ Fake portfolio projects
        </div></div>
        <div>
        <div style="color:#00d4aa;font-family:'IBM Plex Mono',monospace;font-size:0.68rem;
        letter-spacing:0.1em;text-transform:uppercase;margin-bottom:0.5rem;">Always Do</div>
        <div style="color:var(--muted);line-height:1.9;">
        ✓ Manual 1-by-1 outreach only<br>
        ✓ Real research before messaging<br>
        ✓ Genuine value-first approach<br>
        ✓ Authentic open source contributions<br>
        ✓ Honest about your experience<br>
        ✓ Follow up once — max twice
        </div></div>
        </div></div>""", unsafe_allow_html=True)
    else:
        st.info("Click the button above to generate your differentiation analysis.")


# ─────────────────────────────────────────────────────────────────────────────
# TAB 6 · TRACKER
# ─────────────────────────────────────────────────────────────────────────────
with tabs[5]:
    st.markdown("# Outreach Tracker")
    st.markdown("Log every startup you contact. All entries saved automatically.")

    with st.expander("+ Add New Entry", expanded=(len(st.session_state.tracking) == 0)):
        c1, c2 = st.columns(2)
        with c1:
            t_name     = st.text_input("Startup Name", key="t_name")
            t_date     = st.date_input("Outreach Date", value=date.today(), key="t_date")
            t_channel  = st.selectbox("Channel", ["LinkedIn", "Email", "X/Twitter", "Cold Email"], key="t_channel")
        with c2:
            t_response = st.selectbox("Response", ["Pending", "Replied", "No Reply", "Positive", "Rejected"], key="t_response")
            t_followup = st.date_input("Follow-up Date", key="t_followup")
            t_outcome  = st.selectbox("Outcome", ["In Progress", "Interviewing", "Hired", "Closed", "Paused"], key="t_outcome")
        t_notes = st.text_area("Notes", key="t_notes", height=70)

        if st.button("+ Save Entry", use_container_width=False):
            if t_name:
                entry = {
                    "startup":       t_name,
                    "outreach_date": str(t_date),
                    "channel":       t_channel,
                    "response":      t_response,
                    "followup_date": str(t_followup),
                    "outcome":       t_outcome,
                    "notes":         t_notes,
                }
                st.session_state.tracking.append(entry)
                save("tracking", st.session_state.tracking)  # ← auto-saved
                st.success(f"✓ {t_name} saved to tracker!")
            else:
                st.warning("Enter a startup name first.")

    if st.session_state.tracking:
        df = pd.DataFrame(st.session_state.tracking)
        st.dataframe(df, use_container_width=True, hide_index=True)

        total  = len(df)
        rep    = len(df[df["response"] == "Replied"]) if "response" in df.columns else 0
        inter  = len(df[df["outcome"] == "Interviewing"]) if "outcome" in df.columns else 0
        hired  = len(df[df["outcome"] == "Hired"]) if "outcome" in df.columns else 0
        rate   = f"{(rep/total*100):.0f}%" if total > 0 else "—"

        st.markdown(f"""
        <div class="metric-row" style="grid-template-columns:repeat(4,1fr);">
          <div class="metric-box"><span class="metric-val">{total}</span><span class="metric-label">Sent</span></div>
          <div class="metric-box"><span class="metric-val">{rate}</span><span class="metric-label">Response Rate</span></div>
          <div class="metric-box"><span class="metric-val">{inter}</span><span class="metric-label">Interviewing</span></div>
          <div class="metric-box"><span class="metric-val">{hired}</span><span class="metric-label">Hired</span></div>
        </div>""", unsafe_allow_html=True)

        if st.button("🗑 Clear All Tracker Data"):
            st.session_state.tracking = []
            save("tracking", [])
            st.success("Tracker cleared.")
    else:
        st.info("No entries yet. Add your first entry above.")


# ─────────────────────────────────────────────────────────────────────────────
# TAB 7 · EXPORT
# ─────────────────────────────────────────────────────────────────────────────
with tabs[6]:
    st.markdown("# Export Your Data")
    st.markdown("Download everything as CSV or JSON files.")

    c1, c2 = st.columns(2)

    with c1:
        st.markdown("### Startups")
        if st.session_state.startups:
            st.download_button(
                "⬇ Startups (JSON)",
                data=json.dumps(st.session_state.startups, indent=2),
                file_name=f"startups_{date.today()}.json",
                mime="application/json",
            )
            flat = [{k: (", ".join(v) if isinstance(v, list) else v)
                     for k, v in s.items()} for s in st.session_state.startups]
            buf = io.StringIO()
            pd.DataFrame(flat).to_csv(buf, index=False)
            st.download_button(
                "⬇ Startups (CSV)",
                data=buf.getvalue(),
                file_name=f"startups_{date.today()}.csv",
                mime="text/csv",
            )
        else:
            st.info("Run discovery first.")

        st.markdown("### Outreach Messages")
        if st.session_state.outreach:
            st.download_button(
                "⬇ Outreach Messages (JSON)",
                data=json.dumps(st.session_state.outreach, indent=2),
                file_name=f"outreach_{date.today()}.json",
                mime="application/json",
            )
        else:
            st.info("Generate outreach first.")

    with c2:
        st.markdown("### Tracker")
        if st.session_state.tracking:
            buf2 = io.StringIO()
            pd.DataFrame(st.session_state.tracking).to_csv(buf2, index=False)
            st.download_button(
                "⬇ Tracker (CSV)",
                data=buf2.getvalue(),
                file_name=f"tracker_{date.today()}.csv",
                mime="text/csv",
            )
            st.download_button(
                "⬇ Tracker (JSON)",
                data=json.dumps(st.session_state.tracking, indent=2),
                file_name=f"tracker_{date.today()}.json",
                mime="application/json",
            )
        else:
            st.info("Add tracker entries first.")

        st.markdown("### Full Session Backup")
        if any([st.session_state.startups, st.session_state.tracking]):
            full = {
                "exported_at": str(datetime.now()),
                "model": st.session_state.get("model", ""),
                "startups": st.session_state.startups,
                "outreach": st.session_state.outreach,
                "tracking": st.session_state.tracking,
                "strategy": st.session_state.strategy,
                "diff": st.session_state.diff,
            }
            st.download_button(
                "⬇ Full Backup (JSON)",
                data=json.dumps(full, indent=2),
                file_name=f"full_backup_{date.today()}.json",
                mime="application/json",
            )
