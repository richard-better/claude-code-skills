# Health records

Turn a pile of health PDFs into a records folder an agent can reason over. Lab reports,
discharge letters and imaging reports, typed or scanned, in any language, become one faithful
Markdown file each. Every lab result lands in a single `markers.csv` with a canonical name and
LOINC code from healthkb, so ferritin from three labs in two languages reads as one trend.

![From PDFs to the records folder](../../.assets/health-records/pipeline.png)

## How it works

1. `extract.py --list` finds the PDFs not yet in the folder, by content hash. The agent reads
   each one directly as a PDF, so it sees the layout, stamps and scanned pages as printed. An
   agent that cannot read PDFs falls back to `extract.py`, which pulls each page's text layer
   and renders the pages that need eyes as images.
2. The agent writes `documents/<date>_<type>_<provider>.md`: the original wording, every value,
   and frontmatter with date, type, provider and a one-line summary.
3. It stages each result as a row, and `records.py merge` names and codes it from the folder's
   own aliases and healthkb: LOINC codes, the labels labs print for them, and their units. The
   unit picks between codes (moles or mass, count or %), and the specimen between blood and
   urine. It notes values the report's flag and range disagree on, and merges the rows.
   Rerunning on the same document replaces its rows.
4. `records.py index` regenerates `index.md`: every document, and the latest value of every
   analyte with its history, earlier results converted to the latest one's unit. The
   [`health-differential`](../health-differential/) skill starts there.

Reruns over the same PDF folder only pick up new files.

`markers.csv` is CSV rather than YAML or JSON because one line per result appends and diffs
cleanly, `grep '^Ferritin,'` prints a trend, and pandas, DuckDB and spreadsheets read it as is.

## Install

```bash
npx skills add richard-better/skills --skill health-records
```

Needs [`uv`](https://docs.astral.sh/uv/), which installs PyMuPDF and PyYAML for the scripts,
and a model that reads PDFs (or, as a fallback, images). Your records stay in the folder you choose;
the scripts only download healthkb's snapshot, or read the one `HEALTHKB_SNAPSHOT` names.
