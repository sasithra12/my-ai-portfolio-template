"""All counting and cleaning is done here with pandas. The AI never edits rows."""
import re
from datetime import datetime
import pandas as pd

REQUIRED = ["record_id", "full_name", "phone", "email", "city", "signup_date"]
DATE_FORMATS = ["%Y-%m-%d", "%d-%m-%Y", "%d/%m/%Y", "%Y/%m/%d", "%d.%m.%Y", "%d %b %Y", "%d %B %Y", "%b %d, %Y"]
EMAIL_RE = re.compile(r"^[\w.+-]+@[\w-]+(\.[\w-]+)+$")

def load_csv(file):
    try:
        df = pd.read_csv(file, dtype=str, keep_default_na=False)
    except Exception:
        raise ValueError("The file is empty or is not a valid CSV.")
    df.columns = df.columns.str.strip().str.lower()
    missing = [c for c in REQUIRED if c not in df.columns]
    if missing:
        raise ValueError("Missing columns: " + ", ".join(missing))
    if df.empty:
        raise ValueError("The file has headers but no rows.")
    return df

def fix_name(v):
    return " ".join(v.split()).title()

def fix_phone(v):
    d = re.sub(r"\D", "", v)
    if len(d) == 12 and d.startswith("91"): d = d[2:]
    if len(d) == 11 and d.startswith("0"): d = d[1:]
    return d if re.fullmatch(r"[6-9]\d{9}", d) else v

def fix_email_case(v):
    return v.strip().lower()

def fix_email_invalid(v):
    return v if EMAIL_RE.match(v.strip()) else ""

def fix_date(v):
    for f in DATE_FORMATS:
        try:
            return datetime.strptime(v.strip(), f).strftime("%Y-%m-%d")
        except ValueError:
            pass
    return v

# fix code -> (column, function)
FIXES = {
    "clean_name": ("full_name", fix_name),
    "normalize_phone": ("phone", fix_phone),
    "lowercase_email": ("email", fix_email_case),
    "blank_invalid_email": ("email", fix_email_invalid),
    "standardize_city": ("city", None),
    "standardize_date": ("signup_date", fix_date),
    "remove_duplicates": ("all", None),
}

def duplicate_mask(df):
    """Same record ignoring record_id, letter case and extra spaces."""
    key = df.drop(columns="record_id").apply(lambda s: s.str.split().str.join(" ").str.casefold())
    return key.duplicated()

def invalid_mask(s, col):
    filled = s.str.strip() != ""
    if col == "full_name": bad = s != s.map(fix_name)
    elif col == "phone": bad = ~s.str.fullmatch(r"[6-9]\d{9}")
    elif col == "email": bad = ~s.str.fullmatch(EMAIL_RE.pattern) | (s != s.str.lower())
    elif col == "city": bad = s != s.map(fix_name)
    elif col == "signup_date":
        bad = ~s.str.fullmatch(r"\d{4}-\d{2}-\d{2}") | (s != s.map(fix_date))
    else: bad = pd.Series(False, index=s.index)
    return filled & bad

def profile(df):
    return pd.DataFrame([{
        "column": c,
        "missing": int((df[c].str.strip() == "").sum()),
        "invalid_format": int(invalid_mask(df[c], c).sum()),
        "unique": int(df[c].nunique()),
    } for c in df.columns])

def quality_score(df):
    p = profile(df[REQUIRED])
    bad_cells = p["missing"].sum() + p["invalid_format"].sum()
    bad = bad_cells / df[REQUIRED].size + duplicate_mask(df).mean()
    return round(max(0, 1 - bad) * 100, 1)

def apply_rule(df, fix, city_map=None):
    """Returns (new dataframe, list of changes)."""
    out, log = df.copy(), []
    if fix == "remove_duplicates":
        mask = duplicate_mask(out)
        for rid in out.loc[mask, "record_id"]:
            log.append({"record_id": rid, "column": "all", "rule": fix, "before": "row", "after": "removed"})
        return out[~mask].reset_index(drop=True), log
    col, func = FIXES[fix]
    if fix == "standardize_city":
        func = lambda v: (city_map or {}).get(v, v)
    new = out[col].map(func)
    for i in out.index[new != out[col]]:
        log.append({"record_id": out.at[i, "record_id"], "column": col, "rule": fix,
                    "before": out.at[i, col], "after": new[i]})
    out[col] = new
    return out, log
