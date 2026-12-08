#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml==6.0.3"]
# ///
"""Keep a health records folder's markers.csv and index.md.

Usage: uv run records.py <command> <records-dir> [options]

  merge <records> <rows.csv> [--clear <source>]...
                               Validate staged marker rows and merge them into markers.csv.
                               A source's rows replace all earlier rows from that source;
                               --clear empties a source that now has no rows. Writes nothing
                               and exits 1 if any row is invalid.
  index <records>              Regenerate index.md from document frontmatter, markers.csv,
                               context.md and panels/.
  table <records> [--name S]   Print every analyte's full history, oldest first, as Markdown.
  check <records>              Report problems; exits 1 on errors, 0 on warnings only.
  search <words>...            Print healthkb's measurements whose name or labels hold every word.

Names, LOINC codes and units come from healthkb's snapshot: HEALTHKB_SNAPSHOT, a URL or a file.
"""

import argparse
import csv
import io
import json
import os
import re
import sys
import time
import unicodedata
import urllib.request
from collections import defaultdict
from pathlib import Path

import yaml

SNAPSHOT = "https://healthkb.richardb.me/api/v1/snapshot.json"
CACHE = Path.home() / ".cache" / "healthkb"
COLUMNS = ["name", "loinc", "date", "value", "unit", "ref_range", "flag", "original_name", "source", "note"]
FLAGS = {"", "H", "L", "HH", "LL", "A"}
DOC_TYPES = {"lab", "imaging", "discharge", "visit", "pathology", "procedure", "prescription",
             "vaccination", "other"}
DOC_FIELDS = ["date", "type", "provider", "title", "language", "source", "sha256", "extraction",
              "summary"]
ISO_DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
NUMBER = re.compile(r"^(<=|>=|<|>|≤|≥)?\s*(-?\d+(?:\.\d+)?)$")
COMMA_DECIMAL = re.compile(r"\d,\d")
RANGE = re.compile(r"^(-?\d+(?:\.\d+)?)\s*[-–]\s*(-?\d+(?:\.\d+)?)$")
UPTO = re.compile(r"^[-–]\s*(\d+(?:\.\d+)?)$")    # "- 50": at most 50
FROM = re.compile(r"^(-?\d+(?:\.\d+)?)\s*[-–]$")  # "1.04 -": at least 1.04
BOUND = re.compile(r"^(<=|>=|<|>|≤|≥)\s*(-?\d+(?:\.\d+)?)$")
SUPERSCRIPTS = "⁰¹²³⁴⁵⁶⁷⁸⁹"
SPACE = " \t\n\r\u00a0"


# ---------------------------------------------------------------- normalizing


def label_key(s: str) -> str:
    """healthkb's labelKey, step for step: without lab marks ("**", " (A)", "#"), accents or case."""
    s = re.sub(r"^\*+\s*", "", s.strip()).rstrip(SPACE + ":*")
    if re.search(r"\(A\d*\)$", s):
        s = s[:s.rindex("(")].rstrip(SPACE)
    s = s[:-1].rstrip(SPACE) if s.endswith("#") else s
    s = "".join(c for c in unicodedata.normalize("NFKD", s) if not unicodedata.combining(c)).lower()
    return re.sub(r"[\s_\-–]+", " ", s).strip()


def clean_unit(u: str) -> str:
    """healthkb's cleanSpelling: no spaces, u for µ, 10*9 for 10⁹, and the litre as L."""
    u = re.sub(r"^[x×*](?=10)", "", re.sub(r"\s+", "", u).replace("µ", "u").replace("μ", "u"))
    u = re.sub(f"[{SUPERSCRIPTS}]+", lambda m: "".join(str(SUPERSCRIPTS.index(c)) for c in m[0]), re.sub(r"10\^(?=\d)", "10*", re.sub(f"10(?=[{SUPERSCRIPTS}])", "10*", u)))
    return re.sub(r"(?<![^\W\d_])([munpfdk]?)[lL](?![^\W\d_])", lambda m: m[1] + "L", u)


def parse_value(v: str):
    m = NUMBER.match(v.strip())
    if not m:
        return None, None
    return (m.group(1) or ""), float(m.group(2))


