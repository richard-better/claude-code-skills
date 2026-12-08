"""Tests for the health-records skill's scripts, run the way an agent runs them: `uv run <script>`.

Run: uv run --with pytest --with pymupdf==1.26.5 --with pyyaml==6.0.3 pytest tests/health-records
All data is synthetic.
"""

import csv
import hashlib
import json
import os
import subprocess
import tempfile
from pathlib import Path

import pytest

import healthkb_fixture
from make_pdfs import make_all

SCRIPTS = Path(__file__).resolve().parents[2] / "skills" / "health-records" / "scripts"
LAB = "documents/2025-03-14_lab_example-lab.md"
LETTER = "documents/2025-05-02_discharge_riverside.md"
ENV = os.environ | {"HEALTHKB_SNAPSHOT": str(healthkb_fixture.write(Path(tempfile.mkdtemp()) / "snapshot.json"))}


def run(script: str, *args, check=True) -> subprocess.CompletedProcess:
    p = subprocess.run(["uv", "run", "-q", str(SCRIPTS / script), *map(str, args)],
                       capture_output=True, text=True, env=ENV)
    if check and p.returncode != 0:
        raise AssertionError(f"{script} {args} exited {p.returncode}\n{p.stdout}\n{p.stderr}")
    return p


def doc(records: Path, rel: str, **fm) -> None:
    fields = dict(date="2025-03-14", type="lab", provider="Example Lab", title="Labs", language="hu",
                  source=Path(rel).with_suffix(".pdf").name, sha256=hashlib.sha256(rel.encode()).hexdigest(), extraction="text",
                  summary="Synthetic.")
    fields.update(fm)
    path = records / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    head = "\n".join(f"{k}: {v}" for k, v in fields.items())
    path.write_text(f"---\n{head}\n---\n\n# Body\n", encoding="utf-8")
    path.with_suffix(".pdf").write_bytes(b"%PDF-1.7\n")


def stage(path: Path, rows: list[dict]) -> Path:
    cols = ["original_name", "name", "specimen", "loinc", "value", "unit", "ref_range", "flag", "date", "source", "note"]
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for r in rows:
            w.writerow({"date": "2025-03-14", "source": LAB, **r})
    return path


def markers(records: Path) -> list[dict]:
    with (records / "markers.csv").open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


# ---------------------------------------------------------------- extract.py


@pytest.fixture(scope="module")
def extracted(tmp_path_factory):
    root = tmp_path_factory.mktemp("extract")
    files = make_all(root / "inbox")
    p = run("extract.py", root / "inbox", "--out", root / "work", check=False)
    metas = {Path(m["file"]).name: m for m in
             (json.loads(f.read_text()) for f in (root / "work").glob("*/meta.json"))}
    return root, files, p, metas


def test_text_pdf_keeps_hungarian_and_expands_ligatures(extracted):
    root, files, _, metas = extracted
    meta = metas[files["lab"].name]
    assert [p["verdict"] for p in meta["pages"]] == ["text", "text"]
    work = Path(meta["dir"])
    p1 = (work / "page-001.txt").read_text()
    p2 = (work / "page-002.txt").read_text()
    assert "Glükóz" in p1 and "6,4" in p1 and "Összkoleszterin" in p1
    assert "fl" in p2 and "ﬂ" not in p2
    assert not list(work.glob("*.png"))


def test_scan_gets_a_page_image(extracted):
    _, files, _, metas = extracted
    page = metas[files["scan"].name]["pages"][0]
    assert page["verdict"] == "scan" and page["chars"] == 0
    assert (Path(metas[files["scan"].name]["dir"]) / page["image"]).stat().st_size > 10_000


def test_text_with_large_image_gets_both(extracted):
    _, files, _, metas = extracted
    page = metas[files["mixed"].name]["pages"][0]
    assert page["verdict"] == "text+image" and "image" in page


def test_bad_pdfs_fail_without_stopping_the_batch(extracted):
    _, files, p, metas = extracted
    assert p.returncode == 1
    assert "encrypted" in p.stdout and files["corrupt"].name in p.stdout
    assert "same file as" in p.stdout
    assert set(metas) == {files["lab"].name, files["scan"].name, files["mixed"].name}


