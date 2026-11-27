#!/usr/bin/env python3
"""Turn a KPI table into a short written brief in English and Arabic. Standard library only.

Input CSV columns: kpi, current, previous, target, higher_is_better (yes/no).
Every sentence is built from your numbers. Nothing is invented: no causes, no forecasts.
"""
import argparse, csv, sys

def pct(a, b):
    return None if b == 0 else (a - b) / abs(b) * 100

def fmt(x):
    return f"{x:,.0f}" if abs(x) >= 100 else f"{x:,.1f}".rstrip("0").rstrip(".")

def judge(row):
    cur, prev, tgt = float(row["current"]), float(row["previous"]), float(row["target"])
    up_good = row.get("higher_is_better", "yes").strip().lower() != "no"
    change = pct(cur, prev)
    met = cur >= tgt if up_good else cur <= tgt
    improving = (cur > prev) == up_good if cur != prev else None
    return dict(name=row["kpi"].strip(), cur=cur, prev=prev, tgt=tgt, change=change, met=met, improving=improving, up_good=up_good)

def sentence_en(k):
    ch = "unchanged" if k["improving"] is None else f"{'up' if k['cur'] > k['prev'] else 'down'} {abs(k['change']):.1f}%" if k["change"] is not None else "changed"
    status = "meets" if k["met"] else "misses"
    return f"{k['name']} is {fmt(k['cur'])}, {ch} versus last period. It {status} the target of {fmt(k['tgt'])}."

def sentence_ar(k):
    if k["improving"] is None:
        ch = "دون تغيير"
    elif k["change"] is None:
        ch = "تغيّر"
    else:
        ch = ("ارتفاع" if k["cur"] > k["prev"] else "انخفاض") + f" بنسبة {abs(k['change']):.1f}%"
    status = "يحقق المستهدف" if k["met"] else "لا يحقق المستهدف"
    return f"{k['name']}: {fmt(k['cur'])} ({ch} مقارنة بالفترة السابقة)، وهو {status} ({fmt(k['tgt'])})."

def build(rows, period):
    ks = [judge(r) for r in rows]
    met = [k for k in ks if k["met"]]
    missed = [k for k in ks if not k["met"]]
    worse = [k for k in ks if k["improving"] is False]
    en = [f"# KPI brief: {period}", "", f"{len(met)} of {len(ks)} KPIs meet target."]
    if missed:
        en.append("Below target: " + ", ".join(k["name"] for k in missed) + ".")
    if worse:
        en.append("Moving the wrong way: " + ", ".join(k["name"] for k in worse) + ".")
    en += ["", "## Detail", ""] + [f"- {sentence_en(k)}" for k in ks]
    en += ["", "_This brief states what the numbers show. It does not explain why. Add the reasons yourself before sending._"]
    ar = [f"# ملخص المؤشرات: {period}", "", f"{len(met)} من {len(ks)} مؤشرات تحقق المستهدف."]
    if missed:
        ar.append("دون المستهدف: " + "، ".join(k["name"] for k in missed) + ".")
    if worse:
        ar.append("يتحرك في الاتجاه الخاطئ: " + "، ".join(k["name"] for k in worse) + ".")
    ar += ["", "## التفاصيل", ""] + [f"- {sentence_ar(k)}" for k in ks]
    ar += ["", "_هذا الملخص يعرض ما تقوله الأرقام فقط ولا يفسر الأسباب. أضف الأسباب بنفسك قبل الإرسال._"]
    return "\n".join(en) + "\n", "\n".join(ar) + "\n"

def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("input")
    p.add_argument("--period", default="this period")
    p.add_argument("--out-prefix", default="brief")
    a = p.parse_args()
    with open(a.input, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    en, ar = build(rows, a.period)
    for suffix, text in (("en", en), ("ar", ar)):
        with open(f"{a.out_prefix}.{suffix}.md", "w", encoding="utf-8") as f:
            f.write(text)
    print(f"Wrote {a.out_prefix}.en.md and {a.out_prefix}.ar.md")

if __name__ == "__main__":
    sys.exit(main())