def parse_range(r: str):
    """(low, low is strict, high, high is strict); a-b is inclusive, <b and >a are strict."""
    r = r.strip()
    if m := RANGE.match(r):
        return float(m.group(1)), False, float(m.group(2)), False
    if m := UPTO.match(r):
        return None, False, float(m.group(1)), False
    if m := FROM.match(r):
        return float(m.group(1)), False, None, False
    if m := BOUND.match(r):
        op, x = m.group(1), float(m.group(2))
        strict = op in ("<", ">")
        return (None, False, x, strict) if op in ("<", "<=", "≤") else (x, strict, None, False)
    return None


def computed_flag(value: str, ref: str) -> str | None:
    """H or L from a numeric value and range, "" when inside, None when it cannot tell."""
    op, x = parse_value(value)
    rng = parse_range(ref) if ref else None
    if x is None or rng is None or op:
        return None
    lo, lo_strict, hi, hi_strict = rng
    if lo is not None and (x < lo or (lo_strict and x == lo)):
        return "L"
    if hi is not None and (x > hi or (hi_strict and x == hi)):
        return "H"
    return ""


# ---------------------------------------------------------------- loading


def read_csv(path: Path) -> list[dict]:
    if not path.exists():
        return []
    with path.open(newline="", encoding="utf-8") as f:
        return [{k: str(v or "").strip() for k, v in row.items()} for row in csv.DictReader(f)]


def write_csv(path: Path, rows: list[dict], columns: list[str]) -> None:
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=columns, lineterminator="\n", extrasaction="ignore")
    w.writeheader()
    w.writerows(rows)
    path.write_text(buf.getvalue(), encoding="utf-8")


def load_snapshot() -> dict:
    """healthkb's snapshot from HEALTHKB_SNAPSHOT, a URL or a file; a download is kept for a day."""
    src, path = os.environ.get("HEALTHKB_SNAPSHOT", SNAPSHOT), CACHE / "snapshot.json"
    if not src.startswith(("https://", "http://")):
        path = Path(src).expanduser()
    elif not path.is_file() or time.time() - path.stat().st_mtime > 86400:
        try:
            with urllib.request.urlopen(src, timeout=30) as r:
                data = r.read()
            CACHE.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
        except OSError as e:  # an older download still serves
            if not path.is_file():
                sys.exit(f"cannot load healthkb from {src}: {e}; set HEALTHKB_SNAPSHOT to a URL or a file")
    return json.loads(path.read_text(encoding="utf-8"))


