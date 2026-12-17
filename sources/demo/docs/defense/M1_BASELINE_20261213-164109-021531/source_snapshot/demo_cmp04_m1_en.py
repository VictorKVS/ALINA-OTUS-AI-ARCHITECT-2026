"""ALINA M1 / CMP04 parser and controlled acceptance, DEMO-09.3.3.

Basis: ALINA_CMP04_BLOCK_CONTRACTS_v0.1.md, ALG04.01--04.09;
alina-core-draft.schema.json (CMP04Result, ParseResult, TextParseResult).
ADR-DEMO-CMP04-002 (proposed). No schema or existing module changes.
M1 profile: trusted, locally generated synthetic sources only.
Native PDF: pypdf; scanned pages: Windows OCR / pypdfium2, explicit en-US synthetic profile;
TXT/MD: strict UTF-8 and exact byte ranges. OCR never auto-admitted.
No real CMP02 epoch enforcement, OS sandbox, table layout or production
qualification. SHA-256 binds a byte snapshot, not semantic truth.
"""
from datetime import datetime
from pathlib import Path
import argparse
import csv
import hashlib
import io
import importlib.util
import json
import os
import platform
import re
import shutil
import sys
import tempfile
import uuid

STAGE = "DEMO-09.3.3"
REVISION = "CMP04-M1-002"
MAX_BYTES = 10 * 1024 * 1024
MAX_PAGES = 12   # deliberately smaller M1 profile than architecture ceiling of 1000
CHUNK_CHARS = 2500
CLASSIFICATION = "SYNTHETIC_DEMO"
POLICY = "M1-DEMO-POLICY-001"
ACL = ["M1_LOCAL_SYNTHETIC"]
BASELINE = {
    "demo_cmp04_m1.py": "113133a17420229c2aff32aae3cd578dcbd04b6e0a2f7e23af7afa1e430bf646",
    "ocr.ps1": "b70f7e1e744d782ae3c43bd911908ad1221b9148aed8cc1517bdd12941e5893d",
    "ocr.py": "54e5e42984860239fff86194dad899a162c429d2751753e00a080e5383f4f6e7",
    "demo_knowledge.py": "d62fd65af2391ba5358fd8d4548ca2f366345d17164022bb5485271c4d95ef25",
    "docs/architecture/contracts/cmp04-blocks.schema.json":
        "eb420ca2519ae64abd588ca76bf417828d53146150d54337353cc937d6e0f598"
}
CORE_REFERENCE_SHA = "552fd0ed5b5e1d63eb65b0c1a2c16724ca64394bdbe2eb2557aec77f9338031c"


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def error(code):
    return {"ok": False, "error": {"code": code, "trace_id": uuid.uuid4().hex}}


def fixture_source(path):
    """Test harness only: simulate a known local source registry entry."""
    digest = sha(path.read_bytes())
    return {"source_id": "demo-cmp04:" + path.name,
            "edition_id": digest, "sha256": digest,
            "classification": CLASSIFICATION, "policy_revision": POLICY}


def block(source, kind, text, locator, **location):
    digest = sha(text.encode("utf-8"))
    ident = sha(json.dumps([source["source_id"], source["edition_id"],
                           locator, digest], ensure_ascii=False).encode("utf-8"))
    return {"block_id": ident, "source": dict(source), "locator": locator,
            "kind": kind, "fragment_sha256": digest, "text": text,
            "acl_scope": list(ACL), **location}


def parse_text(raw, source):
    text = raw.decode("utf-8", errors="strict")
    blocks = []
    offset = 0
    if text.strip():
        for start in range(0, len(text), CHUNK_CHARS):
            part = text[start:start + CHUNK_CHARS]
            end = offset + len(part.encode("utf-8"))
            blocks.append(block(source, "TEXT", part,
                                f"bytes={offset}:{end}",
                                offset_start=offset, offset_end=end))
            offset = end
    return {"ok": True, "value": {
        "source": source, "blocks": blocks,
        "status": "COMPLETE" if blocks else "REVIEW_REQUIRED",
        "defect_codes": [] if blocks else ["NO_TEXT"],
        "parser_revision": REVISION}}


