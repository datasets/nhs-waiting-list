"""Build data/waiting-list.csv from NHS England's RTT overview time series (needs openpyxl).

Uses the columns "with estimates for missing data" (NHS England's headline
figures, which fill in trusts that did not report).
"""
import csv, datetime, glob, os, re
import openpyxl

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
A, D = os.path.join(ROOT, "archive"), os.path.join(ROOT, "data")

# output column -> source column index on the "Full Time Series" sheet
COLS = [
    ("waiting_list", 22), ("waiting_list_reported", 21),
    ("median_wait_weeks", 3), ("p92_wait_weeks", 4),
    ("within_18_weeks", 6), ("share_within_18_weeks", 8),
    ("over_18_weeks", 10), ("over_52_weeks", 12), ("over_65_weeks", 16), ("over_78_weeks", 18), ("over_104_weeks", 20),
    ("unique_patients_estimate", 24), ("new_pathways", 38), ("completed_pathways", 41),
]
wb = openpyxl.load_workbook(os.path.join(A, "rtt-overview-timeseries.xlsx"), read_only=True, data_only=True)
ws = wb["Full Time Series"]
rows = [r for r in ws.iter_rows(values_only=True)]
h = next(i for i, r in enumerate(rows) if r[3] == "Median wait (weeks)")
hdr = rows[h]
assert "with estimates" in str(hdr[22]) and "Total waiting" in str(hdr[22]), hdr[22]
assert "% within 18 weeks with estimates" in str(hdr[8]) and "> 52 weeks with estimates" in str(hdr[12])
assert "unique patients" in str(hdr[24]).lower() and "new RTT periods with estimates" in str(hdr[38]) and "with estimates" in str(hdr[41])


def num(v, nd=None):
    if isinstance(v, (int, float)):
        return f"{v:.{nd}f}" if nd is not None else (str(int(round(v))) if float(v).is_integer() or abs(v) > 1000 else str(v))
    return ""


def month_of(v):
    """The month cell: a date, or text such as "* Feb-24" where a footnote marks it."""
    if isinstance(v, datetime.datetime):
        return v.date().replace(day=1)
    m = re.fullmatch(r"\*?\s*([A-Z][a-z]{2})-(\d\d)", str(v or "").strip())
    return datetime.datetime.strptime(f"{m.group(1)} 20{m.group(2)}", "%b %Y").date() if m else None


out = []
for r in rows[h + 1:]:
    month = month_of(r[2])
    if month is None or not isinstance(r[22], (int, float)):
        continue
    rec = [month.isoformat()]
    for name, i in COLS:
        v = r[i]
        if name in ("median_wait_weeks", "p92_wait_weeks"):
            rec.append(num(v, 1))
        elif name == "share_within_18_weeks":
            rec.append(num(v, 4))
        elif name == "unique_patients_estimate":
            rec.append(str(int(round(v * 1_000_000))) if isinstance(v, (int, float)) and v < 100 else num(v))
        else:
            rec.append(str(int(round(v))) if isinstance(v, (int, float)) else "")
    out.append(rec)
# every month present, in order
for a, b in zip(out, out[1:]):
    y, m = map(int, a[0][:7].split("-"))
    assert b[0] == f"{y + m // 12}-{m % 12 + 1:02d}-01", (a[0], b[0])
with open(os.path.join(D, "waiting-list.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["date"] + [n for n, _ in COLS])
    w.writerows(out)
print(len(out), out[0][0], out[-1][0])