class Names:
    """Printed label -> canonical name and LOINC code: the folder's aliases.csv, then healthkb."""

    def __init__(self, records: Path | None = None):
        kb = load_snapshot()
        self.spellings, self.units, self.specimens = kb["spellings"], kb["units"], kb["specimens"]
        self.codes, self.by_label = defaultdict(list), defaultdict(set)
        for c in kb["codes"]:
            self.codes[c["name"]].append(c)
            for text in (c["name"], *(lbl["text"] for lbl in c["labels"])):
                self.by_label[label_key(text)].add(c["name"])
        self.unit_properties = {p for u in self.units.values() for p in u["properties"]}
        self.molar = {c["name"]: c["molarMass"]["value"] for c in kb["codes"] if c["molarMass"]}  # one per name
        self.local_path = records / "aliases.csv" if records else None
        self.local = {self.key(r): r for r in read_csv(self.local_path)} if records else {}
        self.changed = False

    def ucum(self, unit: str) -> str | None:
        """A printed unit as healthkb reads it, or None when it cannot."""
        clean = clean_unit(unit)
        code = self.spellings.get(clean) or self.spellings.get(unit.strip()) or clean
        return code if code in self.units else None

    def unit_key(self, unit: str) -> str:
        """Equal for two spellings of one unit: mg/l and mg/L, ng/mL and ug/L."""
        u = self.units.get(self.ucum(unit) or "")
        return f"{u['factor']:.6g} {u['base']}" if u and u["factor"] else self.ucum(unit) or clean_unit(unit)

    def key(self, row: dict) -> tuple[str, str, str]:
        """What a folder alias is keyed on: specimen, printed label and unit."""
        specimen = (row.get("specimen") or "blood").casefold()
        return specimen, label_key(row.get("original_name", "")), self.unit_key(row.get("unit", ""))

    def fitting(self, name: str, row: dict) -> list[dict]:
        """The name's codes a result in the row's unit and specimen can have: those with a unit it
        converts to. An unread unit fits every code, and none rules out a specific gravity."""
        specimen, u = (row.get("specimen") or "blood").casefold(), self.ucum(row.get("unit", ""))
        def fits(c: dict) -> bool:
            if units := [e for e in c["units"] if e in self.units] if u else []:
                return any((self.units[e]["base"] or e) == (self.units[u]["base"] or u) for e in units)
            return not u or c["property"] not in self.unit_properties or c["property"] in self.units[u]["properties"]
        return [c for c in self.codes.get(name, []) if c["specimen"] in (specimen, None) and fits(c)]

    def resolve(self, row: dict) -> set[str]:
        """The names a row's label can mean: its folder alias, else the healthkb names that fit.
        "Kálium (K)" means what both its parts agree on."""
        if alias := self.local.get(self.key(row)):
            return {alias["name"]}
        label = label_key(row["original_name"])
        found = self.by_label.get(label)
        if not found and (m := re.fullmatch(r"(.+?)\s*\(([^()]+)\)", label)):
            found = self.by_label.get(label_key(m[1]), set()) & self.by_label.get(label_key(m[2]), set())
        return {n for n in found or () if self.fitting(n, row)}

    def loinc(self, name: str, row: dict) -> str:
        """A fitting code, one listing the row's unit first; codes of one name differ only in method."""
        codes = sorted(self.fitting(name, row), key=lambda c: self.ucum(row.get("unit", "")) not in c["units"])
        return codes[0]["code"] if codes else ""

    def convert(self, x: float, unit: str, to: str, name: str) -> float | None:
        """x in `unit` expressed in `to` by unit factors, and between moles and mass by molar mass."""
        a, b = (self.units.get(self.ucum(u) or "") for u in (unit, to))
        if not (a and b and a["factor"] and b["factor"]):
            return None
        x *= a["factor"]
        if a["base"] != b["base"]:
            if {a["kind"], b["kind"]} != {"substance", "mass"} or not self.molar.get(name):
                return None
            x = x * self.molar[name] if a["kind"] == "substance" else x / self.molar[name]
        return x / b["factor"]

    def learn(self, row: dict, name: str) -> None:
        key = self.key(row)
        self.local[key] = {"original_name": row["original_name"], "specimen": key[0], "unit": row.get("unit", ""), "name": name}
        self.changed = True

    def save(self) -> None:
        if self.changed:
            rows = sorted(self.local.items(), key=lambda kv: (kv[0][1], kv[0][2], kv[1]["name"]))
            write_csv(self.local_path, [r for _, r in rows], ["original_name", "specimen", "unit", "name"])


def frontmatter(path: Path) -> tuple[dict | None, str]:
    """The frontmatter, or None and why it cannot be read."""
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return None, "no YAML frontmatter"
    end = text.find("\n---", 4)
    if end < 0:
        return None, "frontmatter has no closing ---"
    try:
        # BaseLoader keeps every value a string: a date stays 2025-03-14, a hash never becomes a number.
        data = yaml.load(text[4:end], Loader=yaml.BaseLoader)
    except yaml.YAMLError as e:
        mark = getattr(e, "problem_mark", None)
        where = f" at line {mark.line + 2}" if mark else ""  # +1 for 0-based, +1 for the opening ---
        problem = getattr(e, "problem", None) or str(e).splitlines()[0]
        return None, f"frontmatter is not valid YAML{where}: {problem}; quote values that hold ': '"
    return (data, "") if isinstance(data, dict) else (None, "frontmatter is not a YAML mapping")


def documents(records: Path) -> list[tuple[Path, dict | None, str]]:
    docs = records / "documents"
    return [(p, *frontmatter(p)) for p in sorted(docs.glob("*.md"))] if docs.is_dir() else []


# ---------------------------------------------------------------- merge


def canonical_source(records: Path, src: str) -> str | None:
    """documents/<file>.md relative to the records folder, or None when it points elsewhere."""
    root = records.resolve()
    p = (root / src).resolve()
    if p.parent != root / "documents" or p.suffix != ".md" or not p.is_file():
        return None
    return p.relative_to(root).as_posix()


