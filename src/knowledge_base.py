"""
Clinical Knowledge Base for HealthGuard AI.
Contains structured data for drug interactions, lab reference ranges,
triage protocols, and ICD-10 codes.
"""

# ─────────────────────────────────────────────
#  DRUG INTERACTION DATABASE
# ─────────────────────────────────────────────

DRUG_DATABASE = {
    "warfarin": {
        "name": "Warfarin",
        "class": "Anticoagulant",
        "interactions": [
            {"drug": "aspirin", "severity": "HIGH", "effect": "Increased bleeding risk; avoid combination or monitor INR closely"},
            {"drug": "ibuprofen", "severity": "HIGH", "effect": "NSAIDs increase anticoagulant effect and GI bleed risk"},
            {"drug": "amiodarone", "severity": "HIGH", "effect": "Amiodarone significantly increases warfarin effect; reduce warfarin dose by 30-50%"},
            {"drug": "fluconazole", "severity": "HIGH", "effect": "Azole antifungals inhibit warfarin metabolism; INR can rise dramatically"},
            {"drug": "rifampin", "severity": "HIGH", "effect": "Rifampin induces CYP2C9; markedly decreases warfarin effect"},
            {"drug": "metronidazole", "severity": "MODERATE", "effect": "Inhibits warfarin metabolism; monitor INR"},
            {"drug": "ciprofloxacin", "severity": "MODERATE", "effect": "May increase anticoagulant effect; monitor INR"},
        ],
        "monitoring": "INR (target 2.0-3.0 for most indications)",
        "reversal": "Vitamin K, Fresh Frozen Plasma, 4-Factor PCC (Kcentra)"
    },
    "metformin": {
        "name": "Metformin",
        "class": "Biguanide (Antidiabetic)",
        "interactions": [
            {"drug": "contrast dye", "severity": "HIGH", "effect": "Hold metformin 48h before/after IV contrast; risk of lactic acidosis"},
            {"drug": "alcohol", "severity": "MODERATE", "effect": "Increased lactic acidosis risk with heavy alcohol use"},
            {"drug": "cimetidine", "severity": "LOW", "effect": "Cimetidine increases metformin levels by ~40%"},
        ],
        "monitoring": "Renal function (eGFR); hold if eGFR <30; caution 30-45",
        "contraindications": ["eGFR < 30", "active/hospitalized heart failure", "hepatic impairment"]
    },
    "lisinopril": {
        "name": "Lisinopril",
        "class": "ACE Inhibitor",
        "interactions": [
            {"drug": "potassium", "severity": "MODERATE", "effect": "ACE inhibitors cause potassium retention; risk of hyperkalemia with K+ supplements or K+-sparing diuretics"},
            {"drug": "spironolactone", "severity": "HIGH", "effect": "Combination can cause severe hyperkalemia; monitor K+ closely"},
            {"drug": "nsaids", "severity": "MODERATE", "effect": "NSAIDs reduce antihypertensive effect and increase renal injury risk"},
            {"drug": "lithium", "severity": "MODERATE", "effect": "ACE inhibitors increase lithium levels; monitor lithium levels"},
            {"drug": "aliskiren", "severity": "HIGH", "effect": "Dual RAAS blockade; avoid in patients with diabetes or eGFR <60"},
        ],
        "monitoring": "Blood pressure, serum potassium, serum creatinine",
        "contraindications": ["Pregnancy (teratogenic)", "History of angioedema", "Bilateral renal artery stenosis"]
    },
    "amiodarone": {
        "name": "Amiodarone",
        "class": "Class III Antiarrhythmic",
        "interactions": [
            {"drug": "warfarin", "severity": "HIGH", "effect": "Inhibits CYP2C9; significantly increases warfarin; reduce dose 30-50%"},
            {"drug": "digoxin", "severity": "HIGH", "effect": "Increases digoxin levels by ~70%; reduce digoxin dose"},
            {"drug": "simvastatin", "severity": "HIGH", "effect": "Increases statin level; limit simvastatin to 20mg/day; risk of myopathy/rhabdomyolysis"},
            {"drug": "metoprolol", "severity": "MODERATE", "effect": "Additive bradycardia and AV block risk"},
            {"drug": "diltiazem", "severity": "HIGH", "effect": "Additive AV node depression; severe bradycardia/heart block risk"},
        ],
        "monitoring": "TFTs (thyroid), LFTs, PFTs, ophthalmologic exam annually; CXR for pulmonary toxicity",
        "half_life": "40-55 days (extremely long)"
    },
    "metoprolol": {
        "name": "Metoprolol",
        "class": "Beta-1 Selective Beta Blocker",
        "interactions": [
            {"drug": "verapamil", "severity": "HIGH", "effect": "Additive AV node blockade; risk of complete heart block and severe bradycardia"},
            {"drug": "diltiazem", "severity": "HIGH", "effect": "Additive bradycardia; avoid IV combination"},
            {"drug": "clonidine", "severity": "MODERATE", "effect": "If clonidine discontinued abruptly, beta blocker can worsen rebound hypertension"},
        ],
        "monitoring": "Heart rate (hold if HR < 60), blood pressure",
        "contraindications": ["Cardiogenic shock", "Decompensated heart failure", "Severe bradycardia/heart block"]
    },
    "furosemide": {
        "name": "Furosemide (Lasix)",
        "class": "Loop Diuretic",
        "interactions": [
            {"drug": "aminoglycosides", "severity": "HIGH", "effect": "Additive ototoxicity risk"},
            {"drug": "lithium", "severity": "HIGH", "effect": "Sodium depletion increases lithium reabsorption; lithium toxicity risk"},
            {"drug": "digoxin", "severity": "MODERATE", "effect": "Furosemide-induced hypokalemia increases digoxin toxicity risk"},
            {"drug": "nsaids", "severity": "MODERATE", "effect": "NSAIDs reduce diuretic efficacy and increase nephrotoxicity risk"},
        ],
        "monitoring": "Electrolytes (K+, Na+, Mg2+), renal function, fluid balance"
    },
    "aspirin": {
        "name": "Aspirin",
        "class": "NSAID / Antiplatelet",
        "interactions": [
            {"drug": "warfarin", "severity": "HIGH", "effect": "Synergistic bleeding risk; use only when benefit clearly outweighs risk"},
            {"drug": "clopidogrel", "severity": "MODERATE", "effect": "Dual antiplatelet increases bleeding risk; used intentionally post-ACS/stent"},
            {"drug": "ibuprofen", "severity": "MODERATE", "effect": "Ibuprofen may block aspirin's antiplatelet effect if taken before aspirin"},
            {"drug": "methotrexate", "severity": "HIGH", "effect": "Aspirin reduces methotrexate clearance; risk of methotrexate toxicity"},
        ],
    },
    "ciprofloxacin": {
        "name": "Ciprofloxacin",
        "class": "Fluoroquinolone Antibiotic",
        "interactions": [
            {"drug": "antacids", "severity": "MODERATE", "effect": "Divalent cations chelate ciprofloxacin; take 2h before or 6h after"},
            {"drug": "warfarin", "severity": "MODERATE", "effect": "May increase INR; monitor closely"},
            {"drug": "tizanidine", "severity": "HIGH", "effect": "Ciprofloxacin dramatically increases tizanidine levels; contraindicated"},
            {"drug": "theophylline", "severity": "HIGH", "effect": "Inhibits theophylline metabolism; toxicity risk"},
        ],
        "black_box": "Tendinitis and tendon rupture, peripheral neuropathy, CNS effects, QT prolongation"
    }
}


