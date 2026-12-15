import json, os, time
import pandas as pd
import streamlit as st
from dotenv import load_dotenv
from groq import Groq
from cleaning import *

load_dotenv()
st.set_page_config(page_title="Messy Data Cleaning Assistant", layout="wide")
st.markdown("""
<style>
.stApp { background:#F6F1E7; color:#1F2A24; }
header[data-testid="stHeader"] { background:transparent; }
.stApp h2, .stApp h3 { color:#0F3D33; border-bottom:2px solid #C9A24B; }
.stButton button, .stDownloadButton button { background:#0F3D33; color:#F3D58D; border:1px solid #C9A24B; border-radius:30px; }
[data-testid="stMetric"], [data-testid="stExpander"], [data-testid="stFileUploader"] { background:#FFFDF8; border:1px solid #E3D3A8; border-radius:14px; padding:12px; }
.banner { background:transparent; border:none; padding:10px 0; margin-bottom:16px; color:#1F2A24; }
.banner .big { font-size:38px; font-weight:800; color:#0F3D33; letter-spacing:-0.5px; display:flex; align-items:center; gap:14px; }
.slot { position:relative; display:inline-block; width:38px; height:38px; }
.slot svg { position:absolute; left:0; top:0; width:38px; height:38px; fill:none; stroke:#1F2A24; stroke-width:1.8; stroke-linecap:round; stroke-linejoin:round; opacity:0; animation:stage 6s infinite; }
.slot svg:nth-child(2){animation-delay:1.5s} .slot svg:nth-child(3){animation-delay:3s} .slot svg:nth-child(4){animation-delay:4.5s}
@keyframes stage { 0%{opacity:0;transform:scale(.6)} 5%{opacity:1;transform:scale(1.1)} 10%,22%{opacity:1;transform:scale(1)} 27%,100%{opacity:0;transform:scale(.8)} }
.wig { display:inline-block; font-size:30px; animation:wig 1.6s ease-in-out infinite; }
@keyframes wig { 0%,100%{transform:rotate(-15deg) scale(.9)} 50%{transform:rotate(15deg) scale(1.2)} }
</style>
<div class="banner">
<div class="big">Messy Data Cleaning Assistant
<span class="slot">
<svg viewBox="0 0 24 24"><path d="M14 3v4a1 1 0 0 0 1 1h4"/><path d="M17 21h-10a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2z"/><path d="M9 9l1 0"/><path d="M9 13l6 0"/><path d="M9 17l6 0"/></svg>
<svg viewBox="0 0 24 24"><path d="M10 10m-7 0a7 7 0 1 0 14 0a7 7 0 1 0 -14 0"/><path d="M21 21l-6 -6"/></svg>
<svg viewBox="0 0 24 24"><path d="M4 10a2 2 0 1 0 4 0a2 2 0 0 0 -4 0"/><path d="M6 4v4"/><path d="M6 12v8"/><path d="M10 16a2 2 0 1 0 4 0a2 2 0 0 0 -4 0"/><path d="M12 4v10"/><path d="M12 18v2"/><path d="M16 7a2 2 0 1 0 4 0a2 2 0 0 0 -4 0"/><path d="M18 4v1"/><path d="M18 9v11"/></svg>
<svg viewBox="0 0 24 24"><path d="M12 12m-9 0a9 9 0 1 0 18 0a9 9 0 1 0 -18 0"/><path d="M9 12l2 2l4 -4"/></svg>
</span></div>
</div>
""", unsafe_allow_html=True)

def popups(items):
    n = time.time_ns()
    html = f"<style>@keyframes p{n}{{0%{{transform:scale(0);opacity:0}}20%{{transform:scale(1.3);opacity:1}}35%,80%{{transform:scale(1);opacity:1}}100%{{transform:scale(1);opacity:0}}}}</style>"
    for i, (text, x, y) in enumerate(items):
        html += (f'<div style="position:fixed;left:{x}%;top:{y}%;z-index:9999;pointer-events:none;opacity:0;'
                 f'background:#FFFDF8;border:2px solid #C9A24B;border-radius:30px;padding:6px 14px;font-size:22px;'
                 f'color:#0F3D33;animation:p{n} 3s {i*0.2}s forwards">{text}</div>')
    st.markdown(html, unsafe_allow_html=True)