def test_records_flag_skips_known_pdfs(extracted, tmp_path):
    root, files, _, metas = extracted
    records = tmp_path / "records"
    doc(records, LAB, sha256=f'"{metas[files["lab"].name]["sha256"]}"')
    p = run("extract.py", files["lab"], files["scan"], "--out", tmp_path / "work", "--records", records)
    assert "already in records" in p.stdout
    assert [d.name.split("-")[0] for d in (tmp_path / "work").iterdir()] == ["scan0001"]


def test_list_names_new_pdfs_and_writes_nothing(extracted, tmp_path):
    root, files, _, metas = extracted
    records = tmp_path / "records"
    doc(records, LAB, sha256=f'"{metas[files["lab"].name]["sha256"]}"')
    p = run("extract.py", root / "inbox", "--list", "--records", records, check=False)
    assert p.returncode == 1  # the encrypted and corrupt PDFs
    new = [line.split()[1] for line in p.stdout.splitlines() if line.startswith("new ")]
    assert sorted(Path(n).name for n in new) == sorted([files["scan"].name, files["mixed"].name])
    assert f"1 page  sha256 {metas[files['scan'].name]['sha256']}" in p.stdout
    assert "already in records" in p.stdout and "encrypted" in p.stdout
    assert list(tmp_path.iterdir()) == [records]


# ---------------------------------------------------------------- records.py merge


@pytest.fixture
def records(tmp_path):
    r = tmp_path / "records"
    doc(r, LAB)
    doc(r, LETTER, date="2025-05-02", type="discharge", language="en")
    return r


def test_merge_names_codes_and_flags(records, tmp_path):
    rows = stage(tmp_path / "rows.csv", [
        {"original_name": "Glükóz", "value": "6.4", "unit": "mmol/l", "ref_range": "3.9-6.0", "flag": "H"},
        {"original_name": "Fehérvérsejtszám (A)", "value": "5.9", "unit": "Giga/L", "ref_range": "4.4-12.4"},
        {"original_name": "Vörösvérsejtszám (A3)", "value": "4.3", "unit": "Tera/L", "ref_range": "4.5-5.9", "flag": "L"},
        {"original_name": "MCV", "value": "78.1", "unit": "fl", "ref_range": "80.0-95.0"},
        {"original_name": "Glucose", "value": "110", "unit": "mg/dL", "ref_range": "70-99", "date": "2024-01-02"},
        {"original_name": "TSH", "value": "2.1", "unit": "mU/L"},
        {"original_name": "Hematokrit", "value": "41", "unit": "percent"},
        {"original_name": "Non-HDL", "value": "3.1", "unit": "mmol/l"},
    ])
    p = run("records.py", "merge", records, rows)
    got = {(m["name"], m["date"]): m for m in markers(records)}
    assert got[("Glucose", "2025-03-14")]["loinc"] == "14749-6"
    assert got[("Glucose", "2024-01-02")]["loinc"] == "2345-7"
    assert got[("WBC", "2025-03-14")]["loinc"] == "6690-2"
    assert got[("RBC", "2025-03-14")]["loinc"] == "789-8"
    assert got[("RBC", "2025-03-14")]["original_name"] == "Vörösvérsejtszám (A3)"
    # the flag is the report's own; a range that disagrees is a note
    assert got[("Glucose", "2025-03-14")]["flag"] == "H" and got[("RBC", "2025-03-14")]["flag"] == "L"
    assert got[("MCV", "2025-03-14")]["flag"] == "" and got[("Glucose", "2024-01-02")]["flag"] == ""
    assert "report flag none but value/range say L" in p.stdout
    assert [m["name"] for m in markers(records)] == ["Glucose", "Glucose", "Hematocrit", "MCV", "Non-HDL cholesterol", "RBC", "TSH", "WBC"]
    assert got[("Non-HDL cholesterol", "2025-03-14")]["loinc"] == "70204-3"
    assert "does not fit" not in p.stdout and "cannot read" not in p.stdout


