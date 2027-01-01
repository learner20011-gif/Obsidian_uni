import json
import random
import re
import sys
import unicodedata
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

DATA_DIR = Path(__file__).resolve().parent / "data"
MODULES_DIR = DATA_DIR / "modules"
MOCKS_DIR = DATA_DIR / "mocks"
MOCKS_DIR.mkdir(parents=True, exist_ok=True)
HOLDOUT_FILE = DATA_DIR / "holdout_mocks_pool.json"


def norm_stem(s: str) -> str:
    s = unicodedata.normalize("NFC", s or "").lower()
    return re.sub(r"[^\w\u0980-\u09ff]", "", s)


def load_study_stems() -> set[str]:
    stems = set()
    for mf in sorted(MODULES_DIR.glob("*.json")):
        mod = json.loads(mf.read_text(encoding="utf-8"))
        for q in mod.get("questions", []):
            stems.add(norm_stem(q.get("question", "")))
    return stems


def bn_ratio(s: str) -> float:
    bn = sum(1 for c in s if "\u0980" <= c <= "\u09ff")
    en = sum(1 for c in s if c.isascii() and c.isalpha())
    return bn / max(1, bn + en)


def ascii_ratio(s: str) -> float:
    bn = sum(1 for c in s if "\u0980" <= c <= "\u09ff")
    en = sum(1 for c in s if c.isascii() and c.isalpha())
    return en / max(1, bn + en)


def is_clean_item(it: dict) -> bool:
    q = (it.get("question_text") or "").strip()
    opts = it.get("options") or []
    ans = it.get("raw_answer_idx")
    if len(q) < 6 or len(q) > 360:
        return False
    if len(opts) != 4 or any(not str(o).strip() for o in opts):
        return False
    if len({o.strip().lower() for o in opts}) < 4:
        return False
    if ans not in (1, 2, 3, 4):
        return False
    # Skip image-dependent, tech/math, stale current-office, or missing-passage stems
    low = (q + " " + " ".join(opts)).lower()
    bad_markers = [
        "প্রদত্ত চিত্র", "উপরের চিত্র", "নিচের চিত্র", "figure below", "shown below",
        "diagram", "following passage", "in the passage", "the passage says",
        "according to the passage", "from the passage", "ambergris",
        "prosperity in one industry", "উদ্দীপক", "অনুচ্ছেদটি", "এই চিত্র", "চিত্রের",
        "plc", "পিএলসি", "sfc", "programming", "voltage", "resistor", "circuit",
        "molecule", "enzyme", "velocity", "acceleration", "matrix", "derivative",
        "integral", "বর্তমান ক্যাপ্টেন", "current captain", "বর্তমান প্রধানমন্ত্রী",
        "বর্তমান রাষ্ট্রপতি", "২ জন শিক্ষক ও ৪ জন ছাত্রের সমন্বয়ে",
    ]
    if any(b in low for b in bad_markers):
        return False
    # Word-boundary check for short tech abbreviations
    if re.search(r"\b(dna|rna|debit|credit|ledger|balance sheet)\b", low):
        return False
    return True


def passes_section_lang(it: dict, section: str) -> bool:
    q = (it.get("question_text") or "").strip()
    low = q.lower()
    if "বাংলা" in section:
        if bn_ratio(q) < 0.50:
            return False
        if any(k in low for k in ["reflection on the revolution in france", "french revolution"]):
            return False
    elif "English" in section:
        is_translation = any(k in low for k in ["translation", "translate", "ইংরেজি অনুবাদ", "ইংরেজিতে"])
        if not is_translation and ascii_ratio(q) < 0.65:
            return False
    return True


