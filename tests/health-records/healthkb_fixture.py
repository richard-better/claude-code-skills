"""A small healthkb snapshot for the tests, in healthkb's snapshot format, written by hand."""

import json
from pathlib import Path

# name: [(code, specimen, property, units, molar mass)], labels
CODES = {
    "Glucose": ([("14749-6", "blood", "SCnc", ["mmol/L"], 180.16), ("2345-7", "blood", "MCnc", ["mg/dL"], 180.16)],
                ["Glükóz"]),
    "Creatinine": ([("14682-9", "blood", "SCnc", ["umol/L"], 113.12), ("2160-0", "blood", "MCnc", ["mg/dL"], 113.12)],
                   ["Kreatinin"]),
    "WBC": ([("6690-2", "blood", "NCnc", ["10*3/uL"], None)], ["Fehérvérsejtszám"]),
    "RBC": ([("789-8", "blood", "NCnc", ["10*6/uL"], None)], ["Vörösvérsejtszám"]),
    "MCV": ([("787-2", "blood", "EntVol", ["fL"], None)], []),
    "TSH": ([("3016-3", "blood", "ACnc", ["m[IU]/L"], None)], []),
    "Hematocrit": ([("4544-3", "blood", "VFr", ["%"], None)], ["Hematokrit"]),
    "Hemoglobin": ([("718-7", "blood", "MCnc", ["g/dL"], None)], []),
    "Non-HDL cholesterol": ([("70204-3", "blood", "SCnc", ["mmol/L"], None)], ["Non-HDL"]),
    "HDL cholesterol": ([("14646-4", "blood", "SCnc", ["mmol/L"], None)], ["HDL koleszterin"]),
    "Ferritin": ([("2276-4", "blood", "MCnc", ["ng/mL"], None)], []),
    "CRP": ([("1988-5", "blood", "MCnc", ["mg/L"], None)], ["C-reaktív protein"]),
    "hs-CRP": ([("30522-7", "blood", "MCnc", ["mg/L"], None)], []),
    "GGT": ([("2324-2", "blood", "CCnc", ["U/L"], None)], ["Gamma-GT"]),
    "LDH": ([("14804-9", "blood", "CCnc", ["U/L"], None)], ["Laktát-dehidrogenáz"]),
    "Potassium": ([("2823-3", "blood", "SCnc", ["mmol/L"], None)], ["Kálium", "K"]),
    "Lipoprotein(a)": ([("10835-7", "blood", "MCnc", ["mg/dL"], None)], []),
    "Bilirubin total": ([("14631-6", "blood", "SCnc", ["umol/L"], None)], ["Bilirubin"]),
    "pH": ([("11558-4", "blood", "LsCnc", ["[pH]"], None)], []),
    "Lymphocytes": ([("731-0", "blood", "NCnc", ["10*3/uL"], None)], ["Ly", "Lymfocita abszolút értéke"]),
    "Lymphocytes %": ([("736-9", "blood", "NFr", ["%"], None)], ["Ly"]),
    "Monocytes": ([("742-7", "blood", "NCnc", ["10*3/uL"], None)], ["Monocita"]),
    "Monocytes %": ([("744-3", "blood", "NFr", ["%"], None)], ["Monocita %"]),
    "Neutrophils": ([("751-8", "blood", "NCnc", ["10*3/uL"], None)], ["Neut"]),
    "Neutrophils %": ([("770-8", "blood", "NFr", ["%"], None)], ["Neut"]),
    "Urine bilirubin": ([("1977-8", "urine", "PrThr", [], None)], ["Bilirubin"]),
    "Urine WBC": ([("105104-4", "urine", "Naric", ["/[HPF]"], None)], ["Fehérvérsejt"]),
    "Urine RBC": ([("105107-7", "urine", "Naric", ["/[HPF]"], None)], ["Vörösvértest"]),
    "Urine protein": ([("2887-8", "urine", "PrThr", [], None)], ["Fehérje"]),
    "Urine pH": ([("2756-5", "urine", "LsCnc", ["[pH]"], None)], []),
    "Urine specific gravity": ([("5811-5", "urine", "SpGrav", [], None)], ["Fajsúly"]),
    "Systolic blood pressure": ([("8480-6", None, "Pres", ["mm[Hg]"], None)], []),
    "Diastolic blood pressure": ([("8462-4", None, "Pres", ["mm[Hg]"], None)], []),
    "Heart rate": ([("8867-4", None, "NRat", ["/min"], None)], ["Pulzus"]),
    "Body weight": ([("29463-7", None, "Mass", ["kg"], None)], []),
    "FEV1": ([("20150-9", None, "Vol", ["L"], None)], []),
    "FEV1 post-bronchodilator": ([("20155-8", None, "Vol", ["L"], None)], ["FEV1 post"]),
}
FRACTION = ["NFr", "MFr", "VFr", "SFr"]
KINDS = {"substance": ("mol/L", ["SCnc"]), "mass": ("g/L", ["MCnc"]), "count": ("/L", ["NCnc"]),
         "catalytic": ("kat/L", ["CCnc"]), "fraction": ("1", FRACTION), "arbitrary": ("[IU]/L", ["ACnc"]),
         "volume": ("L", ["EntVol", "Vol"])}