def test_merge_is_idempotent_and_replaces_by_source(records, tmp_path):
    first = stage(tmp_path / "a.csv", [
        {"original_name": "Ferritin", "value": "18", "unit": "ug/l", "ref_range": "20-250"},
        {"original_name": "Gluocse", "name": "Glucose", "value": "6.4", "unit": "mmol/l"},
    ])
    run("records.py", "merge", records, first)
    before = (records / "markers.csv").read_text()
    run("records.py", "merge", records, first)
    assert (records / "markers.csv").read_text() == before

    fixed = stage(tmp_path / "b.csv", [
        {"original_name": "Ferritin", "value": "16", "unit": "ug/l", "ref_range": "20-250"},
    ])
    run("records.py", "merge", records, fixed)
    assert [(m["name"], m["value"]) for m in markers(records)] == [("Ferritin", "16")]


def test_merge_rejects_bad_rows_and_writes_nothing(records, tmp_path):
    rows = stage(tmp_path / "rows.csv", [
        {"original_name": "Ferritin", "value": "18", "unit": "ug/l"},
        {"original_name": "Glükóz", "value": "6,4", "unit": "mmol/l"},
        {"original_name": "Mystery marker", "value": "3"},
        {"original_name": "CRP", "value": "2", "date": "14.03.2025"},
        {"original_name": "CRP", "value": "2", "source": "documents/missing.md"},
        {"original_name": "CRP", "value": "2", "flag": "+"},
        {"original_name": "Ferritin", "value": "18", "unit": "mmol/L", "source": LETTER},
        {"original_name": "Ly", "value": "0.3"},
    ])
    p = run("records.py", "merge", records, rows, check=False)
    assert p.returncode == 1
    for needle in ("decimal comma", "blood label at unit '' is unknown", "YYYY-MM-DD", "not a document", "flag '+'",
                   "blood label at unit 'mmol/L' is unknown", "could be Lymphocytes or Lymphocytes %", "records.py search"):
        assert needle in p.stdout
    assert not (records / "markers.csv").exists()


def test_merge_learns_aliases(records, tmp_path):
    run("records.py", "merge", records, stage(tmp_path / "a.csv", [
        {"original_name": "Lp(a) frakció", "name": "Lipoprotein(a)", "value": "41", "unit": "mg/dl"},
    ]))
    assert "Lp(a) frakció,blood,mg/dl,Lipoprotein(a)" in (records / "aliases.csv").read_text()
    run("records.py", "merge", records, stage(tmp_path / "b.csv", [
        {"original_name": "LP(A) FRAKCIO", "value": "38", "unit": "mg/dl", "source": LETTER, "date": "2025-05-02"},
    ]))
    assert [m["name"] for m in markers(records)] == ["Lipoprotein(a)", "Lipoprotein(a)"]
    assert markers(records)[0]["loinc"] == "10835-7"


