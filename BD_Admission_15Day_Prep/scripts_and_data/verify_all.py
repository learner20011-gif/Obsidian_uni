import json
import re
import sys
import unicodedata
from pathlib import Path

import yaml
from pypdf import PdfReader

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = Path(__file__).resolve().parent / "data"
MODULES_DIR = DATA_DIR / "modules"
MOCKS_DIR = DATA_DIR / "mocks"
PDF_DIR = ROOT / "PDF_Booklets"

EXPECTED_MODULES = 13
EXPECTED_MOCKS = 4
BAD_TOKENS = re.compile(r"\b(TODO|TBD|FIXME|LOREM IPSUM|PLACEHOLDER)\b", re.I)


def norm_stem(s: str) -> str:
    s = unicodedata.normalize("NFC", s or "").lower()
    return re.sub(r"[^\w\u0980-\u09ff]", "", s)


def main():
    errors = []
    warnings = []

    # 1. Check scrape stats
    stats_file = DATA_DIR / "processing_stats.json"
    if stats_file.exists():
        stats = json.loads(stats_file.read_text(encoding="utf-8"))
        raw_n = stats.get("raw_count", 0)
        uniq_n = stats.get("unique_count", 0)
        print(f"[STATS] Raw scraped: {raw_n} | Unique humanities: {uniq_n}")
        if raw_n < 2500:
            errors.append(f"Raw scraped count {raw_n} < 2500")
        if uniq_n < 1500:
            errors.append(f"Unique count {uniq_n} < 1500")
    else:
        errors.append("processing_stats.json missing")

    # 2. Validate 13 module JSONs
    mod_files = sorted(MODULES_DIR.glob("*.json"))
    print(f"[MODULES] Found {len(mod_files)} module JSON files (expected {EXPECTED_MODULES})")
    if len(mod_files) != EXPECTED_MODULES:
        errors.append(f"Expected {EXPECTED_MODULES} modules, found {len(mod_files)}")

    study_stems = set()
    total_super_mcqs = 0
    for mf in mod_files:
        try:
            mod = json.loads(mf.read_text(encoding="utf-8"))
        except Exception as e:
            errors.append(f"{mf.name}: invalid JSON ({e})")
            continue
        for k in ["id", "output_md", "title", "subject", "exam_targets", "study_day", "questions"]:
            if k not in mod:
                errors.append(f"{mf.name}: missing field '{k}'")
        qs = mod.get("questions", [])
        total_super_mcqs += len(qs)
        if len(qs) < 15:
            warnings.append(f"{mf.name}: only {len(qs)} questions")
        seen_qids = set()
        for idx, q in enumerate(qs, start=1):
            qid = q.get("qid", f"#{idx}")
            if qid in seen_qids:
                errors.append(f"{mf.name}: duplicate qid {qid}")
            seen_qids.add(qid)
            opts = q.get("options", [])
            if len(opts) != 4 or any(not str(o).strip() for o in opts):
                errors.append(f"{mf.name}/{qid}: must have 4 non-empty options")
            ci = q.get("correct_idx")
            if ci not in (0, 1, 2, 3):
                errors.append(f"{mf.name}/{qid}: invalid correct_idx={ci}")
            for req in ["question", "eli5", "trap_alert"]:
                val = str(q.get(req, "")).strip()
                if not val or val == "...":
                    errors.append(f"{mf.name}/{qid}: empty '{req}'")
                if BAD_TOKENS.search(val):
                    errors.append(f"{mf.name}/{qid}: placeholder token in '{req}'")
            aut = q.get("option_autopsy", [])
            if len(aut) != 4 or any(not str(x).strip() for x in aut):
                errors.append(f"{mf.name}/{qid}: option_autopsy must have 4 non-empty items")
            ft = q.get("family_table", {})
            if not ft or not ft.get("headers") or not ft.get("rows"):
                errors.append(f"{mf.name}/{qid}: missing family_table headers/rows")
            study_stems.add(norm_stem(q.get("question", "")))
        md_out = ROOT / mod.get("output_md", "MISSING")
        if not md_out.exists():
            errors.append(f"{mf.name}: generated markdown missing at {md_out}")

    print(f"[SUPER-MCQs] Total: {total_super_mcqs} (target >= 280)")
    if total_super_mcqs < 280:
        errors.append(f"Total Super-MCQs {total_super_mcqs} < 280")

    # 3. Validate 4 mocks & zero overlap with study bank
    mock_files = sorted(MOCKS_DIR.glob("*.json"))
    print(f"[MOCKS] Found {len(mock_files)} mock JSON files (expected {EXPECTED_MOCKS})")
    if len(mock_files) != EXPECTED_MOCKS:
        errors.append(f"Expected {EXPECTED_MOCKS} mocks, found {len(mock_files)}")

    total_mock_q = 0
    overlaps = []
    for mkf in mock_files:
        mk = json.loads(mkf.read_text(encoding="utf-8"))
        qs = mk.get("questions", [])
        total_mock_q += len(qs)
        expected_q = mk.get("expected_q_count")
        if expected_q and len(qs) != expected_q:
            errors.append(f"{mkf.name}: expected {expected_q} Qs, got {len(qs)}")
        for i, q in enumerate(qs, start=1):
            if len(q.get("options", [])) != 4 or any(not str(o).strip() for o in q.get("options", [])):
                errors.append(f"{mkf.name}/Q{i}: invalid options")
            if q.get("correct_idx") not in (0, 1, 2, 3):
                errors.append(f"{mkf.name}/Q{i}: invalid correct_idx")
            st = norm_stem(q.get("question", ""))
            if st in study_stems:
                overlaps.append((mkf.name, i, q.get("question", "")[:60]))
        md_out = ROOT / mk.get("output_md", "MISSING")
        if not md_out.exists():
            errors.append(f"{mkf.name}: generated markdown missing at {md_out}")

    print(f"[MOCK Qs] Total: {total_mock_q} | Overlaps with study bank: {len(overlaps)}")
    if overlaps:
        errors.append(f"Found {len(overlaps)} overlapping mock questions: {overlaps[:5]}")

    # 4. Validate .base YAML
    base_file = ROOT / "00_Progress_Tracker.base"
    if base_file.exists():
        try:
            b = yaml.safe_load(base_file.read_text(encoding="utf-8"))
            formulas = set((b.get("formulas") or {}).keys())
            props = set((b.get("properties") or {}).keys())
            for v in b.get("views", []):
                for item in v.get("order", []):
                    if item.startswith("formula.") and item.split(".", 1)[1] not in formulas:
                        errors.append(f".base view '{v['name']}' references undefined {item}")
            for p in props:
                if not p.startswith(("note.", "formula.", "file.")):
                    errors.append(f".base property '{p}' missing note./formula./file. prefix")
            print(f"[BASE OK] Valid YAML, {len(b.get('views', []))} views, {len(formulas)} formulas")
        except Exception as e:
            errors.append(f".base YAML error: {e}")
    else:
        errors.append("00_Progress_Tracker.base missing")

    # 5. Validate 3 PDFs
    expected_pdfs = [
        "00_Complete_15Day_Master_Booklet.pdf",
        "01_Cheat_Tables_Day15_Pocket_Sheet.pdf",
        "02_Mock_Tests_Printable_Pack.pdf",
    ]
    for pn in expected_pdfs:
        pp = PDF_DIR / pn
        if not pp.exists():
            errors.append(f"Missing PDF: {pn}")
            continue
        size_kb = pp.stat().st_size / 1024
        reader = PdfReader(str(pp))
        print(f"[PDF OK] {pn}: {len(reader.pages)} pages, {size_kb:.1f} KB")
        if len(reader.pages) < 3 or size_kb < 50:
            errors.append(f"PDF {pn} looks too small ({len(reader.pages)} pages, {size_kb:.1f} KB)")

    if warnings:
        print("\nWARNINGS:")
        for w in warnings:
            print("  -", w)
    if errors:
        print("\nERRORS:")
        for e in errors:
            print("  -", e)
        sys.exit(1)

    print("\nALL AUTOMATED CHECKS PASSED!")


if __name__ == "__main__":
    main()