def make_short_note(it: dict) -> str:
    unis = ", ".join(
        {
            "jagannath-university": "JnU",
            "jahangirnagar-university": "JU",
            "bup": "BUP",
            "dhaka-university": "DU",
            "gucch-biswbidzalygst": "GST",
            "bangladesh-marine-academy": "BMA",
            "topic": "PYQ",
        }.get(u, u)
        for u in it.get("source_universities", [])[:2]
    )
    tags = [t for t in it.get("exam_tags", [])[:2]]
    badge = " · ".join(tags) if tags else unis
    topic = it.get("topic_tags", [""])[0] if it.get("topic_tags") else ""
    if topic:
        return f"{badge} ({topic})" if badge else topic
    return badge or "Verified PYQ"


def to_mock_q(it: dict, section: str, is_en: bool = False) -> dict:
    q_txt = it["question_text"].strip().replace("Nibon Hidankyo", "Nihon Hidankyo")
    opts = [o.strip().replace("Nibon Hidankyo", "Nihon Hidankyo") for o in it["options"][:4]]
    return {
        "section": section,
        "question": q_txt,
        "options": opts,
        "correct_idx": int(it["raw_answer_idx"]) - 1,  # convert 1-based -> 0-based
        "short_note": make_short_note(it),
        "is_en": is_en,
    }