def get_drug_interaction(drug_name: str) -> dict | None:
    return DRUG_DATABASE.get(drug_name.lower().strip(), None)


# ─────────────────────────────────────────────
#  LAB REFERENCE RANGES
# ─────────────────────────────────────────────

LAB_REFERENCE = {
    "wbc": {
        "name": "White Blood Cell Count (WBC)",
        "normal_range": "4.5 – 11.0 × 10³/µL",
        "low_concern": "< 4.5 (Leukopenia) – consider infection, bone marrow suppression, autoimmune",
        "high_concern": "> 11.0 (Leukocytosis) – consider infection, inflammation, stress response, leukemia",
        "critical_low": "< 2.0 – severe leukopenia, consider isolation precautions",
        "critical_high": "> 30.0 – consider leukemia workup, sepsis",
        "unit": "× 10³/µL"
    },
    "rbc": {
        "name": "Red Blood Cell Count (RBC)",
        "normal_range": "Male: 4.7–6.1, Female: 4.2–5.4 × 10⁶/µL",
        "low_concern": "Anemia evaluation: iron studies, B12/folate, reticulocyte count",
        "high_concern": "Polycythemia: consider secondary causes (hypoxia, EPO), JAK2 mutation if primary",
        "unit": "× 10⁶/µL"
    },
    "hemoglobin": {
        "name": "Hemoglobin (Hgb/Hb)",
        "normal_range": "Male: 13.5–17.5 g/dL | Female: 12.0–16.0 g/dL",
        "low_concern": "< 12 (Female) / < 13.5 (Male) – anemia; classify by MCV",
        "high_concern": "> 17.5 (Male) / > 16 (Female) – polycythemia, dehydration",
        "critical_low": "< 7.0 g/dL – consider transfusion (symptomatic)",
        "transfusion_threshold": "Generally < 7 g/dL (asymptomatic); < 8 g/dL (cardiac disease)",
        "unit": "g/dL"
    },
    "hgb": {
        "name": "Hemoglobin (Hgb/Hb)",
        "normal_range": "Male: 13.5–17.5 g/dL | Female: 12.0–16.0 g/dL",
        "low_concern": "< 12 (Female) / < 13.5 (Male) – anemia; classify by MCV",
        "critical_low": "< 7.0 g/dL – consider transfusion threshold",
        "unit": "g/dL"
    },
    "platelets": {
        "name": "Platelet Count",
        "normal_range": "150,000 – 400,000 /µL",
        "low_concern": "< 150,000 (Thrombocytopenia) – assess for bleeding risk",
        "high_concern": "> 400,000 (Thrombocytosis) – reactive vs. essential thrombocythemia",
        "critical_low": "< 50,000 – high bleeding risk; avoid invasive procedures",
        "critical_very_low": "< 10,000 – spontaneous bleeding risk; platelet transfusion indicated",
        "heparin_note": "Drop > 50% from baseline while on heparin → consider HIT",
        "unit": "/µL"
    },
    "sodium": {
        "name": "Serum Sodium (Na+)",
        "normal_range": "136 – 145 mEq/L",
        "low_concern": "< 136 (Hyponatremia) – assess volume status, urine sodium/osmolality",
        "high_concern": "> 145 (Hypernatremia) – free water deficit, assess mental status",
        "critical_low": "< 120 – severe hyponatremia; risk of seizures, herniation",
        "critical_high": "> 160 – severe hypernatremia; assess neurological status",
        "correction_note": "⚠️ Correct hyponatremia slowly (≤ 8-10 mEq/L per 24h) to avoid osmotic demyelination syndrome",
        "unit": "mEq/L"
    },
    "potassium": {
        "name": "Serum Potassium (K+)",
        "normal_range": "3.5 – 5.0 mEq/L",
        "low_concern": "< 3.5 (Hypokalemia) – risk of arrhythmia; replete with KCl",
        "high_concern": "> 5.0 (Hyperkalemia) – assess renal function, medications, EKG changes",
        "critical_low": "< 2.5 – severe hypokalemia; IV repletion + cardiac monitoring",
        "critical_high": "> 6.0 – severe hyperkalemia; EKG stat, consider calcium gluconate, insulin/dextrose",
        "ekg_changes": "Peaked T waves → prolonged PR → wide QRS → sine wave pattern → VF",
        "unit": "mEq/L"
    },
    "creatinine": {
        "name": "Serum Creatinine (Cr)",
        "normal_range": "Male: 0.74–1.35 mg/dL | Female: 0.59–1.04 mg/dL",
        "low_concern": "Low creatinine: low muscle mass, malnutrition",
        "high_concern": "Elevated: impaired renal clearance; calculate eGFR",
        "critical_high": "> 4.0 – severe renal impairment; nephrology consult",
        "note": "Acute rise > 0.3 mg/dL within 48h or > 1.5x baseline in 7 days = Acute Kidney Injury (KDIGO)",
        "aki_staging": "Stage 1: ×1.5–1.9 baseline | Stage 2: ×2.0–2.9 | Stage 3: ×3.0 or > 4.0 mg/dL",
        "unit": "mg/dL"
    },
    "bun": {
        "name": "Blood Urea Nitrogen (BUN)",
        "normal_range": "7 – 20 mg/dL",
        "high_concern": "> 20 – dehydration, high protein intake, GI bleed, renal failure",
        "bun_cr_ratio": "BUN:Creatinine > 20:1 suggests pre-renal; < 10:1 suggests intrinsic renal or post-renal",
        "unit": "mg/dL"
    },
    "glucose": {
        "name": "Blood Glucose",
        "normal_range": "Fasting: 70–99 mg/dL | Random: 70–140 mg/dL",
        "low_concern": "< 70 (Hypoglycemia) – diaphoresis, tremor, confusion; treat immediately",
        "high_concern": "> 140 (Hyperglycemia) – impaired fasting glucose 100–125, DM ≥ 126",
        "critical_low": "< 40 – severe hypoglycemia; IV dextrose (D50) stat",
        "critical_high": "> 400 – assess for DKA/HHS; check anion gap, ketones, osmolality",
        "inpatient_target": "Inpatient target typically 140–180 mg/dL per ADA guidelines",
        "unit": "mg/dL"
    },
    "troponin": {
        "name": "Troponin I / Troponin T (High-Sensitivity)",
        "normal_range": "hs-TnI: < 19–52 ng/L (lab-specific) | Conventional TnI: < 0.04 ng/mL",
        "interpretation": "Any elevation above 99th percentile = myocardial injury",
        "ami_pattern": "Rising/falling pattern with at least one value above 99th percentile + symptoms = NSTEMI or STEMI",
        "rise_definition": "Significant rise: > 20% change in serial values (0h and 3h or 0h and 6h)",
        "non_ischemic_causes": ["Sepsis", "PE", "Myocarditis", "Heart failure", "Renal failure", "Cardioversion"],
        "unit": "ng/L (hs-Troponin) or ng/mL (conventional)"
    },
    "inr": {
        "name": "International Normalized Ratio (INR)",
        "normal_range": "0.8 – 1.2 (not on anticoagulation)",
        "therapeutic_ranges": {
            "afib_dvt_pe": "2.0 – 3.0",
            "mechanical_heart_valve": "2.5 – 3.5",
        },
        "high_concern": "> 3.0 (supratherapeutic) – assess bleeding risk; consider holding warfarin",
        "critical_high": "> 5.0 – high bleeding risk; consider Vitamin K reversal",
        "reversal": "Vitamin K 2.5–5mg PO (non-urgent) or IV (urgent); 4-Factor PCC for emergent reversal",
        "unit": "ratio"
    },
    "pt": {
        "name": "Prothrombin Time (PT)",
        "normal_range": "11 – 13.5 seconds",
        "note": "Measures extrinsic pathway (Factors I, II, V, VII, X); calculated as INR",
        "unit": "seconds"
    },
    "ptt": {
        "name": "Partial Thromboplastin Time (PTT) / aPTT",
        "normal_range": "25 – 35 seconds",
        "therapeutic_heparin": "60 – 100 seconds (1.5–2.5x normal) for UFH anticoagulation",
        "high_concern": "> 100 seconds – risk of bleeding; assess heparin dose",
        "note": "Measures intrinsic pathway; used to monitor UFH (unfractionated heparin)",
        "unit": "seconds"
    },
    "tsh": {
        "name": "Thyroid Stimulating Hormone (TSH)",
        "normal_range": "0.4 – 4.0 mIU/L",
        "low_concern": "< 0.4 (suppressed) – hyperthyroidism or exogenous thyroid hormone; check free T4/T3",
        "high_concern": "> 4.0 (elevated) – hypothyroidism; check free T4",
        "critical": "TSH < 0.01 with elevated T3/T4: thyroid storm risk; TSH > 20: severe hypothyroidism",
        "unit": "mIU/L"
    },
    "hba1c": {
        "name": "Hemoglobin A1c (HbA1c)",
        "normal_range": "< 5.7%",
        "prediabetes": "5.7 – 6.4%",
        "diabetes": "≥ 6.5%",
        "treatment_target": "ADA target: < 7% for most patients; < 8% for elderly/frail",
        "corresponds_to": "7% ≈ avg glucose 154 mg/dL | 8% ≈ 183 mg/dL | 9% ≈ 212 mg/dL",
        "unit": "%"
    },
    "ldl": {
        "name": "Low-Density Lipoprotein (LDL-C)",
        "normal_range": "< 100 mg/dL (general) | < 70 mg/dL (high cardiovascular risk)",
        "optimal": "< 70 mg/dL for ASCVD or very high risk",
        "borderline_high": "130 – 159 mg/dL",
        "high": "160 – 189 mg/dL",
        "very_high": "≥ 190 mg/dL – consider familial hypercholesterolemia",
        "unit": "mg/dL"
    },
    "hdl": {
        "name": "High-Density Lipoprotein (HDL-C)",
        "normal_range": "Male: > 40 mg/dL | Female: > 50 mg/dL",
        "protective": "> 60 mg/dL – cardioprotective",
        "low": "< 40 (Male) / < 50 (Female) – independent cardiovascular risk factor",
        "unit": "mg/dL"
    },
    "albumin": {
        "name": "Serum Albumin",
        "normal_range": "3.5 – 5.0 g/dL",
        "low_concern": "< 3.5 (Hypoalbuminemia) – malnutrition, liver disease, nephrotic syndrome, inflammation",
        "critical_low": "< 2.0 – affects drug binding (e.g., phenytoin, warfarin)",
        "note": "Corrected Ca = Measured Ca + 0.8 × (4 – albumin)",
        "unit": "g/dL"
    },
    "calcium": {
        "name": "Serum Calcium (Total)",
        "normal_range": "8.5 – 10.5 mg/dL",
        "low_concern": "< 8.5 (Hypocalcemia) – Chvostek/Trousseau sign, tetany, QT prolongation",
        "high_concern": "> 10.5 (Hypercalcemia) – 'Bones, stones, groans, moans'",
        "critical_low": "< 7.0 – severe; IV calcium gluconate",
        "critical_high": "> 13.0 – hypercalcemic crisis; aggressive IV fluids + bisphosphonates",
        "unit": "mg/dL"
    },
    "alt": {
        "name": "Alanine Aminotransferase (ALT)",
        "normal_range": "7 – 56 U/L",
        "high_concern": "> 3× ULN – hepatocellular injury; assess for hepatitis, medications, alcohol",
        "critical_high": "> 1000 U/L – acute hepatocellular necrosis; consider viral hepatitis, ischemic hepatitis",
        "unit": "U/L"
    },
    "ast": {
        "name": "Aspartate Aminotransferase (AST)",
        "normal_range": "10 – 40 U/L",
        "ast_alt_ratio": "AST:ALT > 2:1 suggests alcoholic liver disease; < 1:1 suggests nonalcoholic causes",
        "unit": "U/L"
    }
}


