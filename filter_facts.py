"""Quarantine improved rows whose answers contain URLs or phone/helpline numbers that are not on a short
allowlist of well-known official sources. Run: python eval/filter_facts.py
Outputs data/improved_filtered.csv (prompt, completion), eval/quarantined_rows.csv (with reasons), eval/filter_report.md.
The allowlist reflects the author's knowledge and MUST be confirmed on the official sites; quarantined rows may still be fine
(unknown != wrong) and can be restored after checking."""
import csv, re, collections
csv.field_size_limit(10**8)
OK_DOMAINS={"uidai.gov.in","myaadhaar.uidai.gov.in","incometax.gov.in","voters.eci.gov.in","eci.gov.in","passportindia.gov.in",
 "parivahan.gov.in","sarathi.parivahan.gov.in","digilocker.gov.in","cybercrime.gov.in","pmkisan.gov.in","pmjay.gov.in","mudra.org.in",
 "scholarships.gov.in","ceir.sancharsaathi.gov.in","consumerhelpline.gov.in","epfindia.gov.in","pgportal.gov.in","myscheme.gov.in",
 "india.gov.in","pmaymis.gov.in","eshram.gov.in","mygov.in","rbi.org.in","pmsvanidhi.mohua.gov.in","sspensions.ap.gov.in"}
OK_NUMS={"1930","112","100","101","108","181","1098","1950","1915","14555","1947","155261","011-24300606","1800-115-526","1091","104"}
URL=re.compile(r"(?:https?://)?(?:www\.)?([a-z0-9-]+(?:\.[a-z0-9-]+)*\.(?:gov\.in|nic\.in|org\.in|co\.in|in|org|com))(?:/[^\s)\]*`]*)?",re.I)
NUM=re.compile(r"(?<![\d,.])\d{3,}(?:[-\s]\d{2,})*(?![\d])")
def check(t):
    why=[]
    for d in {m.lower() for m in URL.findall(t)}:
        d=d.removeprefix("www.")
        if d not in OK_DOMAINS: why.append("url:"+d)
    t2=re.sub(r"(?:₹|రూ\.?)\s?[\d,\.]+|[\d,\.]+\s?(?:%|రూపాయ\w*|లక్షల?|కోట్ల?)","",t)
    for n in set(NUM.findall(t2)):
        n=n.strip()
        if re.fullmatch(r"(19|20)\d\d",n) or n in OK_NUMS: continue
        why.append("number:"+n)
    return why
B=list(csv.DictReader(open("data/improved_adaption.csv",encoding="utf-8-sig",newline="")))
keep=[];quar=[];seen=set()
for i,r in enumerate(B,1):
    p=r["prompt"].strip(); c=r["enhanced_completion"].strip(); why=check(c)
    if p in seen: why.append("duplicate_prompt")
    seen.add(p)
    (quar if why else keep).append((i,p,c,why,r.get("expand_row_source","")))
with open("data/improved_filtered.csv","w",newline="",encoding="utf-8-sig") as f:
    w=csv.writer(f); w.writerow(["prompt","completion"])
    for _,p,c,_,_ in keep: w.writerow([p,c])
with open("eval/quarantined_rows.csv","w",newline="",encoding="utf-8-sig") as f:
    w=csv.writer(f); w.writerow(["row","source","reasons","prompt","completion","your_decision_keep_Y/N"])
    for i,p,c,why,s in quar: w.writerow([i,s or "seed",";".join(why),p,c,""])
cnt=collections.Counter(x for _,_,_,why,_ in quar for x in why)
with open("eval/filter_report.md","w",encoding="utf-8") as f:
    f.write(f"# Fact filter\nRaw Adaption output: {len(B)} rows. Kept: {len(keep)}. Quarantined for manual check: {len(quar)}.\n\nMost common flags:\n")
    for k,v in cnt.most_common(40): f.write(f"- {k}: {v}\n")
print(open("eval/filter_report.md",encoding="utf-8").read())
print("seed rows quarantined:",sum(1 for q in quar if not q[4]))