def test_merge_keeps_every_document_row_and_trends_count_repeats_once(records, tmp_path):
    run("records.py", "merge", records, stage(tmp_path / "a.csv", [
        {"original_name": "CRP", "value": "86", "unit": "mg/L", "date": "2025-05-02"},
        {"original_name": "WBC", "value": "13.2", "unit": "G/l", "date": "2025-05-02"},
        {"original_name": "CRP", "value": "40", "unit": "mg/L", "date": "2025-05-03"},
        {"original_name": "CRP", "value": "40", "unit": "mg/L", "date": "2025-05-03"},
        {"original_name": "CRP", "value": "40", "unit": "mg/L", "date": "2025-05-04"},
        {"original_name": "Fehérje", "specimen": "urine", "value": "negatív", "date": "2025-05-03"},
    ]))
    p = run("records.py", "merge", records, stage(tmp_path / "b.csv", [
        {"original_name": "CRP", "value": "86", "unit": "mg/l", "date": "2025-05-02", "source": LETTER},
        {"original_name": "WBC", "value": "13.8", "unit": "x10^9/L", "date": "2025-05-02", "source": LETTER},
        {"original_name": "CRP", "value": "40", "unit": "mg/L", "date": "2025-05-03", "source": LETTER},
        {"original_name": "CRP", "value": "40", "unit": "mg/L", "date": "2025-05-04", "flag": "H", "source": LETTER},
        {"original_name": "Fehérje", "specimen": "urine", "value": "Negatív", "date": "2025-05-03", "source": LETTER},
    ]))
    assert "more than one document" in p.stdout and "different values" in p.stdout
    assert len(markers(records)) == 11
    assert run("records.py", "table", records, "--name", "urine").stdout.count("2025-05-03") == 1  # case is not a difference
    table = run("records.py", "table", records, "--name", "crp").stdout
    # two draws in one report both stay, and a copy that differs in its flag is not a repeat
    assert table.count("86") == 1 and table.count("40 (2025-05-03)") == 2 and "40 H (2025-05-04)" in table
    run("records.py", "index", records)
    assert "| 5 (1 flagged) |" in (records / "index.md").read_text()  # the letter's own rows

    # correcting the lab report must not lose the letter's copy of the value
    run("records.py", "merge", records, stage(tmp_path / "c.csv", [
        {"original_name": "CRP", "value": "88", "unit": "mg/L", "date": "2025-05-02"},
    ]))
    assert {(m["value"], m["source"]) for m in markers(records) if m["date"] == "2025-05-02" and m["name"] == "CRP"} == {
        ("88", LAB), ("86", LETTER)}


def test_clear_empties_a_document(records, tmp_path):
    run("records.py", "merge", records, stage(tmp_path / "a.csv", [
        {"original_name": "CRP", "value": "2", "unit": "mg/L"}]))
    # a mistyped path or column header must not wipe or drop anything
    (tmp_path / "typo.csv").write_text(f"original_name,value,date,source,notes\nCRP,3,2025-03-14,{LAB},x\n")
    for bad, needle in ((tmp_path / "missing.csv", "no such file"), (tmp_path / "typo.csv", "['notes']")):
        p = run("records.py", "merge", records, bad, "--clear", LAB, check=False)
        assert p.returncode == 1 and needle in p.stdout and len(markers(records)) == 1
    run("records.py", "merge", records, stage(tmp_path / "empty.csv", []), "--clear", f"./{LAB}")
    assert markers(records) == []


def test_equivalent_source_paths_replace_and_outside_paths_fail(records, tmp_path):
    run("records.py", "merge", records, stage(tmp_path / "a.csv", [
        {"original_name": "CRP", "value": "2", "unit": "mg/L"}]))
    run("records.py", "merge", records, stage(tmp_path / "b.csv", [
        {"original_name": "CRP", "value": "3", "unit": "mg/L", "source": f"./documents/../{LAB}"}]))
    assert [(m["value"], m["source"]) for m in markers(records)] == [("3", LAB)]
    (records / "notes.md").write_text("x")
    p = run("records.py", "merge", records, stage(tmp_path / "c.csv", [
        {"original_name": "CRP", "value": "3", "source": "notes.md"}]), check=False)
    assert p.returncode == 1 and "not a document" in p.stdout


def test_name_override_corrects_local_alias(records, tmp_path):
    run("records.py", "merge", records, stage(tmp_path / "a.csv", [
        {"original_name": "Gyulladás", "name": "CRP", "value": "2", "unit": "mg/L"}]))
    p = run("records.py", "merge", records, stage(tmp_path / "b.csv", [
        {"original_name": "Gyulladás", "name": "hs-CRP", "value": "2", "unit": "mg/L"}]))
    assert "alias changed" in p.stdout
    assert (records / "aliases.csv").read_text().splitlines()[1:] == ["Gyulladás,blood,mg/L,hs-CRP"]
    run("records.py", "merge", records, stage(tmp_path / "c.csv", [
        {"original_name": "Gyulladás", "value": "2", "unit": "mg/L", "source": LETTER, "date": "2025-05-02"}]))
    assert {m["name"] for m in markers(records)} == {"hs-CRP"}