# Extra curated UNSEEN Maritime GK & Analytical Ability questions exclusively for BMU Mock 04
# (verified distinct from Module 13 BM-01..BM-25!)
EXTRA_BMU_MARITIME = [
    {
        "section": "GK & Maritime Affairs (25)",
        "question": "বাংলাদেশের সবচেয়ে প্রাচীন সমুদ্রবন্দর কোনটি?",
        "options": ["মোংলা বন্দর", "চট্টগ্রাম বন্দর", "পায়রা বন্দর", "মাতারবাড়ী বন্দর"],
        "correct_idx": 1,
        "short_note": "চট্টগ্রাম বন্দর বাংলাদেশের প্রাচীনতম ও বৃহত্তম সমুদ্রবন্দর (প্রতিষ্ঠা: ১৮৮৭/প্রাচীন বাণিজ্য কেন্দ্র)।",
        "is_en": False,
    },
    {
        "section": "GK & Maritime Affairs (25)",
        "question": "মোংলা সমুদ্রবন্দর কোন নদীর তীরে অবস্থিত?",
        "options": ["কর্ণফুলী", "পশুর", "মেঘনা", "রূপসা"],
        "correct_idx": 1,
        "short_note": "মোংলা বন্দর বাগেরহাট জেলায় পশুর নদীর তীরে অবস্থিত।",
        "is_en": False,
    },
    {
        "section": "GK & Maritime Affairs (25)",
        "question": "UNCLOS 1982 চুক্তিটি কোন সালে কার্যকর (enter into force) হয়?",
        "options": ["১৯৮২ সালে", "১৯৮৬ সালে", "১৯৯৪ সালে", "২০০১ সালে"],
        "correct_idx": 2,
        "short_note": "UNCLOS স্বাক্ষরিত হয় ১০ ডিসেম্বর ১৯৮২, কার্যকর হয় ১৬ নভেম্বর ১৯৯৪।",
        "is_en": False,
    },
    {
        "section": "GK & Maritime Affairs (25)",
        "question": "আন্তর্জাতিক সমুদ্র আইন ট্রাইব্যুনাল (ITLOS)-এর সদর দপ্তর কোন দেশে অবস্থিত?",
        "options": ["নেদারল্যান্ডস", "জার্মানি", "যুক্তরাজ্য", "সুইজারল্যান্ড"],
        "correct_idx": 1,
        "short_note": "ITLOS-এর সদর দপ্তর জার্মানির হামবুর্গে; PCA-এর সদর দপ্তর নেদারল্যান্ডসের দ্য হেগে।",
        "is_en": False,
    },
    {
        "section": "GK & Maritime Affairs (25)",
        "question": "পানামা খাল কোন দুটি মহাসাগরকে যুক্ত করেছে?",
        "options": ["ভারত ও প্রশান্ত মহাসাগর", "আটলান্টিক ও প্রশান্ত মহাসাগর", "আটলান্টিক ও ভারত মহাসাগর", "আর্কটিক ও আটলান্টিক মহাসাগর"],
        "correct_idx": 1,
        "short_note": "পানামা খাল আটলান্টিক ও প্রশান্ত মহাসাগরকে যুক্ত করেছে (১৯১৪ সালে চালু)।",
        "is_en": False,
    },
    {
        "section": "GK & Maritime Affairs (25)",
        "question": "বাংলাদেশের একমাত্র প্রবাল দ্বীপ সেন্টমার্টিনের অপর নাম কী?",
        "options": ["সোনাদিয়া", "নারিকেল জিঞ্জিরা", "ছেঁড়া দ্বীপ", "নিঝুম দ্বীপ"],
        "correct_idx": 1,
        "short_note": "সেন্টমার্টিন দ্বীপের স্থানীয় নাম নারিকেল জিঞ্জিরা (কক্সবাজারের টেকনাফ উপজেলা)।",
        "is_en": False,
    },
    {
        "section": "GK & Maritime Affairs (25)",
        "question": "বঙ্গোপসাগরের তীরবর্তী বাংলাদেশের মোট উপকূলীয় জেলার সংখ্যা কয়টি?",
        "options": ["১২টি", "১৫টি", "১৯টি", "২২টি"],
        "correct_idx": 2,
        "short_note": "সরকারি উপকূলীয় নীতিমালা অনুযায়ী বাংলাদেশের ১৯টি উপকূলীয় জেলা (১২টি সরাসরি সমুদ্রসংলগ্ন)।",
        "is_en": False,
    },
    {
        "section": "GK & Maritime Affairs (25)",
        "question": "১ নটিক্যাল মাইল (Nautical Mile) সমান কত কিলোমিটার?",
        "options": ["১.৬০৯ কিমি", "১.৮৫২ কিমি", "২.০১২ কিমি", "১.৫০৫ কিমি"],
        "correct_idx": 1,
        "short_note": "১ নটিক্যাল মাইল = ১.৮৫২ কিমি (আর ১ স্থল মাইল = ১.৬০৯ কিমি)।",
        "is_en": False,
    },
    {
        "section": "GK & Maritime Affairs (25)",
        "question": "বাব-আল-মান্দেব প্রণালী কোন দুটি জলরাশিকে যুক্ত করেছে?",
        "options": ["পারস্য উপসাগর ও আরব সাগর", "লোহিত সাগর ও এডেন উপসাগর", "ভূমধ্যসাগর ও আটলান্টিক মহাসাগর", "কৃষ্ণ সাগর ও মর্মর সাগর"],
        "correct_idx": 1,
        "short_note": "বাব-আল-মান্দেব (Gate of Tears) লোহিত সাগর ও এডেন উপসাগরকে যুক্ত করে।",
        "is_en": False,
    },
    {
        "section": "GK & Maritime Affairs (25)",
        "question": "বাংলাদেশ মেরিটাইম ইউনিভার্সিটির (BMU) বর্তমান স্থায়ী/মূল ক্যাম্পাস কোথায় পরিকল্পনাধীন ও অস্থায়ী কার্যক্রম কোথায় অবস্থিত?",
        "options": ["চট্টগ্রাম স্থায়ী, ঢাকা (মিরপুর পল্লবী) অস্থায়ী", "খুলনা স্থায়ী, রাজশাহী অস্থায়ী", "কক্সবাজার স্থায়ী, সিলেট অস্থায়ী", "পটুয়াখালী স্থায়ী, বরিশাল অস্থায়ী"],
        "correct_idx": 0,
        "short_note": "BMU-এর অস্থায়ী ক্যাম্পাস মিরপুর-১২ (পল্লবী), ঢাকা এবং স্থায়ী ক্যাম্পাস চট্টগ্রামের হামিদচরে।",
        "is_en": False,
    },
]

