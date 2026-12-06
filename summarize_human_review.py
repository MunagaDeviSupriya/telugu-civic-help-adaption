import csv, statistics as st
rows=list(csv.DictReader(open("eval/human_review.csv",encoding="utf-8-sig")))
for m in ["accuracy","fluency","helpfulness"]:
    v=[float(r[f"imp_{m}_1to5"]) for r in rows if r[f"imp_{m}_1to5"].strip()]
    if v: print(f"improved {m}: {st.mean(v):.2f}/5 (n={len(v)})")
bad=[r for r in rows if r["wrong_or_invented_facts"].strip()]
print(f"rows with wrong/invented facts noted: {len(bad)}/{len(rows)}")