def test_the_report_flag_is_kept_and_a_disagreeing_range_noted(records, tmp_path):
    p = run("records.py", "merge", records, stage(tmp_path / "a.csv", [
        {"original_name": "CRP", "value": "5", "unit": "mg/L", "ref_range": "<5"},
        {"original_name": "Kálium", "value": "3.5", "unit": "mmol/L", "ref_range": ">3.5"},
        {"original_name": "Ferritin", "value": "20", "unit": "ug/l", "ref_range": "20-250"},
        {"original_name": "GGT", "value": "55", "unit": "U/l", "ref_range": "<=55"},
        {"original_name": "Gamma-GT", "value": "60", "unit": "U/L", "ref_range": "- 50"},
        {"original_name": "HDL koleszterin", "value": "0.9", "unit": "mmol/L", "ref_range": "1.04 -"},
        {"original_name": "Hemoglobin", "value": "150", "unit": "g/l", "ref_range": "140-175", "flag": "L"},
        {"original_name": "C-reaktív protein", "value": "80", "unit": "mg/L", "ref_range": "20-250", "flag": "HH"},
        {"original_name": "Ferritin", "value": "80", "unit": "ug/L", "ref_range": "20-250", "flag": "A", "source": LETTER},
    ]))
    said = {line.split("(")[1].split(")")[0]: line.split("report flag ")[1].split(";")[0]
            for line in p.stdout.splitlines() if "value/range say" in line}
    assert said == {"CRP": "none but value/range say H", "Kálium": "none but value/range say L",
                    "Gamma-GT": "none but value/range say H", "HDL koleszterin": "none but value/range say L",
                    "Hemoglobin": "L but value/range say none", "C-reaktív protein": "HH but value/range say none",
                    "Ferritin": "A but value/range say none"}
    assert [m["flag"] for m in markers(records) if m["name"] == "Hemoglobin"] == ["L"]


def test_mixed_units_and_ranges_stay_attached_to_each_value(records, tmp_path):
    run("records.py", "merge", records, stage(tmp_path / "a.csv", [
        {"original_name": "Kreatinin", "value": "1.0", "unit": "mg/dL", "ref_range": "0.7-1.2", "date": "2024-01-01"},
        {"original_name": "Kreatinin", "value": "88", "unit": "µmol/l", "ref_range": "59-104"},
    ]))
    path = records / "markers.csv"  # rows from before healthkb may have no code; the name finds the molar mass
    path.write_text(path.read_text().replace("2160-0", "").replace("14682-9", ""))
    run("records.py", "index", records)
    # earlier results show in the latest unit, through the molar mass between mass and moles
    assert "| Creatinine | 88 | µmol/l | 59-104 | 2025-03-14 | 88.4 (2024-01-01, printed 1.0 mg/dL) |" in (records / "index.md").read_text()
    assert "Creatinine" not in run("records.py", "check", records).stdout
    table = run("records.py", "table", records).stdout
    assert "1.0 mg/dL (2024-01-01, ref 0.7-1.2); 88 µmol/l (2025-03-14, ref 59-104)" in table


