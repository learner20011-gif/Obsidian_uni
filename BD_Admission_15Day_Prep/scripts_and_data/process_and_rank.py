import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
RAW_FILE = DATA_DIR / "raw_pyqs.jsonl"
RANKED_FILE = DATA_DIR / "ranked_pyqs.json"
HOLDOUT_FILE = DATA_DIR / "holdout_mocks_pool.json"
STATS_FILE = DATA_DIR / "processing_stats.json"

BN_DIGITS = str.maketrans("০১২৩৪৫৬৭৮৯", "0123456789")


def norm_text(s: str) -> str:
    if not s:
        return ""
    s = unicodedata.normalize("NFC", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def stem_key(s: str) -> str:
    s = norm_text(s).lower().translate(BN_DIGITS)
    s = re.sub(r"[^\w\u0980-\u09ff]", "", s)
    return s


def has_exam_match(exam_tags: list[str], patterns: list[str]) -> bool:
    joined = " | ".join(exam_tags).lower()
    return any(re.search(p, joined) for p in patterns)


def is_science_or_commerce_only(rec: dict) -> bool:
    sub = rec.get("source_subject", "")
    if sub in ("Bangla", "English", "GK", "Analytical", "JU_History", "JU_Journalism", "JU_FineArts", "Marine_GK", "Marine_Bangla", "Marine_English"):
        return False
    tags = " ".join(rec.get("topic_tags", []) + rec.get("exam_tags", [])).lower()
    bad = [
        "পদার্থবিদ্যা", "রসায়ন", "রসায়ন", "জীববিজ্ঞান", "উচ্চতর গণিত", "হিসাববিজ্ঞান",
        "ফিন্যান্স", "ব্যাংকিং", "বিমা", "মার্কেটিং", "উৎপাদন ব্যবস্থাপনা",
        "physics", "chemistry", "biology", "accounting", "finance",
    ]
    return any(b in tags for b in bad)


HSC_1ST_KEYWORDS = [
    "অপরিচিতা", "বিলাসী", "আহ্বান", "আমার পথ", "মানব-কল্যাণ", "মানব কল্যাণ",
    "মাসি-পিসি", "বায়ান্নর দিনগুলো", "বায়ান্নর দিনগুলো", "রেইনকোট", "মহাজাগতিক কিউরেটর",
    "নেকলেস", "বাঙ্গালার নব্য", "গৃহ", "রোকেয়া", "রোকেয়া", "সোনার তরী", "ঐকতান",
    "বিদ্রোহী", "বিভীষণের প্রতি মেঘনাদ", "প্রতিদান", "তাহারেই পড়ে মনে", "তাহারেই পড়ে মনে",
    "ফেব্রুয়ারি ১৯৬৯", "ফেব্রুয়ারি ১৯৬৯", "আঠারো বছর বয়স", "আঠারো বছর বয়স",
    "লালসালু", "মজিদ", "জমিলা", "রহিমা", "সিরাজউদ্দৌলা", "মীরজাফর", "লুৎফুন্নেসা",
    "ঘসেটি", "মোহনলাল", "অনুপম", "কল্যাণী", "শম্ভুনাথ", "ন্যাড়া", "ন্যাড়া", "মৃত্যুঞ্জয়",
    "আহ্লাদি", "কানাই", "নুরুল হুদা", "আসমানী", "মাদাম লোইসেল", "সৈয়দ ওয়ালীউল্লাহ",
    "সিকান্দার আবু জাফর", "আগে কী সুন্দর দিন", "ফুল্লরার", "ঋতু-বর্ণন", "স্বদেশ",
]

BN_GRAMMAR_KEYWORDS = [
    "সন্ধি", "সমাস", "কারক", "বিভক্তি", "উপসর্গ", "প্রত্যয়", "প্রত্যয়", "ধ্বনি", "বর্ণ",
    "বানান", "শুদ্ধ", "বাক্য", "পদ", "ক্রিয়া", "ক্রিয়া", "সর্বনাম", "বিশেষ্য", "বিশেষণ",
    "অব্যয়", "অব্যয়", "বাগধারা", "এক কথায়", "এক কথায়", "সমার্থক", "বিপরীত", "তৎসম",
    "তদ্ভব", "দেশি", "বিদেশি", "ফারসি", "আরবি", "পর্তুগিজ", "তুর্কি", "ওলো", "ণ-ত্ব",
    "ষ-ত্ব", "যতিচিহ্ন", "বিরামচিহ্ন", "ছন্দ", "অলংকার", "পুরুষ", "বচন", "লিঙ্গ", "কাল",
    "প্রবাদ", "পারিভাষিক", "দ্বিরুক্ত", "অনুসর্গ", "প্রকৃতি", "ব্যাকরণ", "ধাতু", "বাচ্য",
    "উক্তি", "সাধু", "চলিত", "ভাষা", "লিপি", "রূপতত্ত্ব", "ধ্বনিতত্ত্ব", "বাক্যতত্ত্ব",
    "শব্দার্থ", "শব্দ", "বর্ণমালা", "যুক্তবর্ণ", "মাত্রা", "বিপরীতার্থক", "অভিন্ন",
]

BN_LIT_KEYWORDS = [
    "চর্যাপদ", "মধ্যযুগ", "মঙ্গলকাব্য", "শ্রীকৃষ্ণকীর্তন", "বৈষ্ণব", "অনুবাদ সাহিত্য",
    "রোমান্টিক", "পুঁথি", "লোকসাহিত্য", "ফোর্ট উইলিয়াম", "ফোর্ট উইলিয়াম", "উপন্যাস",
    "নাটক", "কাব্য", "কবিতা", "গল্প", "প্রবন্ধ", "ভ্রমণকাহিনি", "পত্রিকা", "সম্পাদক",
    "রবীন্দ্রনাথ", "নজরুল", "বঙ্কিম", "মধুসূদন", "ঈশ্বরচন্দ্র", "বিদ্যাসাগর", "শরৎচন্দ্র",
    "জীবনানন্দ", "জসীমউদ্দীন", "ফররুখ", "সুফিয়া কামাল", "সুফিয়া কামাল", "শামসুর রাহমান",
    "মীর মশাররফ", "কায়কোবাদ", "কায়কোবাদ", "প্রমথ চৌধুরী", "মানিক", "বিভূতিভূষণ",
    "তারাশঙ্কর", "হুমায়ূন", "হুমায়ূন", "জহির রায়হান", "জহির রায়হান", "শহীদুল্লা কায়সার",
    "সৈয়দ শামসুল হক", "সৈয়দ শামসুল হক", "হাসান আজিজুল", "আহমদ ছফা", "বুদ্ধদেব",
    "সাহিত্য", "লেখক", "রচয়িতা", "রচয়িতা", "ছদ্মনাম", "উপাধি", "প্রকাশিত",
]

EN_LIT_KEYWORDS = [
    "shakespeare", "poem", "poet", "novel", "novelist", "drama", "playwright", "author",
    "wrote", "written by", "literature", "literary", "metaphor", "simile", "irony",
    "alliteration", "personification", "sonnet", "ballad", "elegy", "ode", "epic",
    "satire", "allegory", "hyperbole", "oxymoron", "paradox", "stanza", "rhyme",
    "romantic", "victorian", "elizabethan", "modern", "wordsworth", "keats", "shelley",
    "byron", "coleridge", "dickens", "orwell", "milton", "chaucer", "eliot", "yeats",
    "frost", "hemingway", "passage", "author's tone", "main idea", "inference",
    "comprehension", "figure of speech", "protagonist", "tragedy", "comedy", "blank verse",
]

EN_VOCAB_KEYWORDS = [
    "synonym", "antonym", "meaning", "idiom", "phrase", "proverb", "preposition",
    "spelling", "correctly spelt", "correctly spelled", "misspelt", "misspelled",
    "one word", "substitution", "analogy", "group verb", "phrasal verb", "vocabulary",
    "closest in meaning", "opposite in meaning", "suffix", "prefix", "root", "plural",
    "gender", "abbreviation", "foreign word", "appropriate", "fill in the blank",
]

BD_HIST_KEYWORDS = [
    "মুক্তিযুদ্ধ", "১৯৭১", "১৯৫২", "ভাষা আন্দোলন", "১৯৬৯", "গণঅভ্যুত্থান", "১৯৬৬", "ছয় দফা",
    "ছয় দফা", "১৯৭০", "নির্বাচন", "মুজিবনগর", "বীরশ্রেষ্ঠ", "বীর উত্তম", "সেক্টর", "স্বাধীনতা",
    "যুদ্ধ", "সপ্তম", "পলাশী", "১৭৫৭", "ব্রিটিশ", "সিপাহি", "১৮৫৭", "বঙ্গভঙ্গ", "১৯০৫",
    "লাহোর প্রস্তাব", "১৯৪০", "ভারত ছাড়", "ভারত ছাড়", "১৯৪২", "সুলতান", "মুঘল", "পাল",
    "সেন", "মৌর্য", "গুপ্ত", "জনপদ", "পুণ্ড্র", "সমতট", "বঙ্গ", "গৌড়", "গৌড়", "হরিকেল",
    "ইখতিয়ার", "বখতিয়ার", "বখতিয়ার", "শশাঙ্ক", "আকবর", "শায়েস্তা", "শায়েস্তা", "ব্রিটিশ",
    "ফকির", "সন্ন্যাসী", "ফরায়েজি", "তিতুমীর", "হাজী শরীয়তুল্লাহ", "ইতিহাস", "আন্দোলন",
    "বাংলাদেশের স্বাধীন", "অপারেশন সার্চলাইট", "জেনোসাইড", "গণহত্যা", "স্বীকৃতি", "৭ মার্চ",
    "২৬ মার্চ", "১৬ ডিসেম্বর", "১৭ এপ্রিল", "২১ ফেব্রুয়ারি", "২১ ফেব্রুয়ারি", "যুক্তফ্রন্ট",
]

BD_CONST_GEO_KEYWORDS = [
    "সংবিধান", "অনুচ্ছেদ", "সংশোধনী", "রাষ্ট্রপতি", "প্রধানমন্ত্রী", "সংসদ", "স্পিকার",
    "বিচারপতি", "আদালত", "নির্বাচন কমিশন", "পিএসসি", "দুদক", "স্থানীয় সরকার", "উপজেলা",
    "জেলা", "বিভাগ", "নদী", "নদ", "পাহাড়", "পাহাড়", "পর্বত", "দ্বীপ", "হাওর", "বাঁওড়",
    "বিল", "বন", "সুন্দরবন", "সীমান্ত", "আয়তন", "আয়তন", "অর্থনীতি", "বাজেট", "জিডিপি",
    "মুদ্রা", "ব্যাংক", "রপ্তানি", "আমদানি", "রেমিট্যান্স", "বন্দর", "সেতু", "পদ্মা",
    "মেট্রোরেল", "উপজাতি", "নৃগোষ্ঠী", "চাকমা", "গারো", "সাঁওতাল", "মারমা", "ভাস্কর্য",
    "জাদুঘর", "স্থাপত্য", "কীর্তি", "শিল্পকলা", "পাহাড়পুর", "মহাস্থানগড়", "ময়নামতি",
    "বাংলাদেশের", "ঢাকা", "চট্টগ্রাম", "সিলেট", "রাজশাহী", "খুলনা", "বরিশাল", "রংপুর",
    "ময়মনসিংহ", "সেন্টমার্টিন", "বঙ্গোপসাগর", "জনসংখ্যা", "আদমশুমারি", "শিক্ষা", "কৃষি",
]

INTL_KEYWORDS = [
    "জাতিসংঘ", "united nations", "un ", "who", "unesco", "unicef", "imf", "world bank",
    "wto", "nato", "saarc", "asean", "eu", "european union", "oic", "brics", "bimstec",
    "opec", "commonwealth", "g7", "g20", "icj", "icc", "রাজধানী", "capital", "currency",
    "প্রণালী", "strait", "খাল", "canal", "মরুভূমি", "desert", "মহাদেশ", "continent",
    "সীমারেখা", "লাইন", "line", "সদর দপ্তর", "headquarter", "চুক্তি", "treaty", "সম্মেলন",
    "বিশ্বযুদ্ধ", "world war", "বিপ্লব", "revolution", "নোবেল", "nobel", "অস্কার",
    "পুলিৎজার", "বুকার", "বিশ্বকাপ", "world cup", "অলিম্পিক", "olympic", "সংস্থা",
    "পারমাণবিক", "মহাশূন্য", "নাসা", "জলবায়ু", "জলবায়ু", "cop", "sdg", "মহাসাগর",
    "ocean", "sea", "river", "mountain", "parliament", "agency", "organization",
]

MARITIME_KEYWORDS = [
    "সমুদ্র", "সাগর", "মহাসাগর", "বন্দর", "চট্টগ্রাম বন্দর", "মোংলা", "পায়রা", "পায়রা",
    "মাতারবাড়ি", "মাতারবাড়ী", "unclos", "itlos", "imo", "maritime", "sea", "ocean",
    "port", "canal", "strait", "খাল", "প্রণালী", "উপকূল", "জলসীমা", "নটিক্যাল", "সুনীল",
    "blue economy", "জাহাজ", "নৌ", "দ্বীপ", "island", "bay of bengal", "বঙ্গোপসাগর",
    "মহীসোপান", "eez", "সেন্টমার্টিন", "সুয়েজ", "সুয়েজ", "পানামা", "মালাক্কা", "হরমুজ",
]


def classify_bucket(rec: dict) -> str:
    sub = rec.get("source_subject", "")
    unis = set(rec.get("source_universities", []))
    txt = (rec["question_text"] + " " + " ".join(rec.get("topic_tags", []))).lower()

    if sub == "Analytical" or "বুদ্ধিমত্তা" in txt or "মানসিক দক্ষতা" in txt or "analytical" in txt:
        return "delta_bmu_maritime_analytical"

    if sub in ("JU_History", "JU_Journalism", "JU_FineArts"):
        return "delta_ju_humanities"

    if sub in ("Bangla", "Marine_Bangla"):
        if any(k in txt for k in HSC_1ST_KEYWORDS):
            return "bangla_1st_paper"
        if any(k in txt for k in BN_GRAMMAR_KEYWORDS):
            return "bangla_grammar"
        if any(k in txt for k in BN_LIT_KEYWORDS):
            return "bangla_literature"
        return "bangla_grammar"

    if sub in ("English", "Marine_English"):
        if any(k in txt for k in EN_LIT_KEYWORDS):
            return "english_literature"
        if any(k in txt for k in EN_VOCAB_KEYWORDS):
            return "english_vocab_prep"
        # BUP English phrasing heavy on vocab/reading/comprehension
        if "bup" in unis and len(rec["question_text"]) > 140:
            return "delta_bup_fass"
        return "english_grammar"

    # GK / Marine_GK
    if sub == "Marine_GK" or any(k in txt for k in MARITIME_KEYWORDS):
        # Keep pure straits/canals/maritime in maritime delta if strong match
        if sub == "Marine_GK" or any(k in txt for k in ["unclos", "itlos", "imo", "maritime", "নটিক্যাল", "সুনীল", "blue economy", "মাতারবাড়ি", "পায়রা বন্দর", "পায়রা বন্দর", "মোংলা বন্দর", "সুয়েজ", "সুয়েজ", "পানামা খাল", "মালাক্কা", "হরমুজ", "মহীসোপান", "eez"]):
            return "delta_bmu_maritime_analytical"

    # Recent current affairs (2024-2026)
    max_y = max(rec.get("years", [0])) if rec.get("years") else 0
    if any(k in txt for k in ["২০২৪", "২০২৫", "২০২৬", "2024", "2025", "2026", "জুলাই গণঅভ্যুত্থান", "অন্তর্বর্তী", "নোবেল পুরস্কার ২০২৫", "নোবেল পুরস্কার ২০২৬", "আবু সাঈদ"]):
        if any(k in txt for k in ["২০২৫", "২০২৬", "2025", "2026", "জুলাই গণঅভ্যুত্থান", "অন্তর্বর্তী", "আবু সাঈদ"]):
            return "current_affairs_2024_2026"

    # BUP English-phrased GK -> delta_bup_fass
    is_mostly_ascii = sum(1 for ch in rec["question_text"] if ch.isascii() and ch.isalpha()) > 15
    if "bup" in unis and is_mostly_ascii:
        return "delta_bup_fass"

    if any(k in txt for k in ["দর্শন", "প্রত্নতত্ত্ব", "সাংবাদিকতা", "সংবাদপত্র", "চারুকলা", "ভাস্কর", "চিত্রশিল্পী", "সিন্ধু সভ্যতা", "মিশরীয়", "গ্রিক", "রোমান", "রেনেসাঁ", "ফরাসি বিপ্লব", "শিল্প বিপ্লব"]):
        return "delta_ju_humanities"

    if any(k in txt for k in BD_HIST_KEYWORDS):
        return "gk_bd_history"
    if any(k in txt for k in INTL_KEYWORDS):
        return "gk_international"
    if any(k in txt for k in BD_CONST_GEO_KEYWORDS):
        return "gk_bd_const_geo"
    return "gk_bd_const_geo" if not is_mostly_ascii else "gk_international"


def compute_score(rec: dict) -> float:
    exam_tags = rec.get("exam_tags", [])
    unis = set(rec.get("source_universities", []))
    years = rec.get("years", [])
    max_y = max(years) if years else 0
    satt_cnt = rec.get("satt_exam_count", 1)

    has_jnu_b = (
        has_exam_match(exam_tags, [r"jnu\s*b", r"জবি.*খ", r"জগন্নাথ.*খ", r"জগন্নাথ.*b", r"b unit"])
        or ("jagannath-university" in unis and has_exam_match(exam_tags, [r"b\b", r"খ", r"কলা", r"আইন", r"মানবিক"]))
    )
    has_ju_c = (
        has_exam_match(exam_tags, [r"ju\s*c", r"জাবি.*c", r"জাবি.*সি", r"জাহাঙ্গীর.*c", r"c unit", r"c1"])
        or ("jahangirnagar-university" in unis and has_exam_match(exam_tags, [r"c\b", r"সি", r"কলা", r"মানবিক", r"আইন"]))
    )
    has_bup = "bup" in unis or has_exam_match(exam_tags, [r"bup", r"fass"])
    has_du_gst_b = has_exam_match(exam_tags, [r"du\s*b", r"ঢাবি.*খ", r"gst\s*b", r"গুচ্ছ.*খ", r"গুচ্ছ.*b"]) or (
        ("dhaka-university" in unis or "gucch-biswbidzalygst" in unis)
        and has_exam_match(exam_tags, [r"b\b", r"খ", r"মানবিক", r"কলা"])
    )

    score = (
        (3.0 if has_jnu_b else 0.0)
        + (2.0 if has_ju_c else 0.0)
        + (2.0 if has_bup else 0.0)
        + (1.5 if has_du_gst_b else 0.0)
        + min(satt_cnt, 10) * 1.5
        + (2.0 if max_y >= 2024 else 0.0)
        + (1.5 if len(unis) >= 2 else 0.0)
    )
    # Small bonus if from JnU/JU/BUP directly even without explicit unit tag
    if "jagannath-university" in unis and not has_jnu_b:
        score += 1.0
    if "jahangirnagar-university" in unis and not has_ju_c:
        score += 0.6
    return round(score, 2)


def main():
    if not RAW_FILE.exists():
        print(f"ERROR: {RAW_FILE} not found!", file=sys.stderr)
        sys.exit(1)

    raw_count = 0
    malformed = 0
    mismatch_count = 0
    merged = {}
    stem_to_id = {}

    with open(RAW_FILE, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            raw_count += 1
            try:
                rec = json.loads(line)
            except json.JSONDecodeError:
                malformed += 1
                continue

            q_text = norm_text(rec.get("question_text", ""))
            opts = [norm_text(o) for o in rec.get("options", []) if norm_text(o)]
            ans = rec.get("raw_answer_idx")
            if not q_text or len(opts) != 4 or ans not in (1, 2, 3, 4):
                malformed += 1
                continue
            if rec.get("answer_mismatch"):
                mismatch_count += 1

            # Skip obvious science/commerce-only items
            if is_science_or_commerce_only(rec):
                continue

            sk = stem_key(q_text)
            if len(sk) < 3:
                malformed += 1
                continue

            qid = rec.get("question_id") or f"stem_{abs(hash(sk))}"
            canonical_id = qid if qid in merged else stem_to_id.get(sk, qid)

            if canonical_id not in merged:
                merged[canonical_id] = {
                    "question_id": canonical_id,
                    "question_text": q_text,
                    "options": opts,
                    "raw_answer_idx": ans,
                    "answer_mismatch": bool(rec.get("answer_mismatch")),
                    "source_subject": rec.get("source_subject", ""),
                    "source_subjects": [rec.get("source_subject", "")],
                    "source_universities": [rec.get("source_university", "")],
                    "exam_tags": list(rec.get("exam_tags", [])),
                    "topic_tags": list(rec.get("topic_tags", [])),
                    "years": list(rec.get("years", [])),
                    "satt_exam_count": int(rec.get("satt_exam_count", 1)),
                    "source_url": rec.get("source_url", ""),
                }
                stem_to_id[sk] = canonical_id
            else:
                m = merged[canonical_id]
                u = rec.get("source_university", "")
                if u and u not in m["source_universities"]:
                    m["source_universities"].append(u)
                sb = rec.get("source_subject", "")
                if sb and sb not in m["source_subjects"]:
                    m["source_subjects"].append(sb)
                for et in rec.get("exam_tags", []):
                    if et not in m["exam_tags"]:
                        m["exam_tags"].append(et)
                for tt in rec.get("topic_tags", []):
                    if tt not in m["topic_tags"]:
                        m["topic_tags"].append(tt)
                for y in rec.get("years", []):
                    if y not in m["years"]:
                        m["years"].append(y)
                m["years"].sort()
                m["satt_exam_count"] = max(m["satt_exam_count"], int(rec.get("satt_exam_count", 1)))
                m["answer_mismatch"] = m["answer_mismatch"] or bool(rec.get("answer_mismatch"))

    # Classify & score
    by_bucket = defaultdict(list)
    uni_counter = Counter()
    for rec in merged.values():
        rec["topic_bucket"] = classify_bucket(rec)
        rec["signal_score"] = compute_score(rec)
        by_bucket[rec["topic_bucket"]].append(rec)
        for u in rec["source_universities"]:
            uni_counter[u] += 1

    # Sort each bucket by signal score desc, exam count desc
    for b in by_bucket:
        by_bucket[b].sort(key=lambda x: (x["signal_score"], x["satt_exam_count"], max(x["years"] or [0])), reverse=True)

    # Clean train/holdout split:
    # Reserve every 4th-to-6th item (well-distributed mid-high tier real PYQs, never top 120 per bucket)
    # so study bank gets the highest-signal items AND mock tests get real, unseen, non-overlapping PYQs.
    ranked_out = {}
    holdout_pool = defaultdict(list)

    for b, items in by_bucket.items():
        # Target holdout quotas per bucket
        holdout_quota = {
            "bangla_1st_paper": 35,
            "bangla_grammar": 50,
            "bangla_literature": 35,
            "english_grammar": 55,
            "english_vocab_prep": 55,
            "english_literature": 30,
            "gk_bd_history": 45,
            "gk_bd_const_geo": 45,
            "gk_international": 45,
            "current_affairs_2024_2026": 15,
            "delta_ju_humanities": 35,
            "delta_bup_fass": 45,
            "delta_bmu_maritime_analytical": 40,
        }.get(b, 25)

        train_items = []
        hold_items = []
        # Skip the absolute top 40% (reserved for Super-MCQ bank), pick cleanly from the rest (preferring clean non-mismatched keys)
        cutoff = min(max(45, len(items) // 3), len(items))
        for idx, it in enumerate(items):
            if idx >= cutoff and len(hold_items) < holdout_quota and not it["answer_mismatch"]:
                hold_items.append(it)
            else:
                train_items.append(it)

        # If a small bucket didn't fill holdout after cutoff, leave train >= 15 and top up from tail
        if len(hold_items) < min(15, holdout_quota) and len(train_items) > 25:
            needed = min(15, holdout_quota) - len(hold_items)
            moved = train_items[-needed:]
            train_items = train_items[:-needed]
            hold_items.extend(moved)

        ranked_out[b] = train_items[:160]  # keep top 160 high-signal PYQs per bucket for authoring
        holdout_pool[b] = hold_items

    with open(RANKED_FILE, "w", encoding="utf-8") as f:
        json.dump(ranked_out, f, ensure_ascii=False, indent=2)

    with open(HOLDOUT_FILE, "w", encoding="utf-8") as f:
        json.dump(holdout_pool, f, ensure_ascii=False, indent=2)

    stats = {
        "raw_count": raw_count,
        "malformed_skipped": malformed,
        "answer_mismatch_flagged": mismatch_count,
        "unique_count": len(merged),
        "by_university": dict(uni_counter.most_common()),
        "by_bucket_total": {b: len(items) for b, items in sorted(by_bucket.items())},
        "by_bucket_ranked_saved": {b: len(items) for b, items in sorted(ranked_out.items())},
        "by_bucket_holdout": {b: len(items) for b, items in sorted(holdout_pool.items())},
        "top_repeats": [
            {
                "bucket": b,
                "q": it["question_text"][:90],
                "score": it["signal_score"],
                "satt_exam_count": it["satt_exam_count"],
                "unis": it["source_universities"],
            }
            for b, items in sorted(ranked_out.items())
            for it in items[:2]
        ],
    }
    with open(STATS_FILE, "w", encoding="utf-8") as f:
        json.dump(stats, f, ensure_ascii=False, indent=2)

    print("=== PROCESSING & RANKING COMPLETE ===")
    print(f"Raw scraped: {raw_count} | Malformed skipped: {malformed} | Answer mismatches flagged: {mismatch_count}")
    print(f"Unique Humanities PYQs: {len(merged)}")
    print("\nBy University:")
    for u, c in uni_counter.most_common():
        print(f"  {u}: {c}")
    print("\nBy Topic Bucket (total | ranked_saved | holdout):")
    for b in sorted(by_bucket.keys()):
        print(f"  {b:32s}: {len(by_bucket[b]):4d} | {len(ranked_out[b]):3d} | {len(holdout_pool[b]):3d}")


if __name__ == "__main__":
    main()
