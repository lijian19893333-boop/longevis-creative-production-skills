---
name: longevity-product-spec-sync
description: "Audit product specifications across catalog exports, site previews and quotes. Reconcile approved revisions while preserving past documents. Use for variant, unit, dimension or status mismatches (产品规格核对、报价快照)."
---

[简体中文](SKILL.zh-CN.md)

# Longevity · Product specification checks

Start with the exact model, variant, revision, intended surfaces and requested outcome. For an audit, leave the sources untouched. For an approved change, edit only the authorized sources and their agreed dependents. Name the current record that governs the field. Keep a manufacturer's estimate, a custom option and an approved standard distinct. If two records disagree and neither governs, document the conflict and leave that value unresolved.

## Trace one field end to end

1. Gather the governing record and separately observed values. Use the visible product page, the actual new quote and its exported document as separate observations. A database row alone cannot verify a rendered label. Keep the date and revision for each source.
2. Match model and variant before comparing values. Use separate fields for width, depth and height. Keep shipping dimensions separate from assembled dimensions. For images or 3D assets verify the bound variant and inspect the loaded asset. A matching file name gives limited evidence.
3. Record the expected and observed value, unit, status and evidence for each difference. Back up sources before an authorized edit. Correct the source that feeds the affected view. Reopen the same view and generate a fresh test quote in isolation. Check an unaffected neighboring variant for accidental changes.
4. Compare earlier quotes with their own saved versions. Reopen a copy and inspect its preview and export. Keep the original bytes intact. A changed PDF may reflect metadata alone, so investigate a changed file before deciding what happened. Publishing a site or sending a quote is a separate action.

## Optional read-only CSV check

Use [compare_specs.py](scripts/compare_specs.py) with Python 3.9+ from this skill folder. Export a separate UTF-8 CSV for each surface with identical intended coverage. Use this exact header. All six fields are required. Provide a unique model, variant and field combination per file. Use `-` for a unitless value. Give different sources distinct filenames.

```csv
model,variant,field,value,unit,status
Case-A,base,width,300,mm,confirmed
Case-A,base,hinge,left,-,provisional
```

Save this fictional example as `approved.csv`. In a separate `preview.csv` copy, replace `300,mm` with `30,cm` and `provisional` with `confirmed`.

```sh
python3 scripts/compare_specs.py approved.csv preview.csv
```

Expect one changed hinge status and exit 1. Correct the status in the test copy and expect exit 0. The helper trims surrounding whitespace, compares plain decimal lengths in mm, cm and m exactly, and checks all other values, units and statuses as case-sensitive text. Align field meanings and vocabulary before comparing. A missing status must stay explicitly unknown until verified. Never fill it from the reference to make the comparison pass.

```sh
python3 scripts/compare_specs.py approved.csv preview.csv new-quote.csv --frozen before.pdf after.pdf
```

Additional current exports and independent before/after file pairs are optional. Repeat `--frozen` for more pairs. The helper reports differences as JSON and checks frozen files by SHA-256. It never opens a live system. Exit 0 means the supplied comparisons matched, 1 means a difference, and 2 means an incomplete check. Treat reports as private when they contain project data.

Report the scope, actual evidence, fixes made, remaining discrepancies and untested surfaces in the user's language. Distinguish a local preview from a live deployment and a matching file from a verified historical rendering.