def shared_labels(rows: list[dict], names: Names) -> set[tuple[str, str, str]]:
    """Labels one staged file gives two names, such as "Bal karon: 115 / 78 Hgmm"; neither is learned."""
    named = defaultdict(set)
    for r in rows:
        if r.get("name"):
            named[names.key(r)].add(r["name"])
    return {k for k, v in named.items() if len(v) > 1}


def validate(row: dict, n: int, records: Path, names: Names,
             shared: set = frozenset()) -> tuple[dict | None, list[str], list[str]]:
    errors, notes = [], []
    where = f"row {n} ({row.get('original_name') or '?'})"
    for col in ("value", "date", "source") + (() if row.get("name") else ("original_name",)):
        if not row.get(col):
            errors.append(f"{where}: missing {col}")
    if errors:
        return None, errors, notes
    if not ISO_DATE.match(row["date"]):
        errors.append(f"{where}: date {row['date']!r} is not YYYY-MM-DD")
    source = canonical_source(records, row["source"])
    if not source:
        errors.append(f"{where}: source {row['source']} is not a document in {records}/documents")
    for col in ("value", "ref_range"):
        if COMMA_DECIMAL.search(row.get(col, "")):
            errors.append(f"{where}: {col} {row[col]!r} has a decimal comma; write it with a dot")
    flag = row.get("flag", "").upper()
    if flag not in FLAGS:
        errors.append(f"{where}: flag {row['flag']!r} is not one of H, L, HH, LL, A or empty")

    specimen = (row.get("specimen") or "blood").casefold()
    if specimen not in names.specimens:
        return None, errors + [f"{where}: specimen {row['specimen']!r} is not one of {', '.join(names.specimens)}"], notes
    unit, name, key = row.get("unit", ""), row.get("name", ""), names.key(row)
    if name in names.codes and not names.fitting(name, {"specimen": specimen}):
        return None, errors + [f"{where}: {name} is not measured in {specimen}; set the row's specimen or the name"], notes
    found = names.resolve(row) if row.get("original_name") else {name}
    known = next(iter(found)) if len(found) == 1 else None
    if not name:
        if not known:
            what = f"could be {' or '.join(sorted(found))}" if found else "is unknown"
            return None, errors + [f"{where}: {specimen} label at unit {unit!r} {what}; give it a `name` (records.py search)"], notes
        name = known
    elif key in shared:
        dropped = names.local.pop(key, None)
        names.changed |= bool(dropped)
        notes.append(f"{where}: {row['original_name']!r} at unit {unit!r} names several results here; "
                     + ("its alias is dropped" if dropped else "not learned"))
    elif not known or (known != name and key in names.local):
        names.learn(row, name)
        was = f" (was {known})" if known else "" if name in names.codes else " (not a healthkb name)"
        notes.append(f"alias {'changed' if known else 'added'}: {row['original_name']!r} at unit {unit!r} -> {name}{was}")
    elif known != name:
        notes.append(f"{where}: named {name} for this row; healthkb says {known}")
    if unit and not names.ucum(unit):
        notes.append(f"{where}: healthkb cannot read unit {unit!r}; check it, or add its spelling to healthkb")
    elif name in names.codes and not names.fitting(name, row):
        notes.append(f"{where}: unit {unit!r} does not fit {name}; check the name")

    calc = computed_flag(row["value"], row.get("ref_range", ""))
    if calc is not None and flag[:1] != calc:  # HH is H; A names no side, so the note gives it
        notes.append(f"{where}: report flag {flag or 'none'} but value/range say {calc or 'none'}; kept the report's")
    out = dict(row, name=name, loinc=names.loinc(name, row), unit=unit, flag=flag, source=source)
    return (None if errors else out), errors, notes


