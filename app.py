"""Telugu civic-help assistant demo (retrieval over the dataset; no API key needed).
Run: pip install streamlit scikit-learn && streamlit run demo/app.py
Switch the dataset in the sidebar to compare original vs Adaption-improved data."""
import csv, os, streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
st.set_page_config(page_title="పౌర సేవల సహాయకుడు", page_icon="🇮🇳")
st.title("పౌర సేవల సహాయకుడు (Telugu Civic Help)")
st.caption("Answers come only from the dataset. Always verify on the official site.")
files={"Original seed":"data/seed_original.csv","Improved + fact-filtered":"data/improved_filtered.csv","Improved (raw Adaption output)":"data/improved_adaption.csv"}
avail={k:v for k,v in files.items() if os.path.exists(v)}
choice=st.sidebar.radio("Dataset",list(avail))
rows=list(csv.DictReader(open(avail[choice],encoding="utf-8-sig")))
cols={c.strip().lower().replace(" ","_"):c for c in rows[0]}
pk=next(cols[k] for k in ["enhanced_prompt","prompt","original_prompt"] if k in cols)
ck=next(cols[k] for k in ["enhanced_completion","completion"] if k in cols)
rows=[r for r in rows if r[ck].strip()]
vec=TfidfVectorizer(analyzer="char_wb",ngram_range=(2,4)).fit([r[pk] for r in rows])
M=vec.transform([r[pk] for r in rows])
q=st.text_input("మీ ప్రశ్న / Your question (Telugu or English)")
if q:
    s=cosine_similarity(vec.transform([q]),M)[0]; i=s.argmax()
    if s[i]<0.15: st.warning("సరైన సమాధానం దొరకలేదు. అధికారిక వెబ్‌సైట్ చూడండి.")
    else:
        st.markdown(f"**సంబంధిత ప్రశ్న:** {rows[i][pk]}"); st.write(rows[i][ck]); st.caption(f"match {s[i]:.2f}")
with st.expander("Sample questions"):
    for r in rows[:6]: st.write("•",r[pk])