def page_blocks(source, page, kind, text):
    return [block(source, kind, text[i:i + CHUNK_CHARS],
                  f"page={page};method={kind};chars={i}:{min(i+CHUNK_CHARS,len(text))}",
                  page=page)
            for i in range(0, len(text), CHUNK_CHARS)
            if text[i:i + CHUNK_CHARS].strip()]


def parse_pdf(raw, source, ocr_reader):
    from pypdf import PdfReader

    reader = PdfReader(io.BytesIO(raw))
    if reader.is_encrypted:
        return error("BLOCKED")
    total = len(reader.pages)
    if not 1 <= total <= MAX_PAGES:
        return error("BLOCKED")

    pages = {}
    by_page = {}
    need_ocr = []
    for i, page in enumerate(reader.pages):
        number = i + 1
        by_page[number] = []
        flags = []
        try:
            text = page.extract_text() or ""
        except Exception:
            text = ""
            flags.append("NATIVE_EXTRACTION_FAILED")

        if text.strip():
            by_page[number] = page_blocks(source, number, "TEXT", text)
            # The M1 profile does not claim region/table coverage on mixed pages.
            try:
                if len(page.images):
                    flags.append("MIXED_LAYOUT_REVIEW_REQUIRED")
            except Exception:
                flags.append("LAYOUT_UNVERIFIED")
            if "\ufffd" in text:
                flags.append("NATIVE_TEXT_QUALITY_REVIEW")
        else:
            need_ocr.append(i)
            flags.append("OCR_REVIEW_REQUIRED")

        pages[number] = {"page": number,
                         "status": "REVIEW_REQUIRED" if flags else "PARSED",
                         "block_ids": [], "defect_codes": flags}

    if need_ocr:
        recognized = {}
        incomplete = False
        try:
            # OCR uses the same immutable byte snapshot as native extraction.
            with tempfile.TemporaryDirectory(prefix="alina-cmp04-snapshot-") as temp:
                snapshot = Path(temp) / "source.pdf"
                snapshot.write_bytes(raw)
                parts, incomplete = ocr_reader(snapshot, need_ocr)

            for locator, text in parts:
                match = re.match(r"^страница ([1-9]\d*); OCR", locator)
                if not match:
                    incomplete = True
                    continue
                number = int(match.group(1))
                if number - 1 not in need_ocr or number in recognized:
                    incomplete = True
                    continue
                if isinstance(text, str) and text.strip():
                    recognized[number] = text
        except Exception:
            incomplete = True

        for index in need_ocr:
            number = index + 1
            flags = pages[number]["defect_codes"]
            if incomplete:
                flags.append("OCR_INCOMPLETE")
            if number in recognized:
                by_page[number] = page_blocks(source, number, "OCR", recognized[number])
            else:
                flags.append("OCR_NO_TEXT")
            # OCR (even with nonempty text) is not proof of source completeness.
            pages[number]["status"] = "REVIEW_REQUIRED"

    all_blocks = []
    coverage = []
    for number in range(1, total + 1):
        blocks = by_page[number]
        p = pages[number]
        p["block_ids"] = [b["block_id"] for b in blocks]
        if not blocks:
            p["status"] = "REVIEW_REQUIRED"
            if "NO_TEXT" not in p["defect_codes"]:
                p["defect_codes"].append("NO_TEXT")
        coverage.append(p)
        all_blocks.extend(blocks)
    complete = all(p["status"] == "PARSED" and not p["defect_codes"]
                   and p["block_ids"] for p in coverage)
    return {"ok": True, "value": {
        "source": source, "pages_total": total, "pages": coverage,
        "blocks": all_blocks,
        "status": "COMPLETE" if complete else "REVIEW_REQUIRED",
        "parser_revision": REVISION}}