def merge(records: Path, staged: Path, clear: list[str]) -> int:
    names = Names(records)
    new, notes = [], []
    cleared = {canonical_source(records, src) for src in clear} - {None}
    errors = [f"--clear {src}: not a document in {records}/documents" for src in clear if not canonical_source(records, src)]
    staged_rows = read_csv(staged) if staged.is_file() else []
    if not staged.is_file():
        errors.append(f"{staged}: no such file")
    elif unknown := {str(k) for r in staged_rows for k in r} - set(COLUMNS) - {"specimen"}:
        errors.append(f"unknown columns {sorted(unknown)} ('None' is a row with an unquoted comma)")
    shared = shared_labels(staged_rows, names)
    for n, row in enumerate(staged_rows, start=2):
        out, e, m = validate(row, n, records, names, shared)
        errors += e
        notes += m
        if out:
            new.append(out)
    if errors:
        print("Nothing written. Fix these rows and merge again:")
        print("\n".join(f"  {e}" for e in errors))
        return 1

    path = records / "markers.csv"
    old = read_csv(path)
    sources = {r["source"] for r in new} | cleared
    kept = [r for r in old if r["source"] not in sources]
    replaced = len(old) - len(kept)
    rows = sorted(kept + new, key=lambda r: (r["name"].casefold(), r["date"], r["source"], r["original_name"]))
    write_csv(path, rows, COLUMNS)
    names.save()

    by_day = defaultdict(lambda: defaultdict(set))
    for r in rows:
        by_day[(r["name"], r["date"])][(r["value"].casefold(), names.unit_key(r["unit"]))].add(r["source"])
    shared, conflicts = [], []
    for (n, d), vals in by_day.items():
        if len(vals) > 1:
            conflicts.append(f"{n} on {d}: {sorted(v for v, _ in vals)}")
        for (v, _), srcs in vals.items():
            if len(srcs) > 1 and srcs & sources:
                shared.append(f"{n} {d} {v}: {', '.join(sorted(srcs))}")

    print(f"markers.csv: {len(rows)} rows ({len(new)} from {len(sources)} source(s), {replaced} earlier rows replaced)")
    for title, items in (("Notes", notes),
                         ("Reported by more than one document (kept in each, counted once in trends)", shared),
                         ("Same analyte, same day, different values (check the sources)", conflicts)):
        if items:
            print(f"{title}:")
            print("\n".join(f"  {i}" for i in items))
    return 0


# ---------------------------------------------------------------- reading


def history(records: Path, names: Names) -> dict[str, list[dict]]:
    """Each analyte's results, oldest first. A result several documents report alike (a lab value
    quoted in a discharge letter) counts as often as the one document holding it most."""
    same = defaultdict(lambda: defaultdict(list))
    for r in read_csv(records / "markers.csv"):
        same[(r["name"], r["date"], r["value"].casefold(), names.unit_key(r["unit"]), r["flag"])][r["source"]].append(r)
    out: dict[str, list[dict]] = defaultdict(list)
    for by_source in same.values():
        rows = max(by_source.values(), key=len)
        out[rows[0]["name"]] += rows
    return {k: sorted(v, key=lambda r: r["date"]) for k, v in sorted(out.items(), key=lambda kv: kv[0].casefold())}


def cell(r: dict, with_date=True, unit=False, ref=False, names: Names | None = None, to="") -> str:
    """A result as text; with `names`, in unit `to` when it converts, the printed value after it."""
    op, x = parse_value(r["value"])
    y = names.convert(x, r["unit"], to, r["name"]) if names and unit and x is not None else None
    printed = r["value"] + (f" {r['unit']}" if r["unit"] and (unit or y is not None) else "")
    s = (f"{op}{y:.3g}" if y is not None else printed) + (f" {r['flag']}" if r["flag"] else "")
    extra = ([r["date"]] if with_date else []) + ([f"printed {printed}"] if y is not None else [])
    if ref and r["ref_range"]:
        extra.append(f"ref {r['ref_range']}")
    if r.get("note"):
        extra.append(r["note"])
    return f"{s} ({', '.join(extra)})" if extra else s


def esc(s: str) -> str:
    return str(s).replace("|", "\\|").replace("\n", " ")


def table(records: Path, name: str | None) -> int:
    names = Names(records)
    hist = history(records, names)
    if name:
        hist = {k: v for k, v in hist.items() if label_key(name) in label_key(k)}
    print("| Analyte | LOINC | Unit | Reference | Results, oldest first |")
    print("|---|---|---|---|---|")
    for analyte, rows in hist.items():
        loincs = sorted({r["loinc"] for r in rows if r["loinc"]})
        many_units = len({names.unit_key(r["unit"]) for r in rows}) > 1
        many_refs = len({r["ref_range"] for r in rows}) > 1
        unit = "per result" if many_units else rows[0]["unit"]
        ref = "per result" if many_refs else rows[0]["ref_range"]
        values = "; ".join(cell(r, unit=many_units, ref=many_refs) for r in rows)
        print(f"| {esc(analyte)} | {', '.join(loincs)} | {esc(unit)} | {esc(ref)} | {esc(values)} |")
    return 0


