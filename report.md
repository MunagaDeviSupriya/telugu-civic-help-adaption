# Automatic evaluation (supporting evidence; human review is primary)

| metric | original | improved |
|---|---|---|
| rows | 29 | 271 |
| avg_words | 20.9 | 188.2 |
| telugu_ratio | 0.866 | 0.917 |
| dup_prompts | 0 | 2 |

seed-derived rows (29): 29 rows, avg 178.0 words
generated rows: 242 rows, avg 189.4 words

Platform checklist (AI judge): mean 97.4%; 17 rows below 90% -> review first: [4, 5, 7, 39, 40, 54, 60, 62, 114, 147, 157, 169, 212, 225, 226, 227, 228]

Seed prompts found unchanged in improved file: 29/29. Key-fact retention on those: **37/49 = 75.5%**

Seed facts missing from improved answers:
- ఆధార్ కార్డులో చిరునామా ఎలా మార్చుకోవాలి… -> `myaadhaar.uidai.gov.in`
- ఆధార్‌ను ఆన్‌లైన్‌లో డౌన్‌లోడ్ చేయడం ఎలా… -> `myaadhaar.uidai.gov.in`
- పాన్ కార్డు కోసం ఎలా దరఖాస్తు చేయాలి?… -> `incometax.gov.in`
- ఓటరు జాబితాలో నా పేరు ఉందో లేదో ఎలా చూసు… -> `1950`
- రేషన్ కార్డు కోసం ఎక్కడ దరఖాస్తు చేయాలి?… -> `సచివాలయం`
- డ్రైవింగ్ లైసెన్స్ ఎలా పొందాలి?… -> `sarathi.parivahan.gov.in`
- అత్యవసర పరిస్థితిలో ఏ నంబర్లకు కాల్ చేయా… -> `181`
- జన్ ధన్ ఖాతా ఎలా తెరవాలి?… -> `RuPay`
- నా ఫోన్ పోయింది, ఏం చేయాలి?… -> `ceir.sancharsaathi.gov.in`
- కుల ధృవీకరణ / ఆదాయ ధృవీకరణ పత్రం ఎలా పొం… -> `సచివాలయం`
- ఆదాయపు పన్ను రిటర్న్ (ITR) ఎక్కడ ఫైల్ చే… -> `జూలై 31`
- స్కాలర్‌షిప్ కోసం ఎలా దరఖాస్తు చేయాలి?… -> `scholarships.gov.in`

URLs/numbers in improved answers that are NOT in the seed: **493** (listed in eval/facts_to_verify.csv; each must be checked on an official source).