def test_specimen_keeps_urine_and_blood_names_apart(records, tmp_path):
    p = run("records.py", "merge", records, stage(tmp_path / "a.csv", [
        {"original_name": "Bilirubin", "value": "12", "unit": "umol/L"},
        {"original_name": "Bilirubin", "specimen": "urine", "value": "Negatív", "ref_range": "Negatív"},
        {"original_name": "Fehérvérsejt", "specimen": "urine", "value": "0", "unit": "/HPF", "ref_range": "< 4"},
        {"original_name": "Fehérje", "specimen": "Urine", "value": "Negatív"},
        {"original_name": "Vizelet albumin", "name": "Urine albumin", "specimen": "urine", "value": "8", "unit": "mg/L"},
        {"original_name": "Fajsúly", "specimen": "urine", "value": "1015", "unit": "g/L"},  # no unit rules out a gravity
    ]))
    got = {(m["name"], m["loinc"], m["ref_range"]) for m in markers(records)}
    assert got == {("Bilirubin total", "14631-6", ""), ("Urine bilirubin", "1977-8", "Negatív"), ("Urine specific gravity", "5811-5", ""),
                   ("Urine WBC", "105104-4", "< 4"), ("Urine protein", "2887-8", ""), ("Urine albumin", "", "")}
    assert "does not fit" not in p.stdout and "alias added: 'Vizelet albumin' at unit 'mg/L' -> Urine albumin (not a healthkb name)" in p.stdout
    assert (records / "aliases.csv").read_text().splitlines()[1:] == ["Vizelet albumin,urine,mg/L,Urine albumin"]

    # a urine alias never names a blood row, and a name must fit its row's specimen
    p = run("records.py", "merge", records, stage(tmp_path / "b.csv", [
        {"original_name": "Vizelet albumin", "value": "40", "unit": "g/L", "source": LETTER, "date": "2025-05-02"},
        {"original_name": "pH", "name": "pH", "specimen": "urine", "value": "6", "source": LETTER, "date": "2025-05-02"},
        {"original_name": "pH", "name": "Urine pH", "value": "7.4", "source": LETTER, "date": "2025-05-02"},
        {"original_name": "Gomba", "specimen": "vizelet", "value": "0", "source": LETTER, "date": "2025-05-02"},
    ]), check=False)
    assert p.returncode == 1
    assert "is unknown" in p.stdout
    assert "pH is not measured in urine" in p.stdout and "Urine pH is not measured in blood" in p.stdout
    assert "specimen 'vizelet'" in p.stdout


def test_bracketed_abbreviation_names_a_test_only_when_both_parts_agree(records, tmp_path):
    run("records.py", "merge", records, stage(tmp_path / "a.csv", [
        {"original_name": "Kálium (K) (A)", "value": "4.1", "unit": "mmol/L"},
        {"original_name": "Laktát-dehidrogenáz (LDH)", "value": "180", "unit": "U/L"},
        {"original_name": "Monocita # (A)", "value": "0.4", "unit": "Giga/L"},
        {"original_name": "Monocita % (A)", "value": "8.9", "unit": "%"},
    ]))
    assert {m["name"] for m in markers(records)} == {"Potassium", "LDH", "Monocytes", "Monocytes %"}
    p = run("records.py", "merge", records, stage(tmp_path / "b.csv", [
        {"original_name": "Bilirubin (direct)", "value": "4", "unit": "umol/L"}]), check=False)
    assert p.returncode == 1 and "is unknown" in p.stdout


def test_the_unit_picks_count_or_percent_and_scopes_learned_aliases(records, tmp_path):
    p = run("records.py", "merge", records, stage(tmp_path / "a.csv", [
        {"original_name": "Ly", "value": "0.327", "unit": "1"},
        {"original_name": "Ly", "value": "32.7", "unit": "%", "source": LETTER, "date": "2025-05-02"},
        {"original_name": "Lymfocita abszolút értéke", "value": "1.4", "unit": "G/l", "source": LETTER, "date": "2025-05-02"},
        {"original_name": "MXD", "name": "Mixed cells %", "value": "0.072", "unit": "1"},
        {"original_name": "Ferritin", "name": "Ferritin", "value": "18", "unit": "kU/L"},
    ]))
    assert {(m["name"], m["unit"]) for m in markers(records)} == {
        ("Lymphocytes %", "1"), ("Lymphocytes %", "%"), ("Lymphocytes", "G/l"), ("Mixed cells %", "1"), ("Ferritin", "kU/L")}
    assert "healthkb cannot read unit 'kU/L'" in p.stdout
    assert (records / "aliases.csv").read_text().splitlines()[1:] == ["MXD,blood,1,Mixed cells %"]
    p = run("records.py", "merge", records, stage(tmp_path / "b.csv", [
        {"original_name": "MXD", "value": "7.2", "unit": "%", "source": LETTER, "date": "2025-05-02"}]), check=False)
    assert p.returncode == 1 and "is unknown" in p.stdout


