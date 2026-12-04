# Copyright (c) 2026 Martial Systems LLC. All rights reserved.
"""One list of questions for the new-patient dental intake form.

Both the fillable PDF (scripts/build_intake_pdf.py) and the online demo form
(build.py) read this file, so the two options always ask the same things.
Topics only; the wording is original to this demo.
"""

SCALE_LABELS = ("Never", "Rarely", "Sometimes", "Often", "Always")

CONDITIONS = [
    ("diabetes", "Diabetes"), ("high_bp", "High blood pressure"), ("heart", "Heart disease or heart murmur"),
    ("joint_valve", "Artificial joint or heart valve"), ("bleeding", "Bleeding problems or blood thinners"), ("asthma", "Asthma or lung disease"),
    ("thyroid", "Thyroid disease"), ("bone_med", "Osteoporosis or bone medicine"), ("liver", "Hepatitis or liver disease"),
    ("cancer", "Cancer, chemo, or radiation"), ("seizure", "Seizures or epilepsy"), ("pregnant", "Pregnant or nursing"),
]

SYMPTOMS = [
    ("sx_pain", "Toothache"), ("sx_sensitive", "Sensitive to hot or cold"), ("sx_gums", "Bleeding or sore gums"),
    ("sx_loose", "A loose tooth"), ("sx_broken", "A chipped or broken tooth"), ("sx_jaw", "Jaw pain or clicking"),
    ("sx_breath", "Bad breath that won't go away"), ("sx_dry", "Dry mouth"), ("sx_grind", "Grinding or clenching"),
]

DIAGNOSES = [
    ("dx_braces", "Braces or aligners"), ("dx_perio", "Gum treatment or deep cleaning"), ("dx_rct", "Root canal"),
    ("dx_extract", "Tooth removed or wisdom teeth out"), ("dx_crown", "Crowns or bridges"), ("dx_implant", "Dental implants"),
    ("dx_denture", "Dentures or a partial"), ("dx_guard", "Night guard"), ("dx_tmj", "Jaw joint (TMJ) problems"),
    ("dx_numb", "Bad reaction to numbing"), ("dx_gag", "Strong gag reflex"), ("dx_surgery", "Other oral surgery"),
]

ALLERGIES = [
    ("al_penicillin", "Penicillin or other antibiotics"), ("al_latex", "Latex"), ("al_numbing", "Local anesthetic (numbing)"),
    ("al_codeine", "Codeine or other pain medicine"), ("al_nsaid", "Aspirin or ibuprofen"), ("al_metal", "Metals"),
]

COMFORT = [
    ("cf_cold", "Sensitivity to cold or sweet foods"),
    ("cf_bleed", "Gums bleed when you brush or floss"),
    ("cf_food", "Food catches between teeth"),
    ("cf_jaw", "Sore jaw or headache when you wake up"),
    ("cf_dry", "Dry mouth"),
    ("cf_chew", "Chewing on one side to avoid a sore spot"),
    ("cf_nervous", "Feeling nervous before dental visits"),
]