def parse_document(path, source, acl_scope, ocr_reader):
    """Local demonstration boundary; not a production CMP02 authorization gate."""
    if (not isinstance(source, dict)
            or set(source) != {"source_id", "edition_id", "sha256",
                               "classification", "policy_revision"}
            or source.get("classification") != CLASSIFICATION
            or source.get("policy_revision") != POLICY
            or acl_scope != ACL
            or not isinstance(source.get("source_id"), str)
            or not source["source_id"].startswith("demo-cmp04:")):
        return error("DENIED")
    try:
        path = Path(path)
        suffix = path.suffix.lower()
        if suffix not in {".pdf", ".txt", ".md"}:
            return error("INVALID")
        with path.open("rb") as stream:
            raw = stream.read(MAX_BYTES + 1)
        if not raw or len(raw) > MAX_BYTES:
            return error("BLOCKED")
        if sha(raw) != source["sha256"] or source["edition_id"] != source["sha256"]:
            return error("CONFLICT")
        if suffix == ".pdf":
            return parse_pdf(raw, dict(source), ocr_reader)
        return parse_text(raw, dict(source))
    except (UnicodeError, ValueError, OSError):
        return error("INVALID")
    except Exception:
        return error("INVALID")


def handoff(result):
    # Review-required sources never enter the normal CMP05 path.
    if not result.get("ok") or result["value"]["status"] != "COMPLETE":
        return []
    return [b for b in result["value"]["blocks"] if b["kind"] == "TEXT"]


ADR = """# ADR-DEMO-CMP04-002 — явный язык OCR в профиле M1

Статус: PROPOSED. Дополняет ADR-DEMO-CMP04-001, не заменяет его.
Дефект: DEMO-09.3, PARSE-06 FAIL: латинское a (U+0061) распознано как
кириллическое а (U+0430). Исходная цитата и строгий тест сохранены.
Причина: TryCreateFromUserProfileLanguages не закрепляет язык документа.
Решение: отдельный English OCR profile для известного английского
синтетического документа; TryCreateFromLanguage(en-US). При недоступности
языка — отказ, без тихого переключения и без подмены символов.
Альтернатива: Qwen3-VL или многодвижковый OCR — отложены до M2.
Обоснование: наименьшее изменение, повторное использование WinRT/pypdfium2.
Трасса: CMP04 ALG04.05, ALG04.08–09, CMP04Result; исходные контракты неизменны.
Старые ocr.py/ocr.ps1 и demo_cmp04_m1.py не изменяются. Профиль размещен
в demo_cmp04_ocr_en; адаптер и источник проверяются по SHA-256.
Приёмка: полный повтор 15 тестов; PARSE-06 на исходном скане 09.3,
PARSE-07 запрет передачи OCR в CMP05; никаких одобренных знаний.
Разрешение на общий языковой профиль, детектирование языков, смешанный
текст, точность OCR и промышленная квалификация: NOT_PERFORMED.
"""


def create_english_profile(root, report):
    """Copy reviewed modules into an isolated profile; never change existing originals."""
    folder = root / "demo_cmp04_ocr_en"
    folder.mkdir(exist_ok=True)
    original = (root / "ocr.ps1").read_text(encoding="utf-8-sig")
    old = "$engine = [Windows.Media.Ocr.OcrEngine]::TryCreateFromUserProfileLanguages()"
    new = """$null = [Windows.Globalization.Language, Windows.Globalization, ContentType=WindowsRuntime]
$language = [Windows.Globalization.Language]::new('en-US')
$engine = [Windows.Media.Ocr.OcrEngine]::TryCreateFromLanguage($language)
if ($null -eq $engine) {
    $available = [Windows.Media.Ocr.OcrEngine]::AvailableRecognizerLanguages | ForEach-Object { $_.LanguageTag }
    throw ('OCR en-US unavailable; installed languages: ' + ($available -join ', '))
}
if ($engine.RecognizerLanguage.LanguageTag -ne 'en-US') {
    throw 'Unexpected OCR recognizer language'
}"""
    if original.count(old) != 1:
        raise RuntimeError("OCR_PROFILE_ANCHOR_MISMATCH")
    files = {"ocr.py": (root / "ocr.py").read_bytes(),
             "ocr.ps1": original.replace(old, new).encode("utf-8")}
    for name, content in files.items():
        path = folder / name
        if path.exists():
            if path.read_bytes() != content:
                raise RuntimeError("EXISTING_PROFILE_DIFFERS: " + name)
        else:
            path.write_bytes(content)
    report["ocr_profile_hashes"] = {name: sha(data) for name, data in files.items()}
    spec = importlib.util.spec_from_file_location("alina_cmp04_ocr_en", folder / "ocr.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    def reader(path, pages):
        try:
            return module.recognize_pdf(path, pages)
        except Exception as exc:
            report["ocr_runtime_error"] = type(exc).__name__
            # Adapter errors refer only to synthetic fixture and local OCR language.
            report["ocr_runtime_detail"] = str(exc)[-1000:]
            raise
    return reader



def dump(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2), encoding="utf-8")