def test_one_label_for_two_results_is_not_learned(records, tmp_path):
    p = run("records.py", "merge", records, stage(tmp_path / "a.csv", [
        {"original_name": "Bal karon", "name": "Systolic blood pressure", "value": "115", "unit": "Hgmm"},
        {"original_name": "Bal karon", "name": "Diastolic blood pressure", "value": "78", "unit": "Hgmm"},
        {"original_name": "", "name": "Body weight", "value": "81", "unit": "kg"},  # printed with no label
    ]))
    assert {(m["name"], m["loinc"]) for m in markers(records)} == {
        ("Systolic blood pressure", "8480-6"), ("Diastolic blood pressure", "8462-4"), ("Body weight", "29463-7")}
    assert "not learned" in p.stdout and "does not fit" not in p.stdout and "alias" not in p.stdout
    assert not (records / "aliases.csv").exists()
    # a label learned from one result is dropped once a file shows it names two
    run("records.py", "merge", records, stage(tmp_path / "b.csv", [
        {"original_name": "Jobb karon", "name": "Systolic blood pressure", "value": "118", "unit": "Hgmm", "source": LETTER}]))
    p = run("records.py", "merge", records, stage(tmp_path / "c.csv", [
        {"original_name": "Jobb karon", "name": n, "value": v, "unit": "Hgmm", "source": LETTER}
        for n, v in (("Systolic blood pressure", "118"), ("Diastolic blood pressure", "80"))]))
    assert "its alias is dropped" in p.stdout
    assert (records / "aliases.csv").read_text().splitlines() == ["original_name,specimen,unit,name"]


def test_check_warns_on_units_that_do_not_convert_or_are_missing(records, tmp_path):
    run("records.py", "merge", records, stage(tmp_path / "a.csv", [
        {"original_name": "Hemoglobin", "value": "14.1", "unit": "g/dL"},
        {"original_name": "Hemoglobin", "value": "141", "unit": "g/L", "source": LETTER, "date": "2025-05-02"},
        {"original_name": "Hemoglobin", "value": "139", "unit": "g/l", "date": "2024-01-02"},
        {"original_name": "Hb", "name": "Hemoglobin", "value": "8.6", "unit": "mmol/L", "date": "2023-01-02"},
        {"original_name": "Ferritin", "value": "40", "unit": "ug/l"},
        {"original_name": "Ferritin", "value": "41", "source": LETTER, "date": "2025-05-02"},
        {"original_name": "Vörösvértest", "specimen": "urine", "value": "1", "unit": "/ltr(H)"},
        {"original_name": "Pulzus", "value": "72", "unit": "bpm"},
        {"original_name": "Pulzus", "value": "70", "unit": "/min", "source": LETTER, "date": "2025-05-02"},
    ]))
    rbc = [m for m in markers(records) if m["name"] == "Urine RBC"][0]
    assert rbc["loinc"] == "105107-7" and rbc["unit"] == "/ltr(H)"
    out = run("records.py", "check", records).stdout
    assert [line for line in out.splitlines() if "Hemoglobin" in line] == [
        "warning: Hemoglobin: results in mmol/L do not convert to g/L; compare with care"]
    assert "Ferritin: 1 of 2 results have no unit" in out and "Heart rate" not in out


def test_index_lists_one_unflagged_result_compactly(records, tmp_path):
    run("records.py", "merge", records, stage(tmp_path / "a.csv", [
        {"original_name": "Nyírfa pollen", "name": "Birch pollen IgE", "value": "<0.1", "unit": "kU/L"},
        {"original_name": "FEV1", "value": "6.14", "unit": "L"},
        {"original_name": "FEV1 post", "value": "6.53", "unit": "L", "flag": "H"},
    ]))
    run("records.py", "index", records)
    index = (records / "index.md").read_text()
    assert "Measured once, not flagged (2): Birch pollen IgE <0.1 kU/L (2025-03-14); FEV1 6.14 L (2025-03-14)" in index
    assert "| FEV1 post-bronchodilator | 6.53 H |" in index and "| FEV1 |" not in index


