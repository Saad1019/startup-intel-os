# ◈ Startup Intel OS

> AI-powered startup intelligence and outreach system for Data Analysts targeting early-stage remote roles.
> Built with Streamlit + Groq (Llama 3.3 70B) — **100% free to run.**


![Python](https://img.shields.io/badge/Python-3.10+-blue?style=flat-square)
![Streamlit](https://img.shields.io/badge/Streamlit-1.32+-red?style=flat-square)
![Groq](https://img.shields.io/badge/Groq-Free_Tier-00d4aa?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

---

## What It Does

Most job seekers apply to job postings. This tool helps you find startups **before they post jobs** — identify the right founder, understand their data bottleneck, and reach out with a specific value proposition.

It covers 8 phases of a complete outreach strategy:

| Phase | What Happens |
|-------|-------------|
| 1 | Discovers early-stage startups matching your niche and filters |
| 2 | Detects hidden hiring signals and data bottlenecks |
| 3 | Profiles each founder's psychology and communication style |
| 4 | Generates micro-value proposals specific to each startup |
| 5 | Writes 3 outreach message versions per startup |
| 6 | Builds a 12-week compounding pipeline strategy |
| 7 | Competitive differentiation — why most fail, how to stand out |
| 8 | Ethical guardrails — sustainable outreach only |

---

## <img width="1920" height="1080" alt="image" src="https://github.com/user-attachments/assets/05674642-500a-47cf-b88b-ba9c41901a45" />


### Startup Discovery
Finds 6 high-signal startups per scan with hiring probability, founder profiling, and where you plug in.

### Outreach Generator
3 message versions per startup — Direct, Problem-Solution, and Insight Hook — with send-time recommendations.

### 12-Week Strategy
Week-by-week plan covering research targets, outreach counts, portfolio tasks, OSS contributions, and LinkedIn/X post ideas.

### Outreach Tracker
Built-in CRM to log every contact, follow-up date, response, and outcome.

---

## Tech Stack

- **Frontend:** Streamlit
- **AI Model:** Llama 3.3 70B via Groq API (free tier)
- **Data:** pandas, JSON
- **Persistence:** Local file-based auto-save (no database needed)
- **Cost:** $0.00

---

## Setup

### 1. Get a free Groq API key
Go to [console.groq.com](https://console.groq.com) → sign up (email only, no credit card) → create an API key

### 2. Clone the repo
```bash
git clone https://github.com/yourusername/startup-intel-os.git
cd startup-intel-os
```

### 3. Install dependencies
```bash
pip install streamlit groq pandas
```

### 4. Run
```bash
streamlit run app.py
```

App opens at `http://localhost:8501`

Paste your `gsk_...` key in the sidebar — it saves automatically, you never need to enter it again.

---

## Windows Users

Just double-click `run_app.bat` — it handles everything automatically.

---

## Auto-Save

All data is saved locally in a `saved_data/` folder next to `app.py`. Nothing is sent to any server.

```
saved_data/
  ├── config.json      # your API key
  ├── startups.json    # discovered startups
  ├── outreach.json    # generated messages
  ├── tracking.json    # your outreach tracker
  ├── strategy.json    # 12-week plan
  └── diff.json        # competitive analysis
```

Restart the app anytime — your data is always there.


---

## Available Models (all free on Groq)

| Model | Speed | Quality |
|-------|-------|---------|
| `llama-3.3-70b-versatile` | Fast | ★★★★★ Recommended |
| `mixtral-8x7b-32768` | Fast | ★★★★☆ |
| `llama-3.1-8b-instant` | Fastest | ★★★☆☆ |
| `gemma2-9b-it` | Fast | ★★★☆☆ |

---

## Who This Is For

- Data Analysts, BI Analysts, Junior Data Scientists
- Looking for remote-first or remote-friendly roles
- Targeting early-stage startups (pre-Series A, Seed, Bootstrapped)
- Want to stand out without mass-applying to job boards

---

## Ethical Use

This tool is built for **manual, research-based outreach only.**
No automated messaging. No scraping. No ToS violations.
Every message generated is meant to be reviewed, personalized, and sent individually.

---

## License

MIT — free to use, modify, and share.

---


**Follow me on LinkedIn:** [Muhammad Saad Naeem](https://www.linkedin.com/in/saadi-naeem/)
---
**All Files Link:**[Data](https://drive.google.com/drive/folders/1UkRwjiE2xKkdjhfaqcXRKslgHsMQebHD?usp=sharing)

*Built by a Data Analyst, for Data Analysts.*