def settle():
    n = time.time_ns()
    st.markdown(f"<style>@keyframes s{n}{{0%{{transform:scale(.6);opacity:0}}70%{{transform:scale(1.05)}}100%{{transform:scale(1);opacity:1}}}}"
                f'[data-testid="stMetric"],[data-testid="stDataFrame"]{{animation:s{n} .8s ease-out}}</style>', unsafe_allow_html=True)

ICONS = {"clean_name": "🧽", "normalize_phone": "📱", "lowercase_email": "✉️", "blank_invalid_email": "🧹",
         "standardize_city": "🏙️", "standardize_date": "📅", "remove_duplicates": "🗑️"}

def get_setting(name, default=None):
    try:
        if name in st.secrets:
            return st.secrets[name]
    except Exception:
        pass
    return os.getenv(name, default)

MODEL = get_setting("GROQ_MODEL", "openai/gpt-oss-20b")

def ask_ai(prompt_file, payload):
    key = get_setting("GROQ_API_KEY")
    if not key:
        raise ValueError("GROQ_API_KEY not found in .env or Streamlit Secrets.")
    with open(os.path.join(os.path.dirname(__file__), "prompts", prompt_file), encoding="utf-8") as f:
        system = f.read()
    res = Groq(api_key=key).chat.completions.create(
        model=MODEL,
        temperature=0,
        reasoning_effort="low",
        messages=[{"role": "system", "content": system},
                  {"role": "user", "content": json.dumps(payload)}],
    )
    text = res.choices[0].message.content or ""
    data = json.loads(text[text.find("{"):text.rfind("}") + 1])
    if not isinstance(data, dict):
        raise ValueError("AI returned invalid output.")
    return data

def analyse(df):
    # only small column samples are sent, never the whole file
    samples = {c: df.loc[invalid_mask(df[c], c), c].drop_duplicates().head(6).tolist()
               for c in REQUIRED[1:]}
    stats = profile(df).to_dict("records")
    dups = int(duplicate_mask(df).sum())

    rules = ask_ai("rules.txt", {"profile": stats, "duplicate_rows": dups, "samples": samples,
                                 "allowed_fixes": list(FIXES)}).get("rules", [])
    rules = {r["fix"]: r for r in rules if isinstance(r, dict) and r.get("fix") in FIXES}
    if not rules:
        raise ValueError("AI returned no usable cleaning rules. Please try again.")

    cities = sorted(c for c in df["city"].unique() if c.strip())[:60]
    mapping = ask_ai("city.txt", {"cities": cities}).get("mapping", {}) if cities else {}
    if not isinstance(mapping, dict):
        mapping = {}
    mapping = {k: v.strip() for k, v in mapping.items() if k in cities and isinstance(v, str) and v.strip()}

    report = ask_ai("report.txt", {"rows": len(df), "duplicate_rows": dups, "profile": stats}).get("report", "")
    return rules, mapping, str(report)

file = st.file_uploader("Upload your CSV file", type=["csv"])
if file is None:
    st.stop()

# reset old results when a different file is uploaded
if st.session_state.get("file_id") != file.file_id:
    st.session_state.clear()
    st.session_state.file_id = file.file_id
    st.session_state.new_file = True

try:
    df = load_csv(file)
except ValueError as e:
    st.error(str(e))
    st.stop()

if st.session_state.pop("new_file", False):
    popups([("📄 File uploaded!", 70, 12), ("🔍 Checking your data", 72, 22)])

