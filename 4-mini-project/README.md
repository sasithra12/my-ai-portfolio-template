<h1 align="center">Messy Data Cleaning Assistant</h1>

<p align="center">
  An AI-assisted data cleaning tool where <b>AI suggests, the user approves, and pandas executes</b>.
  <br/>
  T.I.M.E. Generative AI Mini-Project <b>AI-60</b>
</p>

<p align="center">
  <a href="https://messy-cleaning-assistant.streamlit.app/"><img src="https://img.shields.io/badge/Live%20Demo-Streamlit-FF4B4B?logo=streamlit&logoColor=white" alt="Live Demo"/></a>
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/pandas-data%20cleaning-150458?logo=pandas&logoColor=white" alt="pandas"/>
  <img src="https://img.shields.io/badge/LLM-Groq-F55036" alt="Groq"/>
</p>

**Live app:** https://messy-cleaning-assistant.streamlit.app/

---

## About me
| | |
|---|---|
| **Name** | Sasithra A |
| **Degree** | B.E. Computer Science and Engineering, Sathyabama Institute of Science and Technology, Chennai |
| **Course** | Generative AI Placement Training Programme, T.I.M.E. (Triumphant Institute of Management Education) |
| **Project** | Individual AI mini-project AI-60: Messy Data Cleaning Assistant |

## Skills learned
- **Prompt engineering:** writing clear prompts, asking for JSON output, and improving a prompt with a before/after re-test
- **Working with LLM APIs:** calling models through the Groq API, handling API errors and invalid AI output
- **Python and pandas:** profiling data, validating formats, cleaning data and logging every change in code
- **Streamlit:** building and deploying an interactive web app
- **Human-in-the-loop AI:** the AI suggests, the user approves, code executes
- **Responsible AI:** sending only column samples to the model, keeping API keys out of the code, using synthetic data only
- **Testing:** designing edge cases and recording pass/fail results in a test log
- **Git, GitHub and deployment:** version control, pushing code, and hosting on Streamlit Community Cloud with secrets

---

## Problem and dataset source
Contact lists collected from forms and spreadsheets are rarely clean. They contain mixed name casing, extra spaces, phone numbers and dates in different formats, invalid emails, city spelling variants and duplicate rows. Cleaning them by hand is slow, and letting an AI rewrite the data directly is risky.

This app finds these problems, explains them in plain language, and fixes them safely with the user in control of every change.

| Item | Detail |
|------|--------|
| Dataset | `data/messy_contacts.csv` |
| Size | 120 synthetic rows (no real personal data) |
| Columns | `record_id`, `full_name`, `phone`, `email`, `city`, `signup_date` |

## AI workflow and prompts

```
Upload CSV → pandas profile → Groq suggests rules → User approves → pandas applies fixes → Cleaned CSV + log
```

1. **pandas profiles the data**: missing values, invalid formats, unique counts, duplicate rows and a quality score.
2. **Groq suggests**, using column samples only:
   - cleaning rules as JSON with `column`, `issue`, `fix`, `example_before`, `example_after` (`prompts/rules.txt`)
   - a city spelling mapping to standard names (`prompts/city.txt`)
   - a plain-language data quality report (`prompts/report.txt`)
3. **The user approves** each rule after seeing a before/after preview computed by pandas.
4. **pandas applies the approved fixes** and logs every change (record_id, column, rule, before, after). The AI never rewrites rows.

## Features
- CSV upload with preview and validation (empty file, wrong columns, headers only)
- Data quality profile with a quality score
- Plain-language quality report
- Rule-by-rule human approval; nothing runs without it
- Before/after preview for every rule, computed by pandas
- Row count and quality score before and after cleaning
- Complete cleaning log of every change

## Results on the sample dataset

| Metric | Before | After |
|--------|--------|-------|
| Rows | 120 | 114 |
| Quality score | 40.4% | 89.9% |
| Duplicate rows | 6 | 0 |

Examples of fixes applied: `rishmi` → `Rishmi`, `Bombay` → `Mumbai`, `Bangalore` → `Bengaluru`, `06.02.2026` → `2026-02-06`, `73675-42332` → `7367542332`.

## Model used
`openai/gpt-oss-20b` via the Groq API

## Tech stack
Python · Streamlit · pandas · Groq API

## Project structure
```
4-mini-project/
├── app.py             # Streamlit UI
├── cleaning.py        # pandas profiling and cleaning logic
├── data/              # messy_contacts.csv
├── prompts/           # rules.txt, city.txt, report.txt
├── requirements.txt
├── test-log.md
├── .env.example
└── README.md
```

## Run
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Test results
10 test inputs were run and all passed. Full details are in [test-log.md](https://github.com/sasithra12/my-ai-portfolio-template/blob/main/4-mini-project/test-log.md).

| # | Test | Result |
|---|------|--------|
| 1 | Empty file, error shown | Pass |
| 2 | Wrong columns, error shown | Pass |
| 3 | Headers only, error shown | Pass |
| 4 | Phone numbers in mixed format cleaned | Pass |
| 5 | Dates in mixed format cleaned | Pass |
| 6 | Invalid email blanked | Pass |
| 7 | Capital and small letter duplicate found | Pass |
| 8 | Empty email column, warning shown, no crash | Pass |
| 9 | Sample file `messy_contacts.csv`, 120 to 114 rows | Pass |
| 10 | Apply without approval, warning shown | Pass |

## Improvement and re-test
I made one prompt change in `prompts/rules.txt`: the AI must suggest rules only for problems found in the pandas profile and must not guess or invent missing values. Before the change, some suggestions were generic. After the change, the suggested rules matched the profile (names, phone, date, city, duplicates) and the re-test passed again. It helped.

## Rejected AI suggestions
No AI suggestions were rejected in the final run. Values that cannot be corrected without guessing (for example phone `12345` or an email without `@`) are left unchanged for manual review instead of being invented.

## Responsible AI checks
- The full file is never sent to the AI, only column samples.
- No change is applied without user approval, and every fix is executed by pandas code, not by the AI.
- The app never invents data; values that cannot be fixed without guessing are left for manual review.
- The API key is not committed; only `.env.example` is in the repo.
- Synthetic data only, no real personal data.
- Dates like 05/03/2026 are read as day/month/year.

## Live app link
https://messy-cleaning-assistant.streamlit.app/

---

<p align="center">Built by <b>Sasithra A</b> · B.E. CSE, Sathyabama Institute of Science and Technology</p>