def fixture_pdf(path, text):
    from reportlab.pdfgen import canvas
    c = canvas.Canvas(str(path), pagesize=(612, 792))
    c.setFont("Helvetica", 18)
    c.drawString(54, 730, text)
    c.showPage()
    c.save()


def fixture_scan(path):
    from PIL import Image, ImageDraw, ImageFont
    from reportlab.pdfgen import canvas
    from reportlab.lib.utils import ImageReader
    img = Image.new("RGB", (2000, 900), "white")
    font_path = Path(os.environ.get("WINDIR", "C:/Windows")) / "Fonts/arial.ttf"
    font = ImageFont.truetype(str(font_path) if font_path.is_file() else "DejaVuSans.ttf", 75)
    draw = ImageDraw.Draw(img)
    draw.text((80, 180), "Project Vega is a training project.", font=font, fill="black")
    c = canvas.Canvas(str(path), pagesize=(1000, 450))
    c.drawImage(ImageReader(img), 0, 0, 1000, 450)
    c.showPage()
    c.save()


def exact_text_coverage(result, raw):
    if not result.get("ok"):
        return False
    blocks = result["value"]["blocks"]
    offset = 0
    for b in blocks:
        a, z = b["offset_start"], b["offset_end"]
        if a != offset or z <= a or raw[a:z] != b["text"].encode("utf-8"):
            return False
        if sha(raw[a:z]) != b["fragment_sha256"]:
            return False
        offset = z
    return offset == len(raw)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=str(Path.cwd()))
    args = parser.parse_args()
    root = Path(args.root).resolve()
    sys.path.insert(0, str(root))
    out = root / "data/cmp04-m1" / datetime.now().strftime("%Y%m%d-%H%M%S-%f")
    out.mkdir(parents=True)
    fixtures = out / "fixtures"
    fixtures.mkdir()

    report = {"stage": STAGE, "status": "FAILED", "tests": [],
              "passed": 0, "total": 15, "qualification": "NOT_PERFORMED",
              "scope": {"corpus": "GENERATED_SYNTHETIC_ONLY", "sandbox": "NOT_PERFORMED",
                        "cmp02_epoch": "NOT_INTEGRATED", "graph_store": "NOT_MODIFIED",
                        "ocr": "REAL_WINDOWS_OCR_EXPLICIT_EN_US", "ocr_approval": "NOT_PERFORMED",
                        "blank_negative": "CONTROLLED_STUB",
                        "cmp05": "REAL_LOCAL_LLM_CANDIDATE_ONLY"}}
    results = []

    def check(name, ok):
        report["tests"].append({"id": name, "status": "PASS" if ok else "FAIL"})
        report["passed"] += int(bool(ok))
        print(name + (": PASS" if ok else ": FAIL"), flush=True)

    def save_result(name, result):
        dump(out / (name + ".json"), result)
        results.append(result)

    try:
        for name, expected in BASELINE.items():
            if sha((root / name).read_bytes()) != expected:
                raise RuntimeError("BASELINE_MISMATCH: " + name)
        if not (root / "ocr.ps1").is_file():
            raise RuntimeError("OCR_SCRIPT_MISSING")
        core = root / "docs/architecture/contracts/alina-core-draft.schema.json"
        core_bytes = core.read_bytes()
        report["core_schema_sha256"] = sha(core_bytes)
        report["core_schema_matches_reviewed"] = sha(core_bytes) == CORE_REFERENCE_SHA
        if not report["core_schema_matches_reviewed"]:
            raise RuntimeError("CORE_SCHEMA_BASELINE_MISMATCH")
        from jsonschema import Draft202012Validator
        core_schema = json.loads(core_bytes.decode("utf-8-sig"))
        validator = Draft202012Validator({"$schema": core_schema["$schema"],
                    "$defs": core_schema["$defs"], "$ref": "#/$defs/CMP04Result"})
        Draft202012Validator.check_schema(validator.schema)
        recognize_pdf = create_english_profile(root, report)
        import demo_knowledge
        from pypdf import PdfReader, PdfWriter
        report["engine_provenance"] = {
            "ocr_py_sha256": BASELINE["ocr.py"],
            "ocr_ps1_sha256": sha((root / "ocr.ps1").read_bytes()),
            "platform": platform.version(),
            "engine": "WINDOWS_OCR_EXPLICIT_PROFILE",
            "language": "en-US",
            "ocr_profile_hashes": report["ocr_profile_hashes"],
            "ocr_model_digest": "NOT_AVAILABLE"}
        source_bytes = Path(__file__).read_bytes()
        target = root / "demo_cmp04_m1_en.py"
        if target.exists():
            if sha(target.read_bytes()) != sha(source_bytes):
                raise RuntimeError("EXISTING_MODULE_DIFFERS: demo_cmp04_m1_en.py")
        else:
            target.write_bytes(source_bytes)
        report["module_sha256"] = sha(target.read_bytes())
        adr = out / "ADR-DEMO-CMP04-002.md"
        adr.write_text(ADR, encoding="utf-8")
        decision = root / "docs/architecture/decisions/ADR-DEMO-CMP04-002.md"
        if not decision.exists():
            decision.parent.mkdir(parents=True, exist_ok=True)
            decision.write_text(ADR, encoding="utf-8")
        report["adr"] = str(adr)
        print("BASELINE: PASS", flush=True)

        native = fixtures / "native.pdf"
        sentence = "Project Atlas is a research project."
        fixture_pdf(native, sentence)
        n = parse_document(native, fixture_source(native), ACL, recognize_pdf)
        save_result("native_result", n)
        nv = n.get("value", {})
        nb = nv.get("blocks", [])
        check("PARSE-01 NATIVE_PDF", nv.get("status") == "COMPLETE"
              and any(sentence in b["text"] and b["kind"] == "TEXT" for b in nb))
        check("PARSE-02 PAGE_COVERAGE", nv.get("pages_total") == 1
              and len(nv.get("pages", [])) == 1 and nv["pages"][0]["page"] == 1
              and nv["pages"][0]["block_ids"] == [x["block_id"] for x in nb])
        check("PARSE-03 PROVENANCE", bool(nb) and all(
            b["source"]["sha256"] == sha(native.read_bytes())
            and b["fragment_sha256"] == sha(b["text"].encode("utf-8"))
            and b["acl_scope"] == ACL and b["locator"].startswith("page=1;")
            for b in nb))

        txt = fixtures / "source.txt"
        txt.write_bytes(("Русский текст и UTF-8.\r\n" * 160).encode("utf-8"))
        t = parse_document(txt, fixture_source(txt), ACL, recognize_pdf)
        save_result("text_result", t)
        check("PARSE-04 UTF8_BYTE_OFFSETS", t.get("value", {}).get("status") == "COMPLETE"
              and exact_text_coverage(t, txt.read_bytes()))
        md = fixtures / "source.md"
        md.write_bytes("# Заголовок\n\n**Проект** Atlas.\r\n".encode("utf-8"))
        m = parse_document(md, fixture_source(md), ACL, recognize_pdf)
        save_result("markdown_result", m)
        check("PARSE-05 MARKDOWN_RAW", m.get("value", {}).get("status") == "COMPLETE"
              and exact_text_coverage(m, md.read_bytes()))

        scan = fixtures / "scan.pdf"
        original_scan = root / "data/cmp04-m1/20261213-151056-487604/fixtures/scan.pdf"
        expected_scan = "c2b633aae7249738849301529ad08774eea6f5e306b0cdb9bc7669a3a99646ff"
        if sha(original_scan.read_bytes()) != expected_scan:
            raise RuntimeError("ORIGINAL_SCAN_HASH_MISMATCH")
        shutil.copyfile(original_scan, scan)
        report["original_scan_sha256"] = expected_scan
        print("RUN REAL WINDOWS OCR (en-US)", flush=True)
        sc = parse_document(scan, fixture_source(scan), ACL, recognize_pdf)
        save_result("scan_result", sc)
        scv = sc.get("value", {})
        sb = scv.get("blocks", [])
        found = " ".join(re.findall(r"\w+", " ".join(x["text"] for x in sb).casefold()))
        report["ocr_recognized_text"] = " ".join(x["text"] for x in sb)
        report["ocr_non_ascii_codepoints"] = sorted({f"U+{ord(c):04X}" for c in report["ocr_recognized_text"] if ord(c) > 127})
        native_empty = not (PdfReader(str(scan)).pages[0].extract_text() or "").strip()
        check("PARSE-06 REAL_SCANNED_PDF", native_empty and
              "project vega is a training project" == found and bool(sb)
              and all(x["kind"] == "OCR" and x["page"] == 1 for x in sb))
        check("PARSE-07 OCR_REVIEW_GATE", scv.get("status") == "REVIEW_REQUIRED"
              and scv.get("pages", [{}])[0].get("status") == "REVIEW_REQUIRED"
              and not handoff(sc))

        blank = fixtures / "blank.pdf"
        writer = PdfWriter()
        writer.add_blank_page(width=200, height=200)
        writer.write(str(blank))
        # Deterministic controlled negative oracle, separate from real OCR.
        bl = parse_document(blank, fixture_source(blank), ACL, lambda p, i: ([], False))
        save_result("blank_result", bl)
        bv = bl.get("value", {})
        check("PARSE-08 BLANK_NOT_COMPLETE", bv.get("status") == "REVIEW_REQUIRED"
              and bv.get("pages_total") == 1 and len(bv.get("pages", [])) == 1
              and bv["pages"][0]["page"] == 1 and not bv["pages"][0]["block_ids"])

        mismatch = fixture_source(native)
        mismatch["sha256"] = mismatch["edition_id"] = "0" * 64
        bad = parse_document(native, mismatch, ACL, recognize_pdf)
        save_result("digest_rejection", bad)
        check("PARSE-09 HASH_MISMATCH", bad.get("error", {}).get("code") == "CONFLICT")
        invalid = fixtures / "invalid.txt"
        invalid.write_bytes(b"\xff\xfe")
        bad = parse_document(invalid, fixture_source(invalid), ACL, recognize_pdf)
        save_result("utf8_rejection", bad)
        check("PARSE-10 INVALID_UTF8", bad.get("error", {}).get("code") == "INVALID")

        too_many = fixtures / "pages_limit.pdf"
        writer = PdfWriter()
        for i in range(MAX_PAGES + 1):
            writer.add_blank_page(width=200, height=200)
        writer.write(str(too_many))
        bad = parse_document(too_many, fixture_source(too_many), ACL, recognize_pdf)
        save_result("page_limit_rejection", bad)
        check("PARSE-11 PAGE_LIMIT", bad.get("error", {}).get("code") == "BLOCKED")
        bad = parse_document(fixtures / "nonexistent.pdf", fixture_source(native),
                             ["UNAUTHORIZED"], recognize_pdf)
        save_result("scope_rejection", bad)
        check("PARSE-12 LOCAL_SCOPE_DENY_BEFORE_READ", bad.get("error", {}).get("code") == "DENIED")
        broken = fixtures / "broken.pdf"
        broken.write_bytes(b"not a PDF")
        bad = parse_document(broken, fixture_source(broken), ACL, recognize_pdf)
        save_result("pdf_rejection", bad)
        check("PARSE-13 INVALID_PDF", bad.get("error", {}).get("code") == "INVALID")
        nonconforming = [i for i, value in enumerate(results) if not validator.is_valid(value)]
        report["schema_nonconforming_result_indices"] = nonconforming
        check("PARSE-14 CMP04_RESULT_SCHEMA", not nonconforming and len(results) == 10)

        candidates = []
        try:
            valid_input = handoff(n)
            if valid_input:
                b = valid_input[0]
                print("RUN REAL CMP05 LOCAL EXTRACTION", flush=True)
                output = demo_knowledge.extract(b["text"])
                for item in output.get("relations", []):
                    if not demo_knowledge.validate(item, b["text"]):
                        continue
                    evidence = item["evidence"].casefold()
                    if item["subject"].casefold() not in evidence or item["object"].casefold() not in evidence:
                        continue
                    candidates.append({**item, "source_sha256": b["source"]["sha256"],
                                       "locator": b["locator"],
                                       "chunk_sha256": b["fragment_sha256"],
                                       "model": demo_knowledge.MODEL,
                                       "status": "REVIEW_REQUIRED"})
        except Exception as exc:
            report["cmp05_error_type"] = type(exc).__name__
        dump(out / "cmp05_candidates.json", candidates)
        report["candidate_count"] = len(candidates)
        report["approved_knowledge"] = 0
        check("PARSE-15 REAL_CMP05_HANDOFF", any(
            c["subject"].casefold() == "project atlas"
            and "research project" in c["object"].casefold()
            for c in candidates))
        report["status"] = "PASS" if report["passed"] == report["total"] else "FAILED"
        report["ocr_defect_status"] = "CORRECTION_TESTED" if all(
            any(t["id"].startswith(prefix) and t["status"] == "PASS" for t in report["tests"])
            for prefix in ("PARSE-06", "PARSE-07", "PARSE-14")) else "OPEN"
    except (Exception, KeyboardInterrupt) as exc:
        report["error_type"] = type(exc).__name__
        if isinstance(exc, RuntimeError):
            report["error"] = str(exc)
    finally:
        path = out / "cmp04_m1_report.json"
        dump(path, report)
        files = sorted(p for p in out.rglob("*") if p.is_file())
        with (out / "SHA256SUMS.csv").open("w", encoding="utf-8", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["file", "sha256"])
            writer.writerows((p.relative_to(out).as_posix(), sha(p.read_bytes())) for p in files)
        entry = (f"\n\n## {STAGE} — {datetime.now().isoformat(timespec='seconds')}\n"
                 f"- CMP04 M1 OCR language retest: {report['status']}; {report['passed']}/{report['total']}.\n"
                 f"- Explicit en-US profile; OCR defect: {report.get('ocr_defect_status', 'OPEN')}.\n"
                 "- OCR review only; CMP02, production sandbox, graph store integration NOT_PERFORMED.\n"
                 f"- Evidence: {path}\n- SHA256: {sha(path.read_bytes())}\n")
        if os.name == "nt":
            for diary in [root / "docs/DEVELOPMENT_DIARY.md",
                          Path(r"F:\FATHER_CODEX_MATH_MVP\docs\engineering\DEVELOPMENT_DIARY.md")]:
                try:
                    if diary.is_file():
                        with diary.open("a", encoding="utf-8") as f:
                            f.write(entry)
                        print("DIARY UPDATED:", diary)
                except OSError:
                    print("DIARY UPDATE FAILED:", diary)
        print(json.dumps(report, indent=2), flush=True)
        print("REPORT:", path, flush=True)
        if os.name == "nt":
            try:
                os.startfile(str(out))
            except OSError:
                print("Open report directory:", out)
    return 0 if report["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