def get_lab_reference(lab_name: str) -> dict | None:
    return LAB_REFERENCE.get(lab_name.lower().strip(), None)


# ─────────────────────────────────────────────
#  TRIAGE PROTOCOLS
# ─────────────────────────────────────────────

TRIAGE_PROTOCOLS = {
    "esi": {
        "name": "Emergency Severity Index (ESI) v4",
        "levels": {
            "ESI-1 (RESUSCITATION)": {
                "description": "Requires immediate life-saving intervention",
                "examples": ["Cardiac arrest", "Respiratory arrest", "Severe respiratory distress", "Unresponsive", "Active seizure", "BP < 70 systolic with shock signs"],
                "response": "Immediate physician and team response; continuous monitoring"
            },
            "ESI-2 (EMERGENT)": {
                "description": "High risk situation, confused/disoriented/lethargic, or severe pain/distress",
                "examples": ["Chest pain with ECG changes", "Stroke symptoms (FAST)", "Severe sepsis", "New-onset neurological deficits", "Acute abdomen"],
                "response": "Physician evaluation within 10 minutes"
            },
            "ESI-3 (URGENT)": {
                "description": "Stable vital signs but requires ≥ 2 resources",
                "examples": ["Moderate abdominal pain", "Back pain", "Complex laceration", "Pneumonia", "UTI with fever"],
                "response": "Physician evaluation within 30 minutes"
            },
            "ESI-4 (LESS URGENT)": {
                "description": "Stable, requires 1 resource",
                "examples": ["Simple laceration", "Mild pain", "Upper respiratory infection", "Ear pain"],
                "response": "Physician evaluation within 1 hour"
            },
            "ESI-5 (NON-URGENT)": {
                "description": "Stable, requires no resources (exam only)",
                "examples": ["Prescription refill", "Minor rash", "Suture removal"],
                "response": "Physician evaluation within 2 hours"
            }
        },
        "danger_signs": [
            "SpO2 < 92% on room air",
            "HR > 150 or < 40 bpm",
            "SBP < 90 or > 220 mmHg",
            "Temp > 40°C (104°F) or < 35°C (95°F)",
            "RR > 30 or < 8",
            "GCS < 14",
            "Altered mental status"
        ]
    },
    "sepsis": {
        "name": "Sepsis-3 Screening (qSOFA + SOFA)",
        "qsofa_criteria": {
            "description": "≥2 qSOFA = high risk for sepsis",
            "criteria": [
                "Altered mentation (GCS < 15)",
                "Respiratory rate ≥ 22/min",
                "Systolic BP ≤ 100 mmHg"
            ]
        },
        "sepsis_definition": "Suspected infection + SOFA score increase ≥ 2",
        "septic_shock": "Sepsis + vasopressor requirement + lactate > 2 mmol/L despite adequate resuscitation",
        "hour1_bundle": [
            "Measure lactate (if ≥ 2, remeasure within 2h)",
            "Blood cultures before antibiotics (2 sets)",
            "Broad-spectrum antibiotics within 1 hour",
            "30 mL/kg crystalloid IV bolus for hypotension or lactate ≥ 4",
            "Vasopressors if hypotension persists after fluid"
        ]
    },
    "stroke": {
        "name": "Acute Stroke Protocol (FAST + Cincinnati)",
        "fast_screen": {
            "F": "Face drooping",
            "A": "Arm weakness",
            "S": "Speech difficulty",
            "T": "Time to call 911 / activate stroke team"
        },
        "time_targets": {
            "Door-to-CT": "≤ 25 minutes",
            "Door-to-tPA": "≤ 60 minutes",
            "Door-to-puncture (thrombectomy)": "≤ 90 minutes"
        }
    }
}