EXTRA_BMU_ANALYTICAL = [
    {
        "section": "Analytical Ability & Critical Reasoning (25)",
        "question": "Find the next number in the series: 3, 6, 12, 24, 48, ?",
        "options": ["72", "84", "96", "108"],
        "correct_idx": 2,
        "short_note": "প্রতিটি পদ আগেরটির দ্বিগুণ: 48 × 2 = 96।",
        "is_en": True,
    },
    {
        "section": "Analytical Ability & Critical Reasoning (25)",
        "question": "If BOOK is coded as 43 (sum of letter positions A=1..Z=26), what is the code for PEN?",
        "options": ["33", "35", "37", "39"],
        "correct_idx": 1,
        "short_note": "P(16) + E(5) + N(14) = 35।",
        "is_en": True,
    },
    {
        "section": "Analytical Ability & Critical Reasoning (25)",
        "question": "রহিম পূর্ব দিকে ৫ কিমি গিয়ে বামে ঘুরে ১২ কিমি হাঁটল। শুরুর স্থান থেকে তার সরাসরি দূরত্ব কত?",
        "options": ["১৭ কিমি", "১৩ কিমি", "১৫ কিমি", "১০ কিমি"],
        "correct_idx": 1,
        "short_note": "পিথাগোরাস ত্রয়ী (5, 12, 13): √(25 + 144) = √169 = 13 কিমি।",
        "is_en": False,
    },
    {
        "section": "Analytical Ability & Critical Reasoning (25)",
        "question": "Odd one out: নিচের কোনটি অন্য তিনটি থেকে আলাদা?",
        "options": ["চট্টগ্রাম বন্দর", "মোংলা বন্দর", "পায়রা বন্দর", "বেনাপোল স্থলবন্দর"],
        "correct_idx": 3,
        "short_note": "প্রথম তিনটি সমুদ্রবন্দর, আর বেনাপোল স্থলবন্দর।",
        "is_en": False,
    },
    {
        "section": "Analytical Ability & Critical Reasoning (25)",
        "question": "একটি পণ্য ৫০০ টাকায় কিনে ২০% লাভে বিক্রি করলে বিক্রয়মূল্য কত হবে?",
        "options": ["৫২০ টাকা", "৫৫০ টাকা", "৬০০ টাকা", "৬২০ টাকা"],
        "correct_idx": 2,
        "short_note": "৫০০-এর ২০% = ১০০ টাকা; বিক্রয়মূল্য = ৫০০ + ১০০ = ৬০০ টাকা।",
        "is_en": False,
    },
    {
        "section": "Analytical Ability & Critical Reasoning (25)",
        "question": "যদি গতকালের আগের দিন রবিবার হয়, তবে আগামীকালের পরের দিন কী বার হবে?",
        "options": ["বুধবার", "বৃহস্পতিবার", "শুক্রবার", "শনিবার"],
        "correct_idx": 1,
        "short_note": "রবি(গতকালের আগে) → সোম(গতকাল) → মঙ্গল(আজ) → বুধ(আগামীকাল) → বৃহস্পতি(তার পরদিন)।",
        "is_en": False,
    },
    {
        "section": "Analytical Ability & Critical Reasoning (25)",
        "question": "SHIP : PORT :: AIRCRAFT : ?",
        "options": ["RAILWAY", "RUNWAY / AIRPORT", "HIGHWAY", "CANAL"],
        "correct_idx": 1,
        "short_note": "জাহাজ যেমন বন্দরে (Port) থামে, উড়োজাহাজ তেমনি বিমানবন্দরে/রানওয়েতে থামে।",
        "is_en": True,
    },
    {
        "section": "Analytical Ability & Critical Reasoning (25)",
        "question": "ঘড়িতে দুপুর ৩টা বাজে। ঘণ্টার কাঁটা ও মিনিটের কাঁটার মধ্যবর্তী কোণ কত ডিগ্রি?",
        "options": ["৬০°", "৭৫°", "৯০°", "১২০°"],
        "correct_idx": 2,
        "short_note": "৩ × ৩০° = ৯০° (মিনিটের কাঁটা ১২-তে, ঘণ্টার কাঁটা ৩-এ)।",
        "is_en": False,
    },
    {
        "section": "Analytical Ability & Critical Reasoning (25)",
        "question": "Statement: All judges are lawyers. Some lawyers are poets. Which conclusion definitely follows?",
        "options": ["All judges are poets.", "Some judges are poets.", "Some lawyers are judges.", "No poet is a judge."],
        "correct_idx": 2,
        "short_note": "সকল বিচারক আইনজীবী হলে অবশ্যই কিছু আইনজীবী বিচারক। অন্যগুলো নিশ্চিত নয়।",
        "is_en": True,
    },
    {
        "section": "Analytical Ability & Critical Reasoning (25)",
        "question": "A, B, C, D, E পাঁচজন এক সারিতে বসে আছে। B আছে A-এর ডানে, C আছে সবার বাঁয়ে, E আছে সবার ডানে। মাঝখানে (৩য় স্থানে) কে বসে আছে যদি D, B-এর ডানে থাকে?",
        "options": ["A", "B", "D", "C"],
        "correct_idx": 1,
        "short_note": "ক্রমটি হলো: C - A - B - D - E → মাঝখানে (৩য় স্থানে) B।",
        "is_en": False,
    },
]