def problems(records: Path, names: Names) -> tuple[list[str], list[str]]:
    errors, warnings = [], []
    docs = documents(records)
    marker_rows = read_csv(records / "markers.csv")
    counts = defaultdict(int)
    for r in marker_rows:
        counts[r["source"]] += 1
    shas = defaultdict(list)
    for path, fm, why in docs:
        rel = path.relative_to(records).as_posix()
        if fm is None:
            errors.append(f"{rel}: {why}")
            continue
        missing = [f for f in DOC_FIELDS if not fm.get(f)]
        if missing:
            errors.append(f"{rel}: frontmatter missing {', '.join(missing)}")
        if fm.get("type") and fm["type"] not in DOC_TYPES:
            errors.append(f"{rel}: type {fm['type']!r} is not one of {', '.join(sorted(DOC_TYPES))}")
        if fm.get("date") and not ISO_DATE.match(str(fm["date"])):
            errors.append(f"{rel}: date {fm['date']!r} is not YYYY-MM-DD")
        if fm.get("source") and not (path.parent / fm["source"]).is_file():
            errors.append(f"{rel}: source PDF {fm['source']} not found next to it")
        if fm.get("sha256"):
            shas[fm["sha256"]].append(rel)
        if fm.get("type") == "lab" and not counts.get(rel):
            warnings.append(f"{rel}: lab document with no rows in markers.csv")
    for rels in shas.values():
        if len(rels) > 1:
            errors.append(f"same PDF extracted twice: {', '.join(rels)}")
    docnames = {p.relative_to(records).as_posix() for p, _, _ in docs}
    for src in sorted(counts):
        if src not in docnames:
            errors.append(f"markers.csv: {counts[src]} rows cite {src}, which does not exist")
    for analyte, rows in history(records, names).items():
        with_unit = [r for r in rows if r["unit"]]
        to = with_unit[-1]["unit"] if with_unit else ""
        if odd := {names.unit_key(r["unit"]): r["unit"] for r in with_unit
                   if names.unit_key(r["unit"]) != names.unit_key(to) and names.convert(1, r["unit"], to, r["name"]) is None}:
            warnings.append(f"{analyte}: results in {', '.join(sorted(odd.values()))} do not convert to {to}; compare with care")
        if with_unit and len(with_unit) < len(rows):
            warnings.append(f"{analyte}: {len(rows) - len(with_unit)} of {len(rows)} results have no unit; check the report")
    return errors, warnings


def check(records: Path) -> int:
    errors, warnings = problems(records, Names(records))
    print("\n".join([f"error: {e}" for e in errors] + [f"warning: {w}" for w in warnings]) or "ok")
    return 1 if errors else 0


