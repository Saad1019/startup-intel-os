# ◈ Startup Intel OS v2.0 — 100% Free

Powered by **Groq** (free tier) + **Llama 3.3 70B**.
No credit card. No cost. No limits that matter.

---

## Why Groq?

| Provider     | Cost        | Speed   | Model Quality |
|--------------|-------------|---------|---------------|
| Groq (free)  | $0.00       | ★★★★★  | Llama 3.3 70B |
| Anthropic    | ~$0.10–0.25 | ★★★★☆  | Claude Sonnet |
| OpenAI       | ~$0.15–0.30 | ★★★☆☆  | GPT-4o        |

Groq's free tier: **14,400 requests/day**, **6,000 tokens/min**.
More than enough for daily use.

---

## Setup (3 steps, 2 minutes)

### Step 1 — Get free Groq API key
1. Go to **https://console.groq.com**
2. Sign up (email only, no credit card)
3. Click "API Keys" → "Create API Key"
4. Copy the key (starts with `gsk_...`)

### Step 2 — Install dependencies
```bash
pip install streamlit groq pandas
```

### Step 3 — Run
```bash
# Option A: Enter key in the sidebar UI (simplest)
streamlit run app.py

# Option B: Set as environment variable
export GROQ_API_KEY="gsk_your_key_here"
streamlit run app.py
```

App opens at **http://localhost:8501**

---

## Available Models (all free)

| Model | Speed | Quality | Best For |
|-------|-------|---------|----------|
| `llama-3.3-70b-versatile` | Fast | ★★★★★ | Everything — recommended |
| `mixtral-8x7b-32768` | Fast | ★★★★☆ | Long context tasks |
| `llama-3.1-8b-instant` | Fastest | ★★★☆☆ | Quick iterations |
| `gemma2-9b-it` | Fast | ★★★☆☆ | Alternative option |

Switch models anytime in the sidebar dropdown.

---

## Feature Map

| Tab | Phase | What It Does |
|-----|-------|--------------|
| ◈ DISCOVER | 1, 2, 3 | Find startups · Detect signals · Profile founders |
| ◈ ANALYZE | 4 | Micro-value proposals per startup |
| ◈ OUTREACH | 5 | 3 outreach versions + send-time guidance |
| ◈ STRATEGY | 6 | 12-week compounding pipeline plan |
| ◈ DIFFERENTIATE | 7, 8 | Competitive edge + ethical guardrails |
| ◈ TRACKER | — | CRM pipeline tracker |
| ◈ EXPORT | — | Download everything as CSV/JSON |

---

## Recommended Workflow

1. Paste Groq key in sidebar
2. **DISCOVER** → set filters → Run Discovery
3. **ANALYZE** → review quick-win proposals
4. **OUTREACH** → generate 3 message versions per startup
5. **TRACKER** → log each send
6. **STRATEGY** → follow the 12-week plan
7. **DIFFERENTIATE** → read before writing any outreach
8. **EXPORT** → download weekly for backup

---

## File Structure

```
startup_intel_v2/
├── app.py              ← Full application (~500 lines)
├── requirements.txt    ← 3 dependencies only
└── README.md           ← This file
```

---

## Troubleshooting

**"Invalid API key"** → Re-copy from console.groq.com (key starts with `gsk_`)

**"Rate limit exceeded"** → Switch to `llama-3.1-8b-instant` in sidebar, or wait 1 min

**JSON parse errors** → Try regenerating — LLMs occasionally produce malformed JSON; 
the app shows the raw output for debugging

**Blank results** → Check your internet connection; Groq requires outbound HTTPS