def main():
    rng = random.Random(20270101)
    study_stems = load_study_stems()
    pool_raw = json.loads(HOLDOUT_FILE.read_text(encoding="utf-8"))

    # Filter & deduplicate holdout pool against study_stems
    used_stems = set(study_stems)
    buckets = {}
    for b, items in pool_raw.items():
        clean = []
        seen_local = set()
        for it in items:
            if not is_clean_item(it):
                continue
            sk = norm_stem(it["question_text"])
            if sk in used_stems or sk in seen_local:
                continue
            seen_local.add(sk)
            clean.append(it)
        buckets[b] = clean
        print(f"Clean unseen holdout [{b}]: {len(clean)}")

    def draw(bucket_order: list[str], count: int, prefer_unis: list[str], section: str, is_en: bool = False) -> list[dict]:
        picked = []
        candidates = []
        for b in bucket_order:
            for it in buckets.get(b, []):
                sk = norm_stem(it["question_text"])
                if sk in used_stems:
                    continue
                if not passes_section_lang(it, section):
                    continue
                u_set = set(it.get("source_universities", []))
                prio = 0
                for idx, pu in enumerate(prefer_unis):
                    if pu in u_set:
                        prio = len(prefer_unis) - idx
                        break
                candidates.append((prio, rng.random(), b, it))
        candidates.sort(key=lambda x: (x[0], x[1]), reverse=True)
        seen_in_draw = set()
        for _, _, b, it in candidates:
            if len(picked) >= count:
                break
            sk = norm_stem(it["question_text"])
            if sk in used_stems or sk in seen_in_draw:
                continue
            used_stems.add(sk)
            seen_in_draw.add(sk)
            picked.append(to_mock_q(it, section, is_en=is_en))
        return picked

    # ---------- MOCK 01: JnU B Unit (96Q: 32 BN, 32 EN, 32 GK) ----------
    m1_bn = draw(["bangla_1st_paper", "bangla_grammar", "bangla_literature"], 32, ["jagannath-university", "gucch-biswbidzalygst", "dhaka-university"], "বাংলা (32 Qs · 24 Marks)")
    m1_en = draw(["english_grammar", "english_vocab_prep", "english_literature"], 32, ["jagannath-university", "gucch-biswbidzalygst", "dhaka-university"], "English (32 Qs · 24 Marks)", is_en=True)
    m1_gk = draw(["gk_bd_history", "gk_bd_const_geo", "gk_international", "current_affairs_2024_2026"], 32, ["jagannath-university", "gucch-biswbidzalygst", "dhaka-university"], "সাধারণ জ্ঞান (32 Qs · 24 Marks)")
    mock1 = {
        "mock_id": "mock_01_jnu_b",
        "output_md": "06_Mock_Tests/Mock_01_JnU_B_Unit_96Q.md",
        "title": "মক টেস্ট ০১ — JnU B Unit (96 Qs · 72 Marks)",
        "exam_target": "JnU-B",
        "study_day": 12,
        "duration_min": 60,
        "mark_per_q": 0.75,
        "neg_mark": 0.25,
        "total_marks": 72,
        "expected_q_count": 96,
        "strategy_tip": "প্রতিটি প্রশ্নে গড়ে ৩৭.৫ সেকেন্ড! Round 1-এ নিশ্চিত প্রশ্নগুলো দ্রুত দাগাও। ৫০/৫০ সন্দেহ থাকলে ঝুঁকি নিতে পারো, কিন্তু সম্পূর্ণ অজানা প্রশ্ন অবশ্যই স্কিপ করো।",
        "questions": m1_bn + m1_en + m1_gk,
    }

    # ---------- MOCK 02: JU C Unit (80Q: 20 BN, 20 EN, 40 GK/Humanities) ----------
    m2_bn = draw(["bangla_1st_paper", "bangla_grammar", "bangla_literature"], 20, ["jahangirnagar-university", "dhaka-university"], "বাংলা (20 Marks)")
    m2_en = draw(["english_literature", "english_grammar", "english_vocab_prep"], 20, ["jahangirnagar-university", "jagannath-university"], "English (20 Marks)", is_en=True)
    m2_gk = draw(["delta_ju_humanities", "gk_bd_history", "gk_bd_const_geo", "gk_international", "current_affairs_2024_2026"], 40, ["jahangirnagar-university", "jagannath-university"], "সাধারণ জ্ঞান ও মানবিক বিষয় (40 Marks)")
    mock2 = {
        "mock_id": "mock_02_ju_c",
        "output_md": "06_Mock_Tests/Mock_02_JU_C_Unit_80Q.md",
        "title": "মক টেস্ট ০২ — JU C Unit (80 Qs · 80 Marks)",
        "exam_target": "JU-C",
        "study_day": 13,
        "duration_min": 55,
        "mark_per_q": 1.0,
        "neg_mark": 0.20,
        "total_marks": 80,
        "expected_q_count": 80,
        "strategy_tip": "JU C-তে অর্ধেক নম্বরই GK ও মানবিক বিষয় (ইতিহাস, দর্শন, সাংবাদিকতা, চারুকলা, প্রত্নতত্ত্ব) থেকে আসে। আগে GK দ্রুত শেষ করে বাংলা ও ইংরেজিতে সময় দাও।",
        "questions": m2_bn + m2_en + m2_gk,
    }

    # ---------- MOCK 03: BUP FASS (100Q: 40 EN, 40 GK, 20 BN) ----------
    m3_en = draw(["english_grammar", "english_vocab_prep", "english_literature"], 40, ["bup", "dhaka-university", "jahangirnagar-university"], "English (40 Marks)", is_en=True)
    m3_gk = draw(["delta_bup_fass", "gk_international", "gk_bd_const_geo", "gk_bd_history", "current_affairs_2024_2026"], 40, ["bup", "dhaka-university", "jagannath-university"], "General Knowledge (40 Marks)")
    m3_bn = draw(["bangla_grammar", "bangla_1st_paper", "bangla_literature"], 20, ["bup", "dhaka-university", "jagannath-university"], "বাংলা (20 Marks)")
    mock3 = {
        "mock_id": "mock_03_bup_fass",
        "output_md": "06_Mock_Tests/Mock_03_BUP_FASS_100Q.md",
        "title": "মক টেস্ট ০৩ — BUP FASS (100 Qs · 100 Marks · −0.50!)",
        "exam_target": "BUP-FASS",
        "study_day": 13,
        "duration_min": 60,
        "mark_per_q": 1.0,
        "neg_mark": 0.50,
        "total_marks": 100,
        "expected_q_count": 100,
        "strategy_tip": "সতর্কতা: −0.50 নেগেটিভ মার্কিং! অনুমান করলে স্কোর ধসে পড়বে। ৩টি অপশন বাদ দিতে না পারলে স্কিপ করাটাই সবচেয়ে বুদ্ধিমানের কাজ।",
        "questions": m3_en + m3_gk + m3_bn,
    }

    # ---------- MOCK 04: BMU FMGP (100Q: 25 BN, 25 EN, 25 GK+Maritime, 25 Analytical) ----------
    m4_bn = draw(["bangla_grammar", "bangla_1st_paper", "bangla_literature"], 25, ["jagannath-university", "gucch-biswbidzalygst", "dhaka-university"], "বাংলা (25 Marks)")
    m4_en = draw(["english_grammar", "english_vocab_prep", "english_literature"], 25, ["bup", "gucch-biswbidzalygst", "jagannath-university"], "English (25 Marks)", is_en=True)

    # Maritime GK (10 unseen curated) + 15 unseen holdout GK
    m4_gk_cur = []
    for q in EXTRA_BMU_MARITIME:
        sk = norm_stem(q["question"])
        if sk not in used_stems:
            used_stems.add(sk)
            m4_gk_cur.append(q)
    m4_gk = m4_gk_cur + draw(["gk_international", "gk_bd_const_geo", "gk_bd_history", "current_affairs_2024_2026"], 25 - len(m4_gk_cur), ["bangladesh-marine-academy", "jagannath-university", "dhaka-university"], "GK & Maritime Affairs (25)")

    # Analytical (from unseen delta_bmu_maritime_analytical holdout + curated unseen analytical)
    m4_an_cur = []
    for q in EXTRA_BMU_ANALYTICAL:
        sk = norm_stem(q["question"])
        if sk not in used_stems:
            used_stems.add(sk)
            m4_an_cur.append(q)
    m4_an_pool = draw(["delta_bmu_maritime_analytical"], 25 - len(m4_an_cur), ["jahangirnagar-university", "jagannath-university", "bangladesh-marine-academy"], "Analytical Ability & Critical Reasoning (25)")
    # Top up analytical if needed from remaining curated? check exact len
    m4_an = m4_an_pool + m4_an_cur
    if len(m4_an) < 25:
        need = 25 - len(m4_an)
        m4_an += draw(["gk_international", "delta_ju_humanities", "english_vocab_prep"], need, ["jahangirnagar-university", "jagannath-university"], "Analytical Ability & Critical Reasoning (25)")

    mock4 = {
        "mock_id": "mock_04_bmu_fmgp",
        "output_md": "06_Mock_Tests/Mock_04_BMU_FMGP_100Q.md",
        "title": "মক টেস্ট ০৪ — BMU FMGP মেরিটাইম আর্টস/ল (100 Qs · 100 Marks)",
        "exam_target": "BMU-FMGP",
        "study_day": 14,
        "duration_min": 90,
        "mark_per_q": 1.0,
        "neg_mark": 0.25,
        "total_marks": 100,
        "expected_q_count": 100,
        "strategy_tip": "সময় ৯০ মিনিট — তাড়াহুড়ো করবে না! Analytical প্রশ্নগুলো খসড়া করে ঠান্ডা মাথায় সমাধান করবে। মেরিটাইম GK অংশে UNCLOS ও বন্দরগুলো আগে মিলিয়ে দাগাবে।",
        "questions": m4_bn + m4_en + m4_gk + m4_an,
    }

    for mk in [mock1, mock2, mock3, mock4]:
        out = MOCKS_DIR / f"{mk['mock_id']}.json"
        out.write_text(json.dumps(mk, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"[MOCK BUILT] {out.name}: {len(mk['questions'])} / {mk['expected_q_count']} Qs")


if __name__ == "__main__":
    main()
