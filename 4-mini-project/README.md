# Messy Data Cleaning Assistant (AI-60)
## Problem and dataset source
Detects problems in a messy contacts CSV and cleans it after user approval.
Dataset: data/messy_contacts.csv, 120 synthetic rows (no real personal data).
## AI workflow and prompts
1. pandas profiles the data. 2. Groq suggests rules (prompts/rules.txt), city mapping (prompts/city.txt) and a plain report (prompts/report.txt), using column samples only.
3. User approves. 4. pandas applies the fixes and logs every change.
## Model used
openai/gpt-oss-20b (Groq)
## Run
pip install -r requirements.txt
streamlit run app.py
## Test results
See test-log.md
## Improvement and re-test
(Write the ONE prompt change you made and whether it helped)
## Rejected AI suggestions
(Write which rules you rejected and why)
## Responsible AI checks
Full file never sent; human approval required; API key not committed; synthetic data only.
Note: dates like 05/03/2026 are read as day/month/year.
## Live app link
(paste your Streamlit link)