def test_note_is_kept_and_shown(records, tmp_path):
    run("records.py", "merge", records, stage(tmp_path / "a.csv", [
        {"original_name": "LDH", "value": "300", "unit": "U/L", "note": "Tájékoztató adat hemolízis miatt"}]))
    assert markers(records)[0]["note"] == "Tájékoztató adat hemolízis miatt"
    assert "300 (2025-03-14, Tájékoztató adat hemolízis miatt)" in run("records.py", "table", records).stdout


def test_check_names_the_yaml_error_line(records):
    path = records / LAB
    path.write_text(path.read_text().replace("summary: Synthetic.", "summary: CK high: 817"), encoding="utf-8")
    p = run("records.py", "check", records, check=False)
    assert p.returncode == 1
    assert f"{LAB}: frontmatter is not valid YAML at line 10" in p.stdout


def test_labels_and_units_are_read_the_way_healthkb_reads_them():
    import sys
    sys.path.insert(0, str(SCRIPTS))
    from records import clean_unit, label_key
    # what healthkb's labelKey and cleanSpelling return, release 2026-12-08.46293f9
    for printed, key in [
        ('Kreatinin (A)', 'kreatinin'),
        ('** HGB', 'hgb'),
        ('Limfocita #', 'limfocita'),
        ('Kálium (K) (A3)', 'kalium (k)'),
        ('C_reaktív  protein', 'c reaktiv protein'),
        ('  ** Ferritin (A) : ', 'ferritin'),
    ]:
        assert label_key(printed) == key
    for printed, clean in [
        ('mmol/l', 'mmol/L'),
        ('fl', 'fL'),
        ('x10^9/L', '10*9/L'),
        ('10⁹/l', '10*9/L'),
        ('µmol/l', 'umol/L'),
        ('(ml/perc)/1,73 m2', '(mL/perc)/1,73m2'),
        ('kg/m²', 'kg/m2'),
        ('mol/l', 'mol/L'),
        ('Cel', 'Cel'),
        ('/ltr(H)', '/ltr(H)'),
    ]:
        assert clean_unit(printed) == clean


# ---------------------------------------------------------------- index, table, check


def test_index_table_and_check(records, tmp_path):
    (records / "context.md").write_text("# Context\n")
    (records / "panels").mkdir()
    (records / "panels" / "2025-06-01-health-differential.md").write_text("# Panel\n")
    run("records.py", "merge", records, stage(tmp_path / "a.csv", [
        {"original_name": "Ferritin", "value": v, "unit": "ug/l", "ref_range": "20-250", "date": d}
        | ({"flag": "L"} if v == "18" else {})
        for v, d in [("40", "2023-01-01"), ("31", "2024-01-01"), ("18", "2025-03-14")]
    ]))
    run("records.py", "index", records)
    index = (records / "index.md").read_text()
    assert "[context.md](context.md)" in index
    assert "| Ferritin | 18 L | ug/l | 20-250 | 2025-03-14 | 31 (2024-01-01); 40 (2023-01-01) | 3 | 1 |" in index
    assert "(panels/2025-06-01-health-differential.md)" in index
    assert f"]({LETTER})" in index
    doc(records, LAB.replace(".md", "-2.md"))  # a second document of the same date and provider
    run("records.py", "index", records)
    index = (records / "index.md").read_text()
    assert index.index(f"]({LAB})") < index.index(f"]({LAB.replace('.md', '-2.md')})")

    table = run("records.py", "table", records, "--name", "ferr").stdout
    assert "40 (2023-01-01); 31 (2024-01-01); 18 L (2025-03-14)" in table

    p = run("records.py", "check", records)
    assert "documents/2025-05-02_discharge_riverside.md" not in p.stdout  # not a lab document


def test_check_catches_broken_folders(records):
    doc(records, "documents/2025-07-01_lab_other.md", type="bloodwork", sha256=hashlib.sha256(LAB.encode()).hexdigest())
    (records / "documents" / "2025-07-01_lab_other.pdf").unlink()
    p = run("records.py", "check", records, check=False)
    assert p.returncode == 1
    assert "type 'bloodwork'" in p.stdout
    assert "source PDF" in p.stdout
    assert "same PDF extracted twice" in p.stdout
    assert "lab document with no rows" in p.stdout