UNITS = {  # ucum: (kind, factor to the kind's base unit)
    "mmol/L": ("substance", 1e-3), "mmol/l": ("substance", 1e-3), "umol/L": ("substance", 1e-6),
    "umol/l": ("substance", 1e-6), "nmol/L": ("substance", 1e-9),
    "g/L": ("mass", 1), "g/l": ("mass", 1), "g/dL": ("mass", 10), "mg/dL": ("mass", 1e-2), "mg/dl": ("mass", 1e-2),
    "mg/L": ("mass", 1e-3), "mg/l": ("mass", 1e-3), "ug/L": ("mass", 1e-6), "ug/l": ("mass", 1e-6),
    "ng/mL": ("mass", 1e-6),
    "10*9/L": ("count", 1e9), "10*3/uL": ("count", 1e9), "10*12/L": ("count", 1e12), "10*6/uL": ("count", 1e12),
    "U/L": ("catalytic", 1 / 60e6), "U/l": ("catalytic", 1 / 60e6), "m[IU]/L": ("arbitrary", 1e-3),
    "%": ("fraction", 0.01), "1": ("fraction", 1), "/[HPF]": ("other", None),
    "fL": ("volume", 1e-15), "fl": ("volume", 1e-15), "L": ("volume", 1),
    "mm[Hg]": ("other", None), "/min": ("other", None), "kg": ("other", None), "[pH]": ("other", None),
}
SPELLINGS = {"G/L": "10*9/L", "G/l": "10*9/L", "Giga/L": "10*9/L", "Tera/L": "10*12/L", "mU/L": "m[IU]/L",
             "mIU/L": "m[IU]/L", "Hgmm": "mm[Hg]", "bpm": "/min", "percent": "%", "/HPF": "/[HPF]",
             "/ltr(H)": "/[HPF]"}


def snapshot() -> dict:
    codes = [{"system": "loinc", "code": code, "display": name, "name": name, "specimen": specimen,
              "property": prop, "units": units,
              "molarMass": {"value": mm, "unit": "g/mol", "source": "test"} if mm else None,
              "labels": [{"text": t, "lang": "hu", "source": "test"} for t in labels], "related": []}
             for name, (rows, labels) in CODES.items() for code, specimen, prop, units, mm in rows]
    units = {u: {"kind": kind, "properties": KINDS.get(kind, (None, []))[1],
                 "base": KINDS[kind][0] if factor else None, "factor": factor}
             for u, (kind, factor) in UNITS.items()}
    return {"meta": {"release": "test"}, "codes": codes, "spellings": SPELLINGS,
            "specimens": {s: [] for s in ("blood", "urine", "stool", "csf", "saliva", "semen")},
            "units": units}


def write(path: Path) -> Path:
    path.write_text(json.dumps(snapshot(), ensure_ascii=False), encoding="utf-8")
    return path
