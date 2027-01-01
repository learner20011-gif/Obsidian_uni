import json
import re
import sys
import time
import unicodedata
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from urllib.parse import quote, unquote

import requests
from bs4 import BeautifulSoup

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)
OUT_FILE = DATA_DIR / "raw_pyqs.jsonl"
META_FILE = DATA_DIR / "scrape_meta.json"

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/126.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "en-US,en;q=0.9,bn;q=0.8",
}

SEEDS = [
    # (uni_slug, subject_slug, subject_label)
    ("jagannath-university", "বাংলা-82989", "Bangla"),
    ("jagannath-university", "english-78800", "English"),
    ("jagannath-university", "সাধারণ-জ্ঞান-97994", "GK"),
    ("jagannath-university", "analytical-ability", "Analytical"),
    ("jahangirnagar-university", "বাংলা-82989", "Bangla"),
    ("jahangirnagar-university", "english-78800", "English"),
    ("jahangirnagar-university", "সাধারণ-জ্ঞান-97994", "GK"),
    ("jahangirnagar-university", "ইতিহাস", "JU_History"),
    ("jahangirnagar-university", "জার্নালিজম-অ্যান্ড-মিডিয়া-স্টাডিজ", "JU_Journalism"),
    ("jahangirnagar-university", "চারু-কারুকলা", "JU_FineArts"),
    ("jahangirnagar-university", "analytical-ability", "Analytical"),
    ("bup", "english-78800", "English"),
    ("bup", "সাধারণ-জ্ঞান-97994", "GK"),
    ("bup", "বাংলা-82989", "Bangla"),
    ("dhaka-university", "বাংলা-82989", "Bangla"),
    ("dhaka-university", "english-78800", "English"),
    ("dhaka-university", "সাধারণ-জ্ঞান-97994", "GK"),
    ("gucch-biswbidzalygst", "বাংলা-82989", "Bangla"),
    ("gucch-biswbidzalygst", "english-78800", "English"),
    ("gucch-biswbidzalygst", "সাধারণ-জ্ঞান-97994", "GK"),
    ("bangladesh-marine-academy", "সাধারণ-জ্ঞান-97994", "Marine_GK"),
    ("bangladesh-marine-academy", "সাধারণ-জ্ঞান", "Marine_GK"),
    ("bangladesh-marine-academy", "বাংলা", "Marine_Bangla"),
    ("bangladesh-marine-academy", "english", "Marine_English"),
    ("bangladesh-marine-academy", "মানসিক-দক্ষতা", "Analytical"),
]

BN_DIGITS = str.maketrans("০১২৩৪৫৬৭৮৯", "0123456789")