def index(records: Path) -> int:
    docs = [(p, fm) for p, fm, _ in documents(records) if fm]
    docs.sort(key=lambda d: (str(d[1].get("date", "")), d[0].stem))
    names = Names(records)
    hist = history(records, names)
    per_doc = defaultdict(lambda: [0, 0])
    for r in read_csv(records / "markers.csv"):
        per_doc[r["source"]][0] += 1
        per_doc[r["source"]][1] += bool(r["flag"])
    errors, warnings = problems(records, names)

    out = ["# Health records index", "",
           "Generated by `records.py index` from each document's frontmatter, `markers.csv`, "
           "`context.md` and `panels/`. Edit those, then regenerate; edits here are lost.", ""]
    ctx = records / "context.md"
    out.append("Owner's context: [context.md](context.md)" if ctx.is_file()
               else "Owner's context: none yet. Write `context.md` with age, sex, conditions, medications with dates, and open questions.")
    out.append("")

    dates = [str(fm["date"]) for _, fm in docs if fm.get("date")]
    span = f", {min(dates)} to {max(dates)}" if dates else ""
    out += [f"## Documents ({len(docs)}{span})", "",
            "| Date | Type | Provider | Document | Summary | Markers |", "|---|---|---|---|---|---|"]
    for path, fm in docs:
        rel = path.relative_to(records).as_posix()
        n, flagged = per_doc.get(rel, (0, 0))
        markers = f"{n} ({flagged} flagged)" if n else ""
        out.append(f"| {fm.get('date', '')} | {fm.get('type', '')} | {esc(fm.get('provider', ''))} | "
                   f"[{esc(fm.get('title') or path.stem)}]({rel}) | {esc(fm.get('summary', ''))} | {markers} |")
    out.append("")

    total = sum(len(v) for v in hist.values())
    # Analytes measured once and never flagged, such as an allergen panel, are listed compactly.
    once = {a: rows[0] for a, rows in hist.items() if len(rows) == 1 and not rows[0]["flag"]}
    out += [f"## Markers ({len(hist)} analytes, {total} results)", "",
            "Latest result per analyte. Every result: `records.py table <records>`, or `markers.csv`.", "",
            "| Analyte | Latest | Unit | Reference | Date | Earlier, newest first | Results | Ever flagged |",
            "|---|---|---|---|---|---|---|---|"]
    for analyte, rows in hist.items():
        if analyte in once:
            continue
        last = rows[-1]
        earlier = "; ".join(cell(r, unit=names.unit_key(r["unit"]) != names.unit_key(last["unit"]), names=names, to=last["unit"])
                            for r in reversed(rows[-4:-1]))
        if len(rows) > 4:
            earlier += "; ..."
        ever = sum(bool(r["flag"]) for r in rows)
        out.append(f"| {esc(analyte)} | {esc(cell(last, False))} | {esc(last['unit'])} | {esc(last['ref_range'])} | "
                   f"{last['date']} | {esc(earlier)} | {len(rows)} | {ever or ''} |")
    out.append("")
    if once:
        out += [f"Measured once, not flagged ({len(once)}): "
                + "; ".join(f"{a} {cell(r, unit=True)}" for a, r in once.items()), ""]

    panels = sorted((records / "panels").glob("*.md")) if (records / "panels").is_dir() else []
    out += ["## Panels", ""]
    out += [f"- [{p.stem}](panels/{p.name})" for p in reversed(panels)] or ["None yet."]
    out.append("")

    if errors or warnings:
        out += ["## Needs attention", ""]
        out += [f"- Error: {esc(e)}" for e in errors] + [f"- {esc(w)}" for w in warnings]
        out.append("")

    (records / "index.md").write_text("\n".join(out), encoding="utf-8")
    print(f"index.md: {len(docs)} documents, {len(hist)} analytes, {total} results, "
          f"{len(errors)} errors, {len(warnings)} warnings")
    return 0


def search(words: list[str]) -> int:
    names = Names()
    keys = [label_key(w) for w in words]
    for name, codes in sorted(names.codes.items()):
        text = label_key(" ".join([name] + [c["display"] for c in codes] + [lbl["text"] for c in codes for lbl in c["labels"]]))
        if all(k in text for k in keys):
            print(f"{name}: " + "; ".join(f"{c['code']} {c['specimen'] or '-'} {' '.join(c['units'])}" for c in codes))
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    m = sub.add_parser("merge")
    m.add_argument("records", type=Path)
    m.add_argument("rows", type=Path)
    m.add_argument("--clear", action="append", default=[], metavar="SOURCE",
                   help="also drop this document's rows when the staged file has none for it")
    for name in ("index", "check"):
        sub.add_parser(name).add_argument("records", type=Path)
    t = sub.add_parser("table")
    t.add_argument("records", type=Path)
    t.add_argument("--name")
    sub.add_parser("search").add_argument("words", nargs="+")
    args = ap.parse_args()
    if args.cmd == "search":
        return search(args.words)
    if not args.records.is_dir():
        print(f"not a folder: {args.records}", file=sys.stderr)
        return 2
    if args.cmd == "merge":
        return merge(args.records, args.rows, args.clear)
    if args.cmd == "index":
        return index(args.records)
    if args.cmd == "table":
        return table(args.records, args.name)
    return check(args.records)


if __name__ == "__main__":
    sys.exit(main())
