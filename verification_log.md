# Verification log (6 Dec 2026)

Method: URLs/numbers that were not in the seed were quarantined (`eval/quarantined_rows.csv`). We searched the web for the helplines that appeared in the most rows and restored rows where every flagged item was confirmed AND the row content looked on-topic and consistent. Everything not confirmed stays out of `data/improved_filtered.csv`. Unknown does not mean wrong.

## Confirmed
- PM-Kisan helplines 155261, 011-24300606, 1800-115-526, 011-23381092 / 011-23382401 (multiple news pages and an official-style helpline page, Aug 2026).
- PM SVANidhi toll-free 1800 11 1979 (same digits as "1800-111-979"): nulm.gov.in newsletter and MoHUA-related pages.
- e-Shram helpdesk 14434 / 1800-889-6811 and register.eshram.gov.in: eshram.gov.in/helpdesk and PIB documents.

## Found wrong or inconsistent (kept out)
- `mynaadhaar.uidai.gov.in` (typo; real: myaadhaar.uidai.gov.in), `ceir.sancharkaari.gov.in` (real: ceir.sancharsaathi.gov.in), `esham.gov.in` (typo), placeholder numbers 123456789012 / 1234 / 0000, a Tamil Nadu site (tnpds.gov.in) in a Telugu-state answer.
- Gas booking row gives the same IVRS number 7718955555 for Indane, HP and Bharat Gas (not credible).
- PM SVANidhi row with both Rs 10,000 and Rs 15,000 first-loan amounts (current MoHUA FAQ says first tranche up to Rs 15,000): row 67 removed.
- Income Tax: the official help page (incometax.gov.in) lists 1800 103 0025 / 1800 419 0025 for e-filing; 1800-180-1961 appears only on a secondary site as the general "Aaykar Sampark Kendra" line, so rows using it as an ITR helpline stay out.
- Row "PM Kisan eligibility" (found in the review sample) invented a 10,000 sq ft land limit: removed. Automatic filters cannot catch errors like this.

## Not verified (remain quarantined)
Most state portals (Telangana/AP), 14558, 14404, 14405, 14440, 1100, 1075, 15100, 1073 and others. See `eval/quarantined_rows.csv`.

## Script check
3 rows dropped for stray Devanagari characters inside Telugu text (`eval/dropped_script_check.csv`).