st.subheader("Dataset Preview")
st.dataframe(df)
st.subheader("Data Quality Profile")
a, b, c = st.columns(3)
a.metric("Rows", len(df))
b.metric("Duplicate rows", int(duplicate_mask(df).sum()))
c.metric("Quality score", f"{quality_score(df)}%")
st.dataframe(profile(df), hide_index=True)
for col in df.columns:
    if (df[col].str.strip() == "").all():
        st.warning(f"Column '{col}' is completely empty.")

if st.button("Get AI suggestions"):
    try:
        with st.spinner("Asking AI..."):
            st.session_state.result = analyse(df)
            st.session_state.pop("cleaned", None)
    except json.JSONDecodeError:
        st.error("AI returned invalid JSON. Please try again.")
    except Exception as e:
        st.error(f"AI request failed: {e}")

if "result" not in st.session_state:
    st.stop()
rules, city_map, report = st.session_state.result

st.subheader("Report in plain language")
st.write(report or "No report returned.")

st.subheader("Approve the cleaning rules")
approved = []

for fix in FIXES:  # fixed, safe order; duplicates last
    if fix not in rules:
        continue
    rule = rules[fix]
    column = FIXES[fix][0]
    is_on = st.session_state.get(f"ok_{fix}", False)
    with st.expander(f"{column}: {rule.get('issue', fix)}", expanded=True):
        st.json({k: rule.get(k, "") for k in ["column", "issue", "fix", "example_before", "example_after"]})
        if fix == "standardize_city":
            st.dataframe(pd.DataFrame(city_map.items(), columns=["before", "after"]), hide_index=True)
        changes = apply_rule(df, fix, city_map)[1]  # preview only
        st.write(f"Preview (computed by pandas): {len(changes)} change(s)")
        if changes:
            if is_on:
                # approved -> show ALL before/after changes
                key = f"prev_{fix}_on"
                with st.container(key=key):
                    st.dataframe(pd.DataFrame(changes), hide_index=True)
                st.caption(f"✅ All {len(changes)} before → after changes will be applied")
            else:
                with st.container(key=f"prev_{fix}_off"):
                    st.dataframe(pd.DataFrame(changes).head(5), hide_index=True)
        if st.checkbox("Approve this rule", key=f"ok_{fix}"):
            approved.append(fix)

if st.button("Apply approved rules"):
    if not approved:
        st.warning("Approve at least one rule first.")
        st.session_state.pop("cleaned", None)
    else:
        popups([("🧹", 8, 18), ("✨", 85, 20), ("<s>Madras</s> Chennai", 28, 30), ("🫧", 72, 42),
                ("<s>ARUN</s> Arun", 6, 55), ("🧽", 82, 62), ("✨", 45, 68), ("🗑️ Duplicates out", 55, 80), ("🧹", 18, 82)])
        settle()
        cleaned, log = df, []
        for fix in approved:
            cleaned, changes = apply_rule(cleaned, fix, city_map)
            log += changes
        for fix in rules:
            if fix not in approved:
                log.append({"record_id": "-", "column": FIXES[fix][0], "rule": fix,
                            "before": "-", "after": "REJECTED by user"})
        st.session_state.cleaned = (cleaned, pd.DataFrame(log), list(approved))

if "cleaned" in st.session_state:
    cleaned, log, used = st.session_state.cleaned
    if used != approved:
        st.info("Approvals changed. Click 'Apply approved rules' again.")
        st.stop()
    st.subheader("Result")
    a, b, c = st.columns(3)
    a.metric("Rows before", len(df))
    b.metric("Rows after", len(cleaned))
    c.metric("Quality score", f"{quality_score(cleaned)}%",
             f"{quality_score(cleaned) - quality_score(df):+.1f}")
    st.dataframe(cleaned)
    st.dataframe(log, hide_index=True)
    st.download_button("Download cleaned CSV", cleaned.to_csv(index=False), "cleaned_contacts.csv", "text/csv")
    st.download_button("Download cleaning log", log.to_csv(index=False), "cleaning_log.csv", "text/csv")
