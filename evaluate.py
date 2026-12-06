"""Compare original vs Adaption-improved dataset. Usage:
python eval/evaluate.py data/seed_original.csv data/improved_adaption.csv [--sample 10]
Column names are matched case-insensitively (enhanced_prompt / enhanced completion / original prompt ...).
Outputs eval/report.md, eval/human_review.csv, eval/facts_to_verify.csv"""
import csv, re, sys, random, statistics as st
csv.field_size_limit(10**8)
def load(p):
    with open(p,encoding="utf-8-sig",newline="") as f: return list(csv.DictReader(f))
def norm(s): return re.sub(r"[\s_]+"," ",s.strip().lower())
def pick(rows, names, required=True):
    cols={norm(c):c for c in rows[0]}
    for n in names:
        if norm(n) in cols: return cols[norm(n)]
    if required: raise SystemExit(f"none of {names} found in columns {list(rows[0])}")
def script_ratio(t):
    te=len(re.findall(r"[\u0C00-\u0C7F]",t)); la=len(re.findall(r"[A-Za-z]",t))
    return te/max(te+la,1)
URL=re.compile(r"(?:https?://)?(?:www\.)?[a-z0-9-]+(?:\.[a-z0-9-]+)*\.(?:gov\.in|nic\.in|org\.in|co\.in|in|org|com)(?:/[^\s)]*)?",re.I)
NUM=re.compile(r"(?<![\d,.])\d{3,}(?:[-\s]?\d{2,})*(?![\d])")
def main():
    a,b=sys.argv[1],sys.argv[2]
    n=int(sys.argv[sys.argv.index("--sample")+1]) if "--sample" in sys.argv else 10
    A,B=load(a),load(b)
    ap=pick(A,["prompt","original prompt"]); ac=pick(A,["completion","original completion"])
    bp=pick(B,["prompt","original prompt","enhanced prompt"]); bc=pick(B,["enhanced completion","completion"])
    ep=pick(B,["enhanced prompt"],required=False)
    for r in B:
        if ep and r[ep].strip(): r[bp]=r[ep]
    src=pick(B,["expand row source"],required=False)
    cs=pick(B,["checklist total score"],required=False); cm=pick(B,["checklist max score"],required=False)
    facts={r["prompt"].strip():r["must_contain"].split("|") for r in load("eval/seed_facts.csv")}
    def stats(rows,pc,cc):
        comp=[r[cc] for r in rows if r[cc].strip()]
        return dict(rows=len(rows),avg_words=round(st.mean(len(c.split()) for c in comp),1),
                    telugu_ratio=round(st.mean(script_ratio(c) for c in comp),3),
                    dup_prompts=len(rows)-len({r[pc].strip() for r in rows}))
    sa,sb=stats(A,ap,ac),stats(B,bp,bc)
    byp={}
    for r in B:
        k=r[bp].strip()
        if k not in byp or (src and not r[src].strip()): byp[k]=r[bc]
    hit=tot=0; missing=[]; matched=0
    for r in A:
        req=facts.get(r[ap].strip()); resp=byp.get(r[ap].strip())
        if not req or resp is None: continue
        matched+=1
        for t in req:
            tot+=1
            if t in resp: hit+=1
            else: missing.append((r[ap][:40],t))
    rate=hit/tot if tot else float("nan")
    seed_text=" ".join(r[ac] for r in A)
    seed_urls={u.lower().rstrip(".,") for u in URL.findall(seed_text)}
    seed_nums=set(NUM.findall(seed_text))
    new=[]
    for i,r in enumerate(B):
        t=r[bc]
        for u in {x.lower().rstrip(".,") for x in URL.findall(t)}:
            if u not in seed_urls: new.append((i+1,"url",u,r[bp][:50]))
        for x in set(NUM.findall(t)):
            if x not in seed_nums: new.append((i+1,"number",x,r[bp][:50]))
    with open("eval/facts_to_verify.csv","w",newline="",encoding="utf-8-sig") as f:
        w=csv.writer(f); w.writerow(["row","type","value_not_in_seed","prompt_start","verified_Y/N","source_checked"])
        for x in new: w.writerow(list(x)+["",""])
    with open("eval/report.md","w",encoding="utf-8") as f:
        f.write("# Automatic evaluation (supporting evidence; human review is primary)\n\n")
        f.write("| metric | original | improved |\n|---|---|---|\n")
        for k in sa: f.write(f"| {k} | {sa[k]} | {sb[k]} |\n")
        if src:
            for lab,sel in [("seed-derived rows (29)",lambda r:not r[src].strip()),("generated rows",lambda r:r[src].strip())]:
                sub=[r for r in B if sel(r)]
                if sub: f.write(f"\n{lab}: {len(sub)} rows, avg {st.mean(len(r[bc].split()) for r in sub):.1f} words")
            f.write("\n")
        if cs and cm:
            sc=[(int(r[cs])/int(r[cm]),i) for i,r in enumerate(B) if r[cs].strip() and r[cm].strip()]
            low=[i+1 for v,i in sc if v<0.9]
            f.write(f"\nPlatform checklist (AI judge): mean {st.mean(v for v,_ in sc):.1%}; {len(low)} rows below 90% -> review first: {low}\n")
        f.write(f"\nSeed prompts found unchanged in improved file: {matched}/{len(A)}. Key-fact retention on those: **{hit}/{tot} = {rate:.1%}**\n")
        if missing:
            f.write("\nSeed facts missing from improved answers:\n")
            for p,t in missing[:40]: f.write(f"- {p}… -> `{t}`\n")
        f.write(f"\nURLs/numbers in improved answers that are NOT in the seed: **{len(new)}** (listed in eval/facts_to_verify.csv; each must be checked on an official source).\n")
    random.seed(7); idx=random.sample(range(len(B)),min(n,len(B)))
    oc={r[ap].strip():r[ac] for r in A}
    with open("eval/human_review.csv","w",newline="",encoding="utf-8-sig") as f:
        w=csv.writer(f); w.writerow(["prompt","original_completion","improved_completion",
            "imp_accuracy_1to5","imp_fluency_1to5","imp_helpfulness_1to5","orig_accuracy_1to5(if exists)","wrong_or_invented_facts","reviewer_notes"])
        for i in idx: w.writerow([B[i][bp],oc.get(B[i][bp].strip(),""),B[i][bc],"","","","","",""])
    print(open("eval/report.md",encoding="utf-8").read())
main()