def get_triage_protocol(protocol_name: str) -> dict | None:
    return TRIAGE_PROTOCOLS.get(protocol_name.lower().strip(), None)


# ─────────────────────────────────────────────
#  ICD-10 CODE LOOKUP
# ─────────────────────────────────────────────

ICD10_CODES = {
    "hypertension": {"code": "I10", "description": "Essential (primary) hypertension", "category": "Circulatory"},
    "type 2 diabetes": {"code": "E11.9", "description": "Type 2 diabetes mellitus without complications", "category": "Endocrine"},
    "type 1 diabetes": {"code": "E10.9", "description": "Type 1 diabetes mellitus without complications", "category": "Endocrine"},
    "atrial fibrillation": {"code": "I48.91", "description": "Unspecified atrial fibrillation", "category": "Circulatory"},
    "heart failure": {"code": "I50.9", "description": "Heart failure, unspecified", "category": "Circulatory"},
    "pneumonia": {"code": "J18.9", "description": "Pneumonia, unspecified organism", "category": "Respiratory"},
    "sepsis": {"code": "A41.9", "description": "Sepsis, unspecified organism", "category": "Infection"},
    "acute kidney injury": {"code": "N17.9", "description": "Acute kidney failure, unspecified", "category": "Genitourinary"},
    "stroke": {"code": "I63.9", "description": "Cerebral infarction, unspecified", "category": "Neurological"},
    "myocardial infarction": {"code": "I21.9", "description": "Acute myocardial infarction, unspecified", "category": "Circulatory"},
    "copd": {"code": "J44.1", "description": "COPD with acute exacerbation", "category": "Respiratory"},
    "asthma": {"code": "J45.901", "description": "Unspecified asthma, uncomplicated", "category": "Respiratory"},
    "uti": {"code": "N39.0", "description": "Urinary tract infection, site not specified", "category": "Genitourinary"},
    "dvt": {"code": "I82.409", "description": "Acute DVT of unspecified deep veins of unspecified lower extremity", "category": "Circulatory"},
    "pe": {"code": "I26.99", "description": "Other pulmonary embolism without acute cor pulmonale", "category": "Circulatory"},
    "anemia": {"code": "D64.9", "description": "Anemia, unspecified", "category": "Blood"},
    "anxiety": {"code": "F41.9", "description": "Anxiety disorder, unspecified", "category": "Mental Health"},
    "depression": {"code": "F32.9", "description": "Major depressive disorder, single episode, unspecified", "category": "Mental Health"},
    "chest pain": {"code": "R07.9", "description": "Chest pain, unspecified", "category": "Symptoms"},
    "shortness of breath": {"code": "R06.00", "description": "Dyspnea, unspecified", "category": "Symptoms"},
}

COMMON_CONDITIONS = list(ICD10_CODES.keys())


def get_icd10_info(condition: str) -> dict | None:
    return ICD10_CODES.get(condition.lower().strip(), None)