def norm_text(s: str) -> str:
    if not s:
        return ""
    s = unicodedata.normalize("NFC", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def parse_years(text: str) -> list[int]:
    t = text.translate(BN_DIGITS)
    years = []
    for m in re.findall(r"(?<!\d)(199\d|20[0-2]\d)(?!\d)", t):
        y = int(m)
        if 1995 <= y <= 2027 and y not in years:
            years.append(y)
    return years


def is_login_or_blocked(resp: requests.Response) -> bool:
    if "/login" in resp.url.lower():
        return True
    if resp.status_code in (401, 403, 429):
        return True
    low = resp.text[:4000].lower()
    if "just a moment..." in low or "cf-challenge" in low or "captcha" in low:
        return True
    return False


def infer_subject_from_url(url_u: str, default_label: str) -> str:
    low = url_u.lower()
    if "analytical" in low or "মানসিক-দক্ষতা" in low or "বুদ্ধিমত্তা" in low:
        return "Analytical"
    if "ইতিহাস" in low:
        return "JU_History"
    if "জার্নালিজম" in low:
        return "JU_Journalism"
    if "চারু-কারুকলা" in low:
        return "JU_FineArts"
    if "বাংলা" in low:
        return "Bangla"
    if "english" in low:
        return "English"
    if "সাধারণ-জ্ঞান" in low or "সাধারন-জ্ঞান" in low:
        return "GK"
    return default_label


def parse_card(card, uni_slug: str, subject_label: str, page_url: str):
    q_span = card.select_one("span.question-span")
    if not q_span:
        return None
    question_text = norm_text(q_span.get_text(" ", strip=True))
    if not question_text:
        return None

    qid = None
    mcq_link = card.select_one('a[href*="/mcq/"]')
    if mcq_link:
        href = unquote(mcq_link.get("href", "").strip())
        m = re.search(r"-(\d+)(?:/|\?|$)", href)
        if m:
            qid = f"satt_{m.group(1)}"
    if not qid:
        opt_div = card.select_one(".click-option[data-id]")
        if opt_div:
            qid = f"satt_opt_{opt_div.get('data-id')}"

    satt_exam_count = 1
    cnt_span = card.select_one('span[title*="বার পরীক্ষায় এসেছে"]')
    if cnt_span:
        title_txt = cnt_span.get("title", "").translate(BN_DIGITS)
        m = re.search(r"(\d+)", title_txt)
        if m:
            satt_exam_count = int(m.group(1))
    else:
        badge_txt = card.get_text(" ", strip=True)
        m = re.search(r"(\d+)\s+Exams?", badge_txt)
        if m:
            satt_exam_count = int(m.group(1))

    options = []
    test_mode = card.select_one("div.test-mode-data")
    reading_mode = card.select_one("div.reading-mode-data")
    if test_mode:
        for idx in range(1, 5):
            el = test_mode.select_one(f".option-{idx}-text")
            if el:
                options.append(norm_text(el.get_text(" ", strip=True)))
    if len(options) < 4 and reading_mode:
        labels = reading_mode.select('label[for^="kkradio_option"]')
        options = [norm_text(lb.get_text(" ", strip=True)) for lb in labels[:4]]

    ans_test = None
    if test_mode:
        inp = test_mode.select_one('input[name="answer"]')
        if inp and inp.get("value", "").strip().isdigit():
            v = int(inp["value"].strip())
            if 1 <= v <= 4:
                ans_test = v

    ans_read = None
    if reading_mode:
        opt_blocks = reading_mode.select(".row > div")
        for idx, blk in enumerate(opt_blocks[:4], start=1):
            if blk.select_one("i.fa-check-circle.sa-success"):
                ans_read = idx
                break

    raw_answer_idx = ans_test if ans_test is not None else ans_read
    answer_mismatch = ans_test is not None and ans_read is not None and ans_test != ans_read

    exam_tags = []
    topic_tags = []
    years = []
    tag_div = card.select_one("div.tag-div")
    if tag_div:
        for a in tag_div.find_all("a", href=True):
            href = unquote(a.get("href", ""))
            txt = norm_text(a.get_text(" ", strip=True))
            if not txt:
                continue
            if "/all/mcq-questions" in href or "/mcq-questions" in href:
                if "/all/mcq-questions" in href and txt not in exam_tags:
                    exam_tags.append(txt)
                for y in parse_years(txt):
                    if y not in years:
                        years.append(y)
            elif "/all-mcq/" in href:
                if txt not in topic_tags:
                    topic_tags.append(txt)
            elif re.fullmatch(r"\d{4}", txt.translate(BN_DIGITS)):
                y = int(txt.translate(BN_DIGITS))
                if 1995 <= y <= 2027 and y not in years:
                    years.append(y)

    # Also detect university from exam_tags if page is a topic page
    detected_uni = uni_slug
    if detected_uni == "topic":
        et_low = " ".join(exam_tags).lower()
        if "jnu" in et_low or "জবি" in et_low or "জগন্নাথ" in et_low:
            detected_uni = "jagannath-university"
        elif "ju " in et_low or "জাবি" in et_low or "জাহাঙ্গীর" in et_low:
            detected_uni = "jahangirnagar-university"
        elif "bup" in et_low:
            detected_uni = "bup"
        elif "du " in et_low or "ঢাবি" in et_low:
            detected_uni = "dhaka-university"
        elif "gst" in et_low or "গুচ্ছ" in et_low:
            detected_uni = "gucch-biswbidzalygst"

    source_url = mcq_link.get("href", "").strip() if mcq_link else page_url

    return {
        "question_id": qid,
        "source_university": detected_uni,
        "source_subject": subject_label,
        "source_page_url": unquote(page_url),
        "source_url": source_url,
        "question_text": question_text,
        "options": options,
        "raw_answer_idx": raw_answer_idx,
        "answer_mismatch": answer_mismatch,
        "satt_exam_count": satt_exam_count,
        "exam_tags": exam_tags,
        "topic_tags": topic_tags,
        "years": sorted(years),
    }


def fetch_and_parse(url: str, uni_slug: str, subject_label: str, discover_links: bool = False):
    backoff = 1.2
    for attempt in range(2):
        try:
            resp = requests.get(url, headers=HEADERS, timeout=18, allow_redirects=True)
            if is_login_or_blocked(resp):
                return ("SKIP_AUTH_OR_BLOCK", resp.status_code, [], [], [], [])
            if resp.status_code != 200:
                return (f"HTTP_{resp.status_code}", resp.status_code, [], [], [], [])
            break
        except requests.RequestException as e:
            if attempt == 1:
                return (f"ERR:{e}", 0, [], [], [], [])
            time.sleep(backoff)

    soup = BeautifulSoup(resp.text, "lxml")
    cards = [c for c in soup.select("div.card.card-bordered") if c.select_one("span.question-span")]
    records = []
    for c in cards:
        rec = parse_card(c, uni_slug, subject_label, url)
        if rec:
            records.append(rec)

    year_urls, exam_urls, topic_urls = [], [], []
    if discover_links:
        for a in soup.find_all("a", href=True):
            href = a["href"].strip()
            if not href.startswith("http"):
                continue
            hu = unquote(href)
            if "sattacademy.com" not in hu:
                continue
            if re.search(r"/ques-bank/[^/]+/[^/]+/\d{4}/mcq$", hu):
                if hu not in year_urls:
                    year_urls.append(hu)
            elif ("/mcq-questions" in hu) and any(
                k in hu.lower()
                for k in [
                    "জগন্নাথ", "jnu", "জাহাঙ্গীর", "ju-", "bup", "প্রফেশনালস",
                    "ঢাকা-বিশ্ববিদ্যাল", "গুচ্ছ", "gst", "মেরিন", "marine",
                ]
            ):
                if hu not in exam_urls:
                    exam_urls.append(hu)
            elif "/all-mcq/" in hu:
                if hu not in topic_urls:
                    topic_urls.append(hu)

    time.sleep(0.18)
    return ("OK", 200, records, year_urls, exam_urls, topic_urls)


def main():
    t0 = time.time()
    all_records = []
    visited = set()
    discovered_years = []   # (url, uni, sub)
    discovered_exams = []   # (url, uni, sub)
    discovered_topics = []  # (url, uni, sub)
    wave_stats = []

    # ---- WAVE 1: Seed university x subject pages (public Page 1) ----
    print("=== WAVE 1: Seed University × Subject Public Pages ===", flush=True)
    seed_tasks = []
    for uni, sub_slug, sub_label in SEEDS:
        url = f"https://sattacademy.com/ques-bank/{uni}/{quote(sub_slug, safe='')}/mcq"
        visited.add(unquote(url))
        seed_tasks.append((url, uni, sub_label))

    with ThreadPoolExecutor(max_workers=4) as ex:
        futs = {ex.submit(fetch_and_parse, u, uni, sl, True): (u, uni, sl) for u, uni, sl in seed_tasks}
        for fut in as_completed(futs):
            u, uni, sl = futs[fut]
            state, code, recs, y_urls, e_urls, t_urls = fut.result()
            all_records.extend(recs)
            wave_stats.append({"wave": 1, "uni": uni, "subject": sl, "state": state, "count": len(recs)})
            print(f"  [W1] {uni}/{sl}: {len(recs)} MCQs ({state}) | +yr={len(y_urls)} +ex={len(e_urls)} +tp={len(t_urls)}", flush=True)
            for yu in y_urls:
                if yu not in visited:
                    visited.add(yu)
                    discovered_years.append((yu, uni, infer_subject_from_url(yu, sl)))
            for eu in e_urls:
                if eu not in visited:
                    visited.add(eu)
                    discovered_exams.append((eu, uni, infer_subject_from_url(eu, sl)))
            for tu in t_urls:
                if tu not in visited:
                    visited.add(tu)
                    discovered_topics.append((tu, "topic", sl))

    # Build Wave 2 queue: prioritize ALL year_urls, ALL exam_urls (especially B/C/FASS/unit-specific), then topics up to cap
    # Sort exam_urls so B/C/FASS/মানবিক/কলা/আইন/ইতিহাস come first
    def exam_prio(item):
        hu = item[0].lower()
        score = 0
        if any(k in hu for k in ["b-ইউনিট", "বি-ইউনিট", "খ-ইউনিট", "c-ইউনিট", "সি-ইউনিট", "fass", "কলা", "মানবিক", "আইন"]):
            score += 3
        if "/all/mcq-questions" not in hu:
            score += 1  # subject-specific exam pages add fresh MCQs
        return -score

    discovered_exams.sort(key=exam_prio)

    wave2_queue = (
        [(u, uni, sl, "year") for u, uni, sl in discovered_years[:140]]
        + [(u, uni, sl, "exam") for u, uni, sl in discovered_exams[:90]]
        + [(u, uni, sl, "topic") for u, uni, sl in discovered_topics[:100]]
    )

    print(
        f"\n=== WAVE 2: Crawling {len(wave2_queue)} public filtered URLs "
        f"(years={min(len(discovered_years),140)}, exams={min(len(discovered_exams),90)}, topics={min(len(discovered_topics),100)}) ===",
        flush=True,
    )

    # Allow Wave 2 year pages to also discover extra exam_urls (one quick hop queued up to 60 extra)
    extra_exams = []
    blocked_hits = 0
    done_w2 = 0
    with ThreadPoolExecutor(max_workers=4) as ex:
        futs = {ex.submit(fetch_and_parse, u, uni, sl, kind == "year"): (u, uni, sl, kind) for u, uni, sl, kind in wave2_queue}
        for fut in as_completed(futs):
            u, uni, sl, kind = futs[fut]
            state, code, recs, y_urls, e_urls, t_urls = fut.result()
            done_w2 += 1
            if state == "SKIP_AUTH_OR_BLOCK":
                blocked_hits += 1
            else:
                all_records.extend(recs)
            wave_stats.append({"wave": 2, "kind": kind, "uni": uni, "subject": sl, "state": state, "count": len(recs)})
            if done_w2 % 30 == 0 or done_w2 == len(wave2_queue):
                print(f"  [W2] progress {done_w2}/{len(wave2_queue)} | total_raw={len(all_records)} | skipped_auth={blocked_hits}", flush=True)
            for eu in e_urls:
                if eu not in visited and len(extra_exams) < 80:
                    visited.add(eu)
                    extra_exams.append((eu, uni, infer_subject_from_url(eu, sl)))

    # Wave 3: extra discovered exam-specific pages (e.g. older JnU B / JU C / BUP FASS shifts)
    if extra_exams and blocked_hits < 40:
        extra_exams.sort(key=exam_prio)
        print(f"\n=== WAVE 3: Crawling {len(extra_exams)} discovered shift/unit exam URLs ===", flush=True)
        done_w3 = 0
        with ThreadPoolExecutor(max_workers=4) as ex:
            futs = {ex.submit(fetch_and_parse, u, uni, sl, False): (u, uni, sl) for u, uni, sl in extra_exams}
            for fut in as_completed(futs):
                u, uni, sl = futs[fut]
                state, code, recs, _, _, _ = fut.result()
                done_w3 += 1
                if state != "SKIP_AUTH_OR_BLOCK":
                    all_records.extend(recs)
                else:
                    blocked_hits += 1
                wave_stats.append({"wave": 3, "kind": "exam_hop", "uni": uni, "subject": sl, "state": state, "count": len(recs)})
                if done_w3 % 25 == 0 or done_w3 == len(extra_exams):
                    print(f"  [W3] progress {done_w3}/{len(extra_exams)} | total_raw={len(all_records)}", flush=True)

    # Save raw JSONL
    with open(OUT_FILE, "w", encoding="utf-8") as f:
        for r in all_records:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    meta = {
        "total_raw": len(all_records),
        "unique_urls_fetched": len(wave_stats),
        "skipped_auth_or_block": blocked_hits,
        "elapsed_s": round(time.time() - t0, 1),
        "discovered_counts": {
            "years": len(discovered_years),
            "exams": len(discovered_exams),
            "topics": len(discovered_topics),
            "extra_exams": len(extra_exams),
        },
        "wave_counts": {
            "wave1": sum(x["count"] for x in wave_stats if x["wave"] == 1),
            "wave2": sum(x["count"] for x in wave_stats if x["wave"] == 2),
            "wave3": sum(x["count"] for x in wave_stats if x["wave"] == 3),
        },
    }
    with open(META_FILE, "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=2)

    print(
        f"\n=== SCRAPE COMPLETE: {len(all_records)} raw MCQs from {len(wave_stats)} public URLs "
        f"in {meta['elapsed_s']}s (skipped_auth={blocked_hits}) ===",
        flush=True,
    )
    print(f"Wave breakdown: {meta['wave_counts']}", flush=True)


if __name__ == "__main__":
    main()
