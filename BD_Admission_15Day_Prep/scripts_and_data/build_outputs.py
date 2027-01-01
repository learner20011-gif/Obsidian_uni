import html
import json
import os
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent  # BD_Admission_15Day_Prep/
SCRIPTS_DATA = Path(__file__).resolve().parent / "data"
MODULES_DIR = SCRIPTS_DATA / "modules"
MOCKS_DIR = SCRIPTS_DATA / "mocks"
HTML_DIR = Path(__file__).resolve().parent / "html_build"
PDF_DIR = ROOT / "PDF_Booklets"
HTML_DIR.mkdir(parents=True, exist_ok=True)
PDF_DIR.mkdir(parents=True, exist_ok=True)

BN_LETTERS = ["ক", "খ", "গ", "ঘ"]
EN_LETTERS = ["A", "B", "C", "D"]


def is_english_stem(q: dict, mod_subject: str) -> bool:
    if mod_subject == "English":
        return True
    txt = q.get("question", "")
    ascii_letters = sum(1 for c in txt if c.isascii() and c.isalpha())
    bn_chars = sum(1 for c in txt if "\u0980" <= c <= "\u09ff")
    return ascii_letters > bn_chars * 1.5 and ascii_letters > 12


def opt_labels(q: dict, mod_subject: str) -> list[str]:
    return EN_LETTERS if is_english_stem(q, mod_subject) else BN_LETTERS


def tier_label(t: int) -> str:
    if t == 1:
        return "🔴 Tier 1 (অতি গুরুত্বপূর্ণ)"
    if t == 2:
        return "🟡 Tier 2 (গুরুত্বপূর্ণ)"
    return "🟢 Tier 3 (বোনাস/ইউনিট-ভিত্তিক)"


def tier_short(t: int) -> str:
    if t == 1:
        return "🔴 Tier 1"
    if t == 2:
        return "🟡 Tier 2"
    return "🟢 Tier 3"


def esc_cell(s: str) -> str:
    if s is None:
        return ""
    s = str(s).replace("\n", " ").strip()
    return s.replace("|", "\\|")


def h(s) -> str:
    if s is None:
        return ""
    return html.escape(str(s), quote=True)


def md_inline_to_html(s: str) -> str:
    """Convert minimal inline markdown (**bold**, `code`, *italic*) safely to HTML."""
    s = h(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"(?<!\*)\*([^\*\n]+)\*(?!\*)", r"<em>\1</em>", s)
    s = s.replace("\n", "<br/>")
    return s


def load_modules() -> list[dict]:
    files = sorted(MODULES_DIR.glob("*.json"))
    mods = []
    for f in files:
        with open(f, "r", encoding="utf-8") as fp:
            mods.append(json.load(fp))
    mods.sort(key=lambda m: (m.get("study_day", 99), m.get("id", "")))
    return mods


def load_mocks() -> list[dict]:
    if not MOCKS_DIR.exists():
        return []
    files = sorted(MOCKS_DIR.glob("*.json"))
    mocks = []
    for f in files:
        with open(f, "r", encoding="utf-8") as fp:
            mocks.append(json.load(fp))
    mocks.sort(key=lambda m: m.get("mock_id", ""))
    return mocks


def render_md_table(headers: list[str], rows: list[list[str]], prefix: str = "") -> list[str]:
    lines = []
    lines.append(f"{prefix}| " + " | ".join(esc_cell(c) for c in headers) + " |")
    lines.append(f"{prefix}| " + " | ".join(":---" for _ in headers) + " |")
    for row in rows:
        padded = list(row) + [""] * (len(headers) - len(row))
        lines.append(f"{prefix}| " + " | ".join(esc_cell(c) for c in padded[: len(headers)]) + " |")
    return lines


def render_module_md(mod: dict) -> str:
    qs = mod.get("questions", [])
    q_count = len(qs)
    tags = mod.get("tags", ["bd-admission"])
    exam_targets = mod.get("exam_targets", [])
    lines = [
        "---",
        f'title: "{mod["title"].replace(chr(34), chr(39))}"',
        f'subject: "{mod["subject"]}"',
        f'exam_targets: {json.dumps(exam_targets, ensure_ascii=False)}',
        f'tier: {mod.get("tier", 1)}',
        f'study_day: {mod.get("study_day", 1)}',
        f"question_count: {q_count}",
        f'est_minutes: {mod.get("est_minutes", 60)}',
        "status: todo",
        "mastery_pct: 0",
        "tags:",
    ]
    for tg in tags:
        lines.append(f"  - {tg}")
    lines += [
        "---",
        "",
        "[[00_Start_Here_15Day_Roadmap|← ১৫ দিনের মাস্টার রোডম্যাপে ফিরে যাও]]",
        "",
        f'# {mod["title"]}',
        "",
        f'> [!info] মডিউল সারসংক্ষেপ (Day {mod.get("study_day", 1)})',
        f'> **বিষয়:** {mod["subject"]} · **টার্গেট পরীক্ষা:** {", ".join(exam_targets)} · **প্রশ্নসংখ্যা:** {q_count}টি মাস্টার MCQ · **সময়:** ~{mod.get("est_minutes", 60)} মিনিট · **গুরুত্ব:** {tier_short(mod.get("tier", 1))}',
        ">",
        f'> {mod.get("intro_eli5", "")}',
        "",
    ]

    # Module reference tables
    ref_tables = mod.get("reference_tables", [])
    if ref_tables:
        lines.append("## দ্রুত রিভিশন রেফারেন্স টেবিল")
        lines.append("")
        for rt in ref_tables:
            lines.append(f'### {rt["title"]}')
            lines.append("")
            lines.extend(render_md_table(rt["headers"], rt["rows"]))
            lines.append("")

    # Super-MCQs
    lines.append(f"## হাই-সিগন্যাল সুপার-MCQ ব্যাংক ({q_count}টি)")
    lines.append("")
    lines.append("> [!tip] পড়ার নিয়ম")
    lines.append("> আগে নিজে প্রশ্ন ও ৪টি অপশন পড়ে উত্তর ঠিক করো। তারপর নিচের **উত্তর ও সহজ ব্যাখ্যা (ELI5)** বক্সে ক্লিক করে খোলো — এতে স্মৃতিতে ৩ গুণ বেশি থাকে!")
    lines.append("")

    for idx, q in enumerate(qs, start=1):
        labels = opt_labels(q, mod["subject"])
        badges = " · ".join(q.get("exam_badges", []))
        rep = q.get("repeat_count", 1)
        rep_txt = f"রিপিট: {rep}×" if rep > 1 else "হাই-সিগন্যাল"
        lines.append(f'### {q.get("qid", f"Q{idx}")}. {q["question"]}')
        lines.append(f'*{tier_short(q.get("tier", 1))} | সাবটপিক: {q.get("subtopic", "")} | `{badges}` | {rep_txt}*')
        lines.append("")
        for o_idx, opt in enumerate(q["options"][:4]):
            lines.append(f"- **{labels[o_idx]})** {opt}")
        lines.append("")

        c_idx = int(q["correct_idx"])
        c_label = labels[c_idx]
        c_text = q["options"][c_idx]

        lines.append("> [!success]- উত্তর ও সহজ ব্যাখ্যা (ELI5) — আগে নিজে চেষ্টা করো!")
        lines.append(f"> **সঠিক উত্তর:** **{c_label}) {c_text}**")
        lines.append(">")
        lines.append(f'> **সহজ ব্যাখ্যা (ELI5):** {q.get("eli5", "").replace(chr(10), chr(10) + "> ")}')
        lines.append(">")
        lines.append("> **৪-ইন-১ অপশন ব্যবচ্ছেদ (কেন সঠিক / অন্যগুলো কোন প্রশ্নের উত্তর):**")
        for line in q.get("option_autopsy", []):
            lines.append(f"> - {line}")
        lines.append(">")

        ft = q.get("family_table")
        if ft and ft.get("headers") and ft.get("rows"):
            lines.append(f'> **১ প্রশ্নে অনেক প্রশ্ন — {ft["title"]}:**')
            lines.append(">")
            lines.extend(render_md_table(ft["headers"], ft["rows"], prefix="> "))
            lines.append(">")

        trap = q.get("trap_alert", "")
        if trap:
            lines.append("> > [!warning] নেগেটিভ মার্কিং ফাঁদ (Trap Alert)")
            lines.append(f"> > {trap}")
        lines.append("")
        lines.append("---")
        lines.append("")

    return "\n".join(lines)


def render_mock_md(mock: dict) -> str:
    qs = mock.get("questions", [])
    lines = [
        "---",
        f'title: "{mock["title"].replace(chr(34), chr(39))}"',
        'subject: "Mock Test"',
        f'exam_targets: {json.dumps([mock["exam_target"]], ensure_ascii=False)}',
        "tier: 1",
        f'study_day: {mock.get("study_day", 12)}',
        f"question_count: {len(qs)}",
        f'est_minutes: {mock.get("duration_min", 60)}',
        "status: todo",
        "mastery_pct: 0",
        "tags:",
        "  - bd-admission",
        "  - mock-test",
        f'  - {mock["exam_target"].lower().replace(" ", "-")}',
        "---",
        "",
        "[[00_Start_Here_15Day_Roadmap|← ১৫ দিনের মাস্টার রোডম্যাপে ফিরে যাও]]",
        "",
        f'# {mock["title"]}',
        "",
        "> [!danger] পরীক্ষার নিয়ম ও নেগেটিভ মার্কিং",
        f'> **সময়:** {mock["duration_min"]} মিনিট · **মোট প্রশ্ন:** {len(qs)}টি · **প্রতি সঠিক:** +{mock["mark_per_q"]} · **প্রতি ভুল:** −{mock["neg_mark"]} · **মোট নম্বর:** {mock["total_marks"]}',
        ">",
        f'> **হিসাবের সূত্র:** `মোট স্কোর = (সঠিক × {mock["mark_per_q"]}) − (ভুল × {mock["neg_mark"]})`',
        ">",
        f'> **কৌশল:** {mock.get("strategy_tip", "")}',
        "",
    ]

    # Group by section
    current_sec = None
    for idx, q in enumerate(qs, start=1):
        sec = q.get("section", "General")
        if sec != current_sec:
            current_sec = sec
            lines.append(f"## {sec}")
            lines.append("")
        labels = EN_LETTERS if is_english_stem(q, "English" if "English" in sec or "Analytical" in sec and q.get("is_en") else "GK") else BN_LETTERS
        lines.append(f'**{idx}.** {q["question"]}')
        opts_inline = " &nbsp;&nbsp;|&nbsp;&nbsp; ".join(
            f"**{labels[i]})** {q['options'][i]}" for i in range(4)
        )
        lines.append(f"- {opts_inline}")
        lines.append("")

    # Detached answer key
    lines += [
        "---",
        "",
        "> [!abstract]- উত্তরমালা ও সংক্ষিপ্ত ব্যাখ্যা (পরীক্ষা শেষ না করে খুলবে না!)",
        "> | নং | উত্তর | বিভাগ | সংক্ষিপ্ত নোট / ব্যাখ্যা |",
        "> | :--- | :--- | :--- | :--- |",
    ]
    for idx, q in enumerate(qs, start=1):
        sec = q.get("section", "")
        labels = EN_LETTERS if is_english_stem(q, "English" if "English" in sec else "GK") else BN_LETTERS
        ci = int(q["correct_idx"])
        ans_str = f"{labels[ci]}) {q['options'][ci]}"
        note = q.get("short_note", "PYQ verified key")
        lines.append(f"> | {idx} | **{esc_cell(ans_str)}** | {esc_cell(sec)} | {esc_cell(note)} |")
    lines.append("")
    return "\n".join(lines)


def render_roadmap_md(mods: list[dict], mocks: list[dict], scrape_stats: dict) -> str:
    total_q = sum(len(m.get("questions", [])) for m in mods)
    total_mock_q = sum(len(mk.get("questions", [])) for mk in mocks)
    raw_n = scrape_stats.get("raw_count", 0)
    uniq_n = scrape_stats.get("unique_count", 0)

    def mod_link(mod_id: str) -> str:
        for m in mods:
            if m["id"] == mod_id:
                p = m["output_md"].replace(".md", "")
                return f"[[BD_Admission_15Day_Prep/{p}\\|{m['title']}]]"
        return mod_id

    def mock_link(mock_id: str) -> str:
        for mk in mocks:
            if mk["mock_id"] == mock_id:
                p = mk["output_md"].replace(".md", "")
                return f"[[BD_Admission_15Day_Prep/{p}\\|{mk['title']}]]"
        return mock_id

    lines = [
        "---",
        'title: "BD Humanities Admission — ১৫ দিনের মাস্টার রোডম্যাপ"',
        'subject: "Dashboard"',
        'exam_targets: ["JnU-B", "JU-C", "BUP-FASS", "BMU-FMGP"]',
        "tier: 1",
        "study_day: 0",
        f"question_count: {total_q}",
        "est_minutes: 30",
        "status: in-progress",
        "mastery_pct: 0",
        "tags:",
        "  - bd-admission",
        "  - roadmap",
        "  - dashboard",
        "---",
        "",
        "# BD মানবিক/কলা ভর্তি পরীক্ষা — ১৫ দিনের মাস্টার রোডম্যাপ",
        "",
        "> [!abstract] এই সিস্টেমটি কী এবং কেন এটি সাধারণ প্রশ্নব্যাংকের চেয়ে ১০ গুণ কার্যকর?",
        f"> ওয়েব থেকে সংগৃহীত **{raw_n}+** পাবলিক PYQ (**{uniq_n}+** ইউনিক মানবিক প্রশ্ন) বিশ্লেষণ, ডি-ডুপ্লিকেশন ও ফ্রিকোয়েন্সি র‍্যাংকিং করে মাত্র **{total_q}টি হাই-সিগন্যাল সুপার-MCQ** তৈরি করা হয়েছে।",
        "> প্রতিটি ১টি প্রশ্নে রয়েছে: **(১)** শূন্য থেকে সহজ বাংলা **ELI5 ব্যাখ্যা**, **(২)** **৪-ইন-১ অপশন ব্যবচ্ছেদ**, **(৩)** পুরো মাইক্রো-টপিক কভার করা **ফ্যামিলি টেবিল**, এবং **(৪)** **নেগেটিভ মার্কিং ফাঁদ (Trap Alert)**।",
        f"> এছাড়া অনুশীলনের জন্য **একদম আলাদা (অদেখা) PYQ দিয়ে তৈরি {len(mocks)}টি পূর্ণাঙ্গ মক টেস্ট ({total_mock_q}টি প্রশ্ন)** এবং প্রিন্ট করার জন্য **৩টি A4 PDF বুকলেট** দেওয়া আছে!",
        "",
        "## ১. ৪টি টার্গেট পরীক্ষার আসল মানবণ্টন ও নেগেটিভ মার্কিং",
        "",
        "| বিশ্ববিদ্যালয় ও ইউনিট | ধরন ও সময় | বিষয়ভিত্তিক মানবণ্টন | নেগেটিভ মার্কিং | আসল গেমপ্ল্যান |",
        "| :--- | :--- | :--- | :--- | :--- |",
        "| **JnU B Unit (মূল লক্ষ্য)** | 100% MCQ · 96 প্রশ্ন · **60 মি.** | বাংলা 32 (24) · ইংরেজি 32 (24) · GK 32 (24) = **72** (+28 GPA) | **−0.25** (প্রতিটি 0.75) | গতির খেলা (37.5 সে./প্রশ্ন)। তিন বিষয়ে সমান জোর + HSC বাংলা ১ম পত্র। |",
        "| **JU C Unit** | 100% MCQ · **80 নম্বর** · **55 মি.** | বাংলা 20 · ইংরেজি 20 · GK ও মানবিক বিষয় 40 (+20 GPA) | **−0.20 / −0.25** | ৫০% নম্বরই GK, ইতিহাস, সাহিত্য, সাংবাদিকতা, চারুকলা, দর্শন! |",
        "| **BUP FASS** | 100% MCQ · **100 নম্বর** · **60 মি.** | ইংরেজি 40 · GK (ইংরেজি ভাষা) 40 · বাংলা 20 | **−0.50 (ভয়ংকর!)** | অন্ধ অনুমান আত্মহত্যা! ৮০% ইংরেজি-নির্ভর। শুধু ৮০%+ নিশ্চিত হলে দাগাবা। |",
        "| **BMU FMGP (মেরিটাইম আর্টস/ল)** | 100% MCQ · **100 নম্বর** · **90 মি.** | বাংলা 25 · ইংরেজি 25 · GK+মেরিটাইম 25 · Analytical 25 | **−0.25** | সময় যথেষ্ট। UNCLOS, ITLOS/PCA, বন্দর, সুনীল অর্থনীতি ও লজিক্যাল রিজনিং। |",
        "",
        "## ২. নেগেটিভ মার্কিং বাঁচার সোনালি নিয়ম (Attempt vs Skip)",
        "",
        "- **JnU B (−0.25 প্রতি 0.75 নম্বরে):** ৪টি অপশনের মধ্যে **২টি বাদ দিতে পারলে (৫০/৫০)** ঝুঁকি নেওয়া গাণিতিকভাবে লাভজনক ($0.5\\times 0.75 - 0.5\\times 0.25 = +0.25$)। তবে একদম অজানা প্রশ্ন **অবশ্যই ছাড়বে**।",
        "- **BUP FASS (−0.50 প্রতি ১ নম্বরে):** ৫০/৫০ গেলেও লাভ মাত্র $+0.25$, আর ভুল হলে বিশাল ধাক্কা! **১০০% নিশ্চিত → দাগাও; ৩টি অপশন বাদ দিতে পেরেছো → দাগাও; ২টি বা তার বেশি সন্দেহ → স্কিপ!**",
        "- **JU C ও BMU FMGP (−0.20 বা −0.25):** আগে সব **নিশ্চিত প্রশ্ন (Round 1)** দাগিয়ে তারপর **৫০/৫০ প্রশ্ন (Round 2)** ভাবো।",
        "",
        "## ৩. ১৫ দিনের বাস্তবসম্মত অ্যাকশন প্ল্যান (চেকলিস্ট)",
        "",
        "| দিন | ফোকাস ও টার্গেট মডিউল | কাজ (সকাল → দুপুর → সন্ধ্যা) | সময় | অবস্থা |",
        "| :--- | :--- | :--- | :--- | :--- |",
        f"| **Day 1** | {mod_link('01_bangla_1st_paper')} | HSC বাংলা ১ম পত্র পুরো রেফারেন্স টেবিল + ২৫টি সুপার-MCQ + ইংরেজি বেসিক শুরু | ~3.5 ঘণ্টা | ☐ |",
        f"| **Day 2** | {mod_link('02_bangla_grammar')} (অংশ ১) + {mod_link('04_english_grammar')} (অংশ ১) | ধ্বনি, সন্ধি, সমাস, উপসর্গ + SVA, Right Form of Verbs, Conditionals | ~4 ঘণ্টা | ☐ |",
        f"| **Day 3** | {mod_link('02_bangla_grammar')} (অংশ ২) + {mod_link('04_english_grammar')} (অংশ ২) | কারক, বানান-বাক্য শুদ্ধি, বাগধারা + Voice, Narration, Modifiers, Parallelism | ~4 ঘণ্টা | ☐ |",
        f"| **Day 4** | {mod_link('03_bangla_literature')} + {mod_link('05_english_vocab')} (অংশ ১) | চর্যাপদ→আধুনিক যুগ + Appropriate Prepositions ও Group Verbs | ~4 ঘণ্টা | ☐ |",
        f"| **Day 5** | {mod_link('07_gk_bd_history')} (অংশ ১) + {mod_link('05_english_vocab')} (অংশ ২) | প্রাচীন-সুলতানি-মুঘল-ব্রিটিশ-১৯৫২ + Synonyms/Antonyms ও Spelling Traps | ~4 ঘণ্টা | ☐ |",
        f"| **Day 6** | {mod_link('07_gk_bd_history')} (অংশ ২) + {mod_link('05_english_vocab')} (শেষ) | ১৯৬৬–১৯৭১ মুক্তিযুদ্ধ, সেক্টর, বীরশ্রেষ্ঠ + Idioms ও Analogies | ~4 ঘণ্টা | ☐ |",
        f"| **Day 7** | {mod_link('08_gk_bd_const_geo')} (অংশ ১) + {mod_link('06_english_lit_reading')} | সংবিধানের অনুচ্ছেদ ও সংশোধনী + English Lit (JU C) ও Reading Hacks | ~4 ঘণ্টা | ☐ |",
        f"| **Day 8** | {mod_link('08_gk_bd_const_geo')} (অংশ ২) + {mod_link('09_gk_international')} (অংশ ১) | বাংলাদেশের ভূগোল-নদী-অর্থনীতি-নৃগোষ্ঠী + UN ও বিশ্ব সংস্থা | ~4 ঘণ্টা | ☐ |",
        f"| **Day 9** | {mod_link('09_gk_international')} (অংশ ২) + {mod_link('10_current_affairs_2024_2026')} | প্রণালী-খাল-চুক্তি-যুদ্ধ + ২০২৪–২০২৬ আপডেটেড কারেন্ট অ্যাফেয়ার্স | ~4 ঘণ্টা | ☐ |",
        f"| **Day 10** | {mod_link('11_delta_ju_c')} + {mod_link('12_delta_bup_fass')} | JU C মানবিক ডেল্টা + BUP FASS ইংরেজি-মাধ্যম GK ও −0.50 ড্রিল | ~4.5 ঘণ্টা | ☐ |",
        f"| **Day 11** | {mod_link('13_delta_bmu_maritime')} + সব মডিউলের লাল (Tier 1) রিভিশন | BMU মেরিটাইম আইন/বন্দর/UNCLOS + Analytical Ability | ~4.5 ঘণ্টা | ☐ |",
        f"| **Day 12** | {mock_link('mock_01_jnu_b')} + ভুল প্রশ্নের খাতা | ঘড়ি ধরে **60 মিনিটে** পরীক্ষা → নেগেটিভ স্কোর হিসাব → ভুলগুলোর রিভিশন | ~3 ঘণ্টা | ☐ |",
        f"| **Day 13** | {mock_link('mock_02_ju_c')} + {mock_link('mock_03_bup_fass')} | JU C (55 মি.) ও BUP FASS (60 মি., −0.50!) → ভুলগুলোর ব্যবচ্ছেদ | ~4 ঘণ্টা | ☐ |",
        f"| **Day 14** | {mock_link('mock_04_bmu_fmgp')} + `01_Cheat_Tables_Day15_Pocket_Sheet.pdf` | BMU (90 মি.) + সব ট্র্যাপ অ্যালার্ট ও রেফারেন্স টেবিল ঝালাই | ~4 ঘণ্টা | ☐ |",
        "| **Day 15** | **কোনো নতুন পড়া নয়!** | শুধু `01_Cheat_Tables_Day15_Pocket_Sheet.pdf` + মক টেস্টে ভুল করা প্রশ্ন ২ বার পড়া + পর্যাপ্ত ঘুম | ~2.5 ঘণ্টা | ☐ |",
        "",
        "## ৪. প্রিন্টেবল A4 PDF বুকলেটসমূহ",
        "",
        "### ফোল্ডারভিত্তিক ৫টি রঙিন PDF বুকলেট (`PDF_Booklets/By_Folder/` — ক্লিকেবল সূচিপত্র ও বুকমার্কসহ)",
        "- `PDF_Booklets/By_Folder/01_Bangla.pdf` — বাংলা সম্পূর্ণ বুকলেট (রোজউড থিম · ৩টি অধ্যায় · ৭৫ সুপার-MCQ)",
        "- `PDF_Booklets/By_Folder/02_English.pdf` — English সম্পূর্ণ বুকলেট (স্যাফায়ার থিম · ৩টি অধ্যায় · ৮০ সুপার-MCQ)",
        "- `PDF_Booklets/By_Folder/03_GK_Core_and_Current_Affairs.pdf` — সাধারণ জ্ঞান ও ২০২৪–২০২৬ কারেন্ট অ্যাফেয়ার্স (এমেরাল্ড থিম · ৪টি অধ্যায় · ৯৫ সুপার-MCQ)",
        "- `PDF_Booklets/By_Folder/05_Delta_Packs.pdf` — JU C, BUP FASS ও BMU ডেল্টা প্যাক (অ্যামেথিস্ট থিম · ৩টি অধ্যায় · ৬৫ সুপার-MCQ)",
        "- `PDF_Booklets/By_Folder/06_Mock_Tests.pdf` — ৪টি পূর্ণাঙ্গ মক টেস্ট + আলাদা উত্তরমালা (রঙিন পরীক্ষা-ভিত্তিক কোডিং · ৩৭৬টি অদেখা PYQ)",
        "",
        "### সম্মিলিত মাস্টার PDF বুকলেট (`PDF_Booklets/`)",
        "- `PDF_Booklets/00_Complete_15Day_Master_Booklet.pdf` — সম্পূর্ণ ১৫ দিনের গাইড + ১৩টি মডিউল (সব ELI5 ব্যাখ্যা ও ফ্যামিলি টেবিলসহ)।",
        "- `PDF_Booklets/01_Cheat_Tables_Day15_Pocket_Sheet.pdf` — শেষ ২ দিনের দ্রুত রিভিশনের জন্য শুধু সব রেফারেন্স টেবিল, ফ্যামিলি টেবিল ও ট্র্যাপ অ্যালার্ট।",
        "- `PDF_Booklets/02_Mock_Tests_Printable_Pack.pdf` — ৪টি পূর্ণাঙ্গ মক টেস্ট (স্কোরবক্স ও আলাদা উত্তরমালাসহ)।",
        "",
        "## ৫. লাইভ প্রগ্রেস ট্র্যাকার (Obsidian Base)",
        "",
        "![[00_Progress_Tracker.base]]",
        "",
    ]
    return "\n".join(lines)


def render_base_yaml() -> str:
    return """filters:
  and:
    - 'file.inFolder("BD_Admission_15Day_Prep")'
    - 'file.ext == "md"'
    - not:
        - 'file.basename == "00_Start_Here_15Day_Roadmap"'

formulas:
  tier_badge: 'if(tier == 1, "🔴 Tier 1", if(tier == 2, "🟡 Tier 2", "🟢 Tier 3"))'
  status_icon: 'if(status == "done", "✅ Done", if(status == "in-progress", "📖 Studying", "⏳ Todo"))'

properties:
  note.study_day:
    displayName: "Day"
  note.subject:
    displayName: "Subject"
  note.question_count:
    displayName: "MCQs"
  note.est_minutes:
    displayName: "Est. Min"
  note.status:
    displayName: "Status"
  note.mastery_pct:
    displayName: "Mastery %"
  formula.tier_badge:
    displayName: "Priority"
  formula.status_icon:
    displayName: "Progress"

views:
  - type: table
    name: "15-Day Plan"
    sort:
      - property: note.study_day
        direction: ASC
      - property: file.name
        direction: ASC
    order:
      - note.study_day
      - file.name
      - note.subject
      - formula.tier_badge
      - note.question_count
      - note.est_minutes
      - formula.status_icon
      - note.mastery_pct
    summaries:
      note.question_count: Sum
      note.est_minutes: Sum
      note.mastery_pct: Average

  - type: table
    name: "By Subject"
    groupBy:
      property: note.subject
      direction: ASC
    sort:
      - property: note.study_day
        direction: ASC
    order:
      - file.name
      - note.study_day
      - formula.tier_badge
      - note.question_count
      - formula.status_icon
      - note.mastery_pct

  - type: kanban
    name: "Study Board"
    groupBy:
      property: note.status
      direction: ASC
    groupOrder:
      - todo
      - in-progress
      - done
    order:
      - file.name
      - note.subject
      - note.study_day
      - note.question_count
      - formula.tier_badge
"""


COMMON_CSS = """
@page {
  size: A4;
  margin: 15mm 12mm 16mm 12mm;
}
* { box-sizing: border-box; }
body {
  font-family: 'Kalpurush', 'Nirmala UI', 'Noto Sans', sans-serif;
  font-size: 9.6pt;
  line-height: 1.5;
  color: #182230;
  margin: 0;
  padding: 0;
}
code {
  font-family: Consolas, 'Nirmala UI', monospace;
  font-size: 8.6pt;
  background: #f1f5f9;
  padding: 1px 4px;
  border-radius: 3px;
}
.cover {
  page-break-after: always;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  min-height: 258mm;
  padding: 20mm 16mm 16mm 16mm;
  border: 2.5pt solid #123c69;
  border-radius: 6px;
  background: linear-gradient(160deg, #f7fbff 0%, #ffffff 55%, #eef4fa 100%);
}
.cover-tag {
  display: inline-block;
  background: #123c69;
  color: #fff;
  font-size: 9pt;
  font-weight: 700;
  padding: 4px 12px;
  border-radius: 20px;
  letter-spacing: 0.4px;
}
.cover h1 {
  font-size: 25pt;
  line-height: 1.25;
  color: #0e2e52;
  margin: 16px 0 10px 0;
}
.cover-sub {
  font-size: 12pt;
  color: #3a4f66;
  margin: 0 0 18px 0;
}
.kpi-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 10px;
  margin: 18px 0;
}
.kpi-box {
  background: #fff;
  border: 1pt solid #c9d7e6;
  border-top: 3pt solid #123c69;
  border-radius: 4px;
  padding: 10px;
  text-align: center;
}
.kpi-num { font-size: 16pt; font-weight: 700; color: #123c69; }
.kpi-lbl { font-size: 8.2pt; color: #475569; margin-top: 2px; }
.toc-box {
  background: #ffffff;
  border: 1pt solid #cbd5e1;
  border-radius: 4px;
  padding: 12px 14px;
  margin-top: 12px;
}
.toc-box h3 { margin: 0 0 6px 0; font-size: 11pt; color: #0e2e52; }
.toc-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 3px 16px; font-size: 8.6pt; }
.page-break { page-break-before: always; }
.mod-banner {
  background: #123c69;
  color: #fff;
  padding: 10px 14px;
  border-radius: 5px;
  margin-bottom: 10px;
  break-after: avoid;
}
.mod-banner h2 { margin: 0; font-size: 14pt; color: #fff; }
.mod-meta { font-size: 8.5pt; color: #dce8f5; margin-top: 3px; }
.intro-box {
  background: #f0f6fc;
  border-left: 3.5pt solid #1d64a6;
  padding: 7px 11px;
  font-size: 9pt;
  margin-bottom: 10px;
  border-radius: 0 4px 4px 0;
  break-inside: avoid;
}
h3.sec-title {
  font-size: 10.6pt;
  color: #0e2e52;
  border-bottom: 1.5pt solid #cbd5e1;
  padding-bottom: 2px;
  margin: 12px 0 6px 0;
  break-after: avoid;
}
table {
  width: 100%;
  border-collapse: collapse;
  margin: 5px 0 8px 0;
  font-size: 8.4pt;
  line-height: 1.38;
}
thead th {
  background: #1e3a5f;
  color: #ffffff;
  font-weight: 700;
  text-align: left;
  padding: 4px 6px;
  border: 0.6pt solid #1e3a5f;
}
tbody td {
  padding: 3.5px 6px;
  border: 0.6pt solid #cbd5e1;
  vertical-align: top;
}
tbody tr:nth-child(even) { background: #f8fafc; }
.ref-table-wrap { break-inside: avoid; margin-bottom: 8px; }
.q-card {
  border: 0.9pt solid #cbd5e1;
  border-left: 3.2pt solid #123c69;
  border-radius: 4px;
  padding: 7px 9px;
  margin-bottom: 9px;
  background: #ffffff;
  break-inside: avoid;
}
.q-card.t1 { border-left-color: #b91c1c; }
.q-card.t2 { border-left-color: #b45309; }
.q-card.t3 { border-left-color: #15803d; }
.q-head {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  gap: 8px;
  margin-bottom: 4px;
}
.q-stem { font-weight: 700; font-size: 9.6pt; color: #0f172a; }
.badge {
  display: inline-block;
  font-size: 7.4pt;
  font-weight: 700;
  padding: 1px 6px;
  border-radius: 10px;
  white-space: nowrap;
}
.badge-t1 { background: #fee2e2; color: #991b1b; border: 0.5pt solid #fca5a5; }
.badge-t2 { background: #fef3c7; color: #92400e; border: 0.5pt solid #fcd34d; }
.badge-t3 { background: #dcfce7; color: #166534; border: 0.5pt solid #86efac; }
.q-meta { font-size: 7.6pt; color: #475569; margin-bottom: 4px; }
.opts-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 2px 12px;
  font-size: 9pt;
  margin: 4px 0 5px 0;
}
.opt.correct { font-weight: 700; color: #14532d; background: #ecfdf5; border-radius: 3px; padding: 1px 4px; }
.ans-box {
  background: #f8fafc;
  border-top: 0.7pt dashed #94a3b8;
  padding: 5px 7px 3px 7px;
  margin-top: 4px;
  font-size: 8.5pt;
}
.ans-line { color: #14532d; font-weight: 700; margin-bottom: 2px; }
.eli5-line { margin-bottom: 3px; }
.autopsy-list { margin: 2px 0 4px 14px; padding: 0; font-size: 8.1pt; color: #334155; }
.autopsy-list li { margin-bottom: 1px; }
.fam-title { font-size: 8pt; font-weight: 700; color: #1e3a5f; margin: 3px 0 1px 0; }
.fam-table { font-size: 7.8pt; margin: 2px 0 3px 0; }
.fam-table thead th { background: #334155; padding: 2.5px 5px; font-size: 7.6pt; }
.fam-table tbody td { padding: 2.5px 5px; }
.trap-box {
  background: #fff7ed;
  border-left: 2.5pt solid #c2410c;
  padding: 3px 7px;
  font-size: 7.9pt;
  color: #7c2d12;
  margin-top: 3px;
}
.mock-grid { column-count: 2; column-gap: 14px; font-size: 8.1pt; line-height: 1.34; }
.mock-sec {
  column-span: all;
  background: #e2e8f0;
  color: #0f172a;
  font-weight: 700;
  font-size: 9pt;
  padding: 3px 8px;
  margin: 7px 0 4px 0;
  border-left: 3pt solid #123c69;
}
.mock-q { break-inside: avoid; margin-bottom: 5.5px; }
.mock-q-opts { margin-top: 1px; color: #1e293b; }
.score-strip {
  display: grid;
  grid-template-columns: repeat(5, 1fr);
  gap: 6px;
  border: 1pt solid #123c69;
  background: #f0f6fc;
  padding: 6px;
  margin: 6px 0 8px 0;
  font-size: 8pt;
  text-align: center;
}
.score-cell { border: 0.6pt dashed #64748b; background: #fff; padding: 4px; border-radius: 3px; }
.ak-table { font-size: 7.4pt; line-height: 1.28; }
.ak-table td, .ak-table th { padding: 2.2px 4px; }
"""


def render_html_table(headers: list[str], rows: list[list[str]], cls: str = "") -> str:
    ths = "".join(f"<th>{md_inline_to_html(c)}</th>" for c in headers)
    trs = []
    for r in rows:
        padded = list(r) + [""] * (len(headers) - len(r))
        tds = "".join(f"<td>{md_inline_to_html(c)}</td>" for c in padded[: len(headers)])
        trs.append(f"<tr>{tds}</tr>")
    return f'<table class="{cls}"><thead><tr>{ths}</tr></thead><tbody>{"".join(trs)}</tbody></table>'


def build_master_html(mods: list[dict], scrape_stats: dict) -> str:
    total_q = sum(len(m.get("questions", [])) for m in mods)
    raw_n = scrape_stats.get("raw_count", 0)
    uniq_n = scrape_stats.get("unique_count", 0)
    toc_items = "".join(
        f'<div><strong>Day {m["study_day"]}</strong> · {h(m["title"])} ({len(m["questions"])} Q)</div>'
        for m in mods
    )
    parts = [
        f'<!DOCTYPE html><html lang="bn"><head><meta charset="utf-8"/><style>{COMMON_CSS}</style></head><body>',
        f"""
        <div class="cover">
          <div>
            <span class="cover-tag">১৫ দিনের মাস্টার প্রস্তুতি · হাই-সিগন্যাল সুপার-MCQ</span>
            <h1>বাংলাদেশ বিশ্ববিদ্যালয় ভর্তি পরীক্ষা<br/>মানবিক ও কলা অনুষদ (Arts/Humanities)</h1>
            <p class="cover-sub">JnU B Unit (মূল লক্ষ্য) · JU C Unit · BUP FASS · BMU FMGP (মেরিটাইম আর্টস/ল)<br/>সম্পূর্ণ শূন্য থেকে ELI5 ব্যাখ্যা + ৪-ইন-১ অপশন ব্যবচ্ছেদ + ফ্যামিলি টেবিল + নেগেটিভ মার্কিং ফাঁদ</p>
            <div class="kpi-grid">
              <div class="kpi-box"><div class="kpi-num">{raw_n}+</div><div class="kpi-lbl">বিশ্লেষিত PYQ প্রশ্ন</div></div>
              <div class="kpi-box"><div class="kpi-num">{uniq_n}+</div><div class="kpi-lbl">ইউনিক মানবিক প্রশ্ন</div></div>
              <div class="kpi-box"><div class="kpi-num">{total_q}</div><div class="kpi-lbl">মাস্টার সুপার-MCQ</div></div>
              <div class="kpi-box"><div class="kpi-num">13</div><div class="kpi-lbl">টপিকভিত্তিক মডিউল</div></div>
            </div>
            <div class="toc-box">
              <h3>সূচিপত্র (১৩টি হাই-সিগন্যাল মডিউল)</h3>
              <div class="toc-grid">{toc_items}</div>
            </div>
          </div>
          <div style="font-size:8.2pt;color:#475569;border-top:1pt solid #cbd5e1;padding-top:8px;">
            <strong>ভাষা নীতি:</strong> বাংলা ও সাধারণ জ্ঞানে সম্পূর্ণ সহজ বাংলা; ইংরেজি প্রশ্নের অপশন ইংরেজিতে রেখে ব্যাখ্যা সহজ বাংলায়।<br/>
            <strong>তথ্যসূত্র:</strong> ২০২৬-২০২৭ আপডেটেড (জুলাই ২০২৪ গণঅভ্যুত্থান, ২০২৬ নির্বাচন, ২০২৫ ও ২০২৬ নোবেল পুরস্কার, ২০২৬ ফিফা বিশ্বকাপ, BMU নাম পরিবর্তন ২০২৫ সহ যাচাইকৃত)। সংস্করণ: জানুয়ারি ২০২৭।
          </div>
        </div>
        """,
        """
        <div class="mod-banner"><h2>৪টি পরীক্ষার মানবণ্টন ও নেগেটিভ মার্কিং বাঁচার কৌশল</h2><div class="mod-meta">পড়া শুরুর আগে ২ মিনিট দেখে নাও — এতে পরীক্ষায় ৫–১০ নম্বর বাঁচবে!</div></div>
        """,
        render_html_table(
            ["বিশ্ববিদ্যালয় ও ইউনিট", "সময় ও প্রশ্ন", "মানবণ্টন", "নেগেটিভ মার্কিং", "মূল কৌশল"],
            [
                ["JnU B Unit (মূল লক্ষ্য)", "60 মি. · 96 MCQ", "বাংলা 32 · ইংরেজি 32 · GK 32 = 72 (+28 GPA)", "−0.25 (মান 0.75)", "গতির খেলা (37.5 সে./প্রশ্ন)। ২টি অপশন বাদ দিলে রিস্ক লাভজনক।"],
                ["JU C Unit", "55 মি. · 80 নম্বর", "বাংলা 20 · ইংরেজি 20 · GK+মানবিক 40 (+20 GPA)", "−0.20 / −0.25", "৫০% নম্বর GK, ইতিহাস, সাহিত্য, সাংবাদিকতা, চারুকলা ও দর্শন!"],
                ["BUP FASS", "60 মি. · 100 নম্বর", "ইংরেজি 40 · ইংরেজি-ভাষায় GK 40 · বাংলা 20", "−0.50 (ভয়ংকর!)", "অন্ধ অনুমান আত্মহত্যা! ৩টি অপশন বাদ না গেলে স্কিপ করো।"],
                ["BMU FMGP (মেরিটাইম)", "90 মি. · 100 নম্বর", "বাংলা 25 · ইংরেজি 25 · GK+মেরিটাইম 25 · Analytical 25", "−0.25", "UNCLOS, ITLOS/PCA, বন্দর, সুনীল অর্থনীতি ও লজিক্যাল রিজনিং।"],
            ],
        ),
        """
        <div class="intro-box"><strong>১৫ দিনের সোনালি রুটিন:</strong> <strong>Day 1–9:</strong> ইউনিভার্সাল কোর (বাংলা + ইংরেজি + GK + কারেন্ট অ্যাফেয়ার্স) · <strong>Day 10–11:</strong> JU C, BUP FASS ও BMU ডেল্টা প্যাক · <strong>Day 12–14:</strong> ৪টি পূর্ণাঙ্গ মক টেস্ট (আলাদা বুকলেটে) + ভুল প্রশ্নের খাতা · <strong>Day 15:</strong> কোনো নতুন পড়া নয়, শুধু Pocket Cheat Sheet রিভিশন!</div>
        """,
    ]

    for mod in mods:
        qs = mod.get("questions", [])
        parts.append('<div class="page-break"></div>')
        parts.append(
            f'<div class="mod-banner"><h2>{h(mod["title"])}</h2>'
            f'<div class="mod-meta">Day {mod.get("study_day", 1)} · বিষয়: {h(mod["subject"])} · টার্গেট: {h(", ".join(mod.get("exam_targets", [])))} · {len(qs)}টি সুপার-MCQ · ~{mod.get("est_minutes", 60)} মিনিট</div></div>'
        )
        if mod.get("intro_eli5"):
            parts.append(f'<div class="intro-box">{md_inline_to_html(mod["intro_eli5"])}</div>')

        for rt in mod.get("reference_tables", []):
            parts.append(
                f'<div class="ref-table-wrap"><h3 class="sec-title">{h(rt["title"])}</h3>'
                f'{render_html_table(rt["headers"], rt["rows"])}</div>'
            )

        parts.append(f'<h3 class="sec-title">হাই-সিগন্যাল সুপার-MCQ ও সহজ ব্যাখ্যা ({len(qs)}টি)</h3>')
        for q in qs:
            t = int(q.get("tier", 1))
            labels = opt_labels(q, mod["subject"])
            ci = int(q["correct_idx"])
            opts_html = "".join(
                f'<div class="opt {"correct" if i == ci else ""}"><strong>{labels[i]})</strong> {h(q["options"][i])}{" ✓" if i == ci else ""}</div>'
                for i in range(4)
            )
            autopsy_html = "".join(f"<li>{md_inline_to_html(a)}</li>" for a in q.get("option_autopsy", []))
            ft = q.get("family_table")
            ft_html = ""
            if ft and ft.get("headers") and ft.get("rows"):
                ft_html = f'<div class="fam-title">★ {h(ft["title"])}</div>{render_html_table(ft["headers"], ft["rows"], cls="fam-table")}'
            trap_html = ""
            if q.get("trap_alert"):
                trap_html = f'<div class="trap-box"><strong>⚠ নেগেটিভ মার্কিং ফাঁদ:</strong> {md_inline_to_html(q["trap_alert"])}</div>'
            badges = " · ".join(q.get("exam_badges", []))
            parts.append(
                f"""
                <div class="q-card t{t}">
                  <div class="q-head">
                    <div class="q-stem">{h(q.get("qid",""))} . {md_inline_to_html(q["question"])}</div>
                    <span class="badge badge-t{t}">Tier {t}</span>
                  </div>
                  <div class="q-meta">সাবটপিক: {h(q.get("subtopic",""))} | {h(badges)} | রিপিট: {q.get("repeat_count", 1)}×</div>
                  <div class="opts-grid">{opts_html}</div>
                  <div class="ans-box">
                    <div class="ans-line">সঠিক উত্তর: {labels[ci]}) {h(q["options"][ci])}</div>
                    <div class="eli5-line"><strong>ELI5:</strong> {md_inline_to_html(q.get("eli5",""))}</div>
                    <ul class="autopsy-list">{autopsy_html}</ul>
                    {ft_html}
                    {trap_html}
                  </div>
                </div>
                """
            )

    parts.append("</body></html>")
    return "\n".join(parts)


def build_pocket_html(mods: list[dict]) -> str:
    parts = [
        f'<!DOCTYPE html><html lang="bn"><head><meta charset="utf-8"/><style>{COMMON_CSS}</style></head><body>',
        """
        <div class="cover">
          <div>
            <span class="cover-tag">DAY 14–15 RAPID REVISION</span>
            <h1>পকেট চিট-শিট ও<br/>ফ্যামিলি মাইক্রো-টেবিল সংকলন</h1>
            <p class="cover-sub">পরীক্ষার আগের ৪৮ ঘণ্টায় কোনো নতুন পড়া নয়! ১৩টি মডিউলের সব রেফারেন্স টেবিল, ১-প্রশ্নে-১০-প্রশ্ন ফ্যামিলি টেবিল এবং নেগেটিভ মার্কিং ট্র্যাপ অ্যালার্ট একসাথে।</p>
            <div class="intro-box"><strong>ব্যবহারবিধি:</strong> পরীক্ষার আগের রাতে শুধু লাল মার্ক করা টেবিলগুলো ও ট্র্যাপ অ্যালার্ট একবার চোখ বুলিয়ে যাও। পুরো বই রিভিশন করতে লাগবে মাত্র ৯০–১২০ মিনিট!</div>
          </div>
          <div style="font-size:8.5pt;color:#475569;">JnU B Unit · JU C Unit · BUP FASS · BMU FMGP | আপডেটেড জানুয়ারি ২০২৭</div>
        </div>
        """,
    ]
    for m_idx, mod in enumerate(mods):
        if m_idx > 0:
            parts.append('<div class="page-break"></div>')
        parts.append(f'<div class="mod-banner"><h2>{h(mod["title"])} — দ্রুত রিভিশন</h2><div class="mod-meta">Day {mod["study_day"]} · {h(mod["subject"])} · রেফারেন্স টেবিল + ফ্যামিলি টেবিল + ট্র্যাপ অ্যালার্ট</div></div>')

        for rt in mod.get("reference_tables", []):
            parts.append(
                f'<div class="ref-table-wrap"><h3 class="sec-title">{h(rt["title"])}</h3>'
                f'{render_html_table(rt["headers"], rt["rows"], cls="fam-table")}</div>'
            )

        # Compact family tables + trap alerts from every Super-MCQ
        fams = [q for q in mod.get("questions", []) if q.get("family_table")]
        if fams:
            parts.append('<h3 class="sec-title">সকল ফ্যামিলি মাইক্রো-টেবিল</h3>')
            for q in fams:
                ft = q["family_table"]
                parts.append(
                    f'<div class="ref-table-wrap">'
                    f'<div class="fam-title">[{h(q.get("qid",""))} · {h(q.get("subtopic",""))}] {h(ft["title"])}</div>'
                    f'{render_html_table(ft["headers"], ft["rows"], cls="fam-table")}'
                    f'</div>'
                )

        traps = [q for q in mod.get("questions", []) if q.get("trap_alert")]
        if traps:
            parts.append('<h3 class="sec-title">নেগেটিভ মার্কিং ফাঁদ (Trap Alerts)</h3>')
            t_rows = [[q.get("qid", ""), q.get("subtopic", ""), q["trap_alert"]] for q in traps]
            parts.append(render_html_table(["কোড", "টপিক", "সাবধানতা / পরীক্ষার ফাঁদ"], t_rows, cls="fam-table"))

    parts.append("</body></html>")
    return "\n".join(parts)


def build_mocks_html(mocks: list[dict]) -> str:
    total_q = sum(len(mk.get("questions", [])) for mk in mocks)
    parts = [
        f'<!DOCTYPE html><html lang="bn"><head><meta charset="utf-8"/><style>{COMMON_CSS}</style></head><body>',
        f"""
        <div class="cover">
          <div>
            <span class="cover-tag">FULL-LENGTH TIMED MOCK PACK</span>
            <h1>৪টি পূর্ণাঙ্গ মক টেস্ট প্যাক<br/>(অদেখা PYQ + আলাদা উত্তরমালা)</h1>
            <p class="cover-sub">মোট {total_q}টি প্রশ্ন — সুপার-MCQ স্টাডি ব্যাংকের সাথে শূন্য ওভারল্যাপ (Zero Overlap)। আসল পরীক্ষার সময়ে ও আসল নেগেটিভ মার্কিং দিয়ে পরীক্ষা দাও।</p>
            <div class="toc-box">
              <h3>স্কোর কার্ড ট্র্যাকার (পরীক্ষা দিয়ে পূরণ করো)</h3>
              <table style="table-layout:fixed;">
                <thead><tr>
                  <th style="width:40%;padding:5px 7px;">মক টেস্ট</th>
                  <th style="width:10%;padding:5px 6px;">সময়</th>
                  <th style="width:10%;padding:5px 6px;">নেগেটিভ</th>
                  <th style="width:8%;padding:5px 6px;">সঠিক</th>
                  <th style="width:7%;padding:5px 6px;">ভুল</th>
                  <th style="width:8%;padding:5px 6px;">স্কিপ</th>
                  <th style="width:17%;min-width:68px;padding:5px 8px;text-align:center;">চূড়ান্ত স্কোর</th>
                </tr></thead>
                <tbody>
                  {''.join(f'<tr><td style="padding:5px 7px;"><strong>{h(mk["title"])}</strong></td><td style="padding:5px 6px;">{mk["duration_min"]} মি.</td><td style="padding:5px 6px;">−{mk["neg_mark"]}</td><td></td><td></td><td></td><td style="text-align:center;padding:5px 8px;">/ {mk["total_marks"]}</td></tr>' for mk in mocks)}
                </tbody>
              </table>
            </div>
          </div>
          <div style="font-size:8.4pt;color:#475569;"><strong>সতর্কতা:</strong> উত্তরমালা একদম শেষ অংশে আলাদাভাবে রাখা হয়েছে। পরীক্ষা শেষ হওয়ার আগে পেছনের পৃষ্ঠা উল্টাবে না!</div>
        </div>
        """,
    ]

    for idx, mk in enumerate(mocks):
        if idx > 0:
            parts.append('<div class="page-break"></div>')
        qs = mk.get("questions", [])
        parts.append(
            f'<div class="mod-banner"><h2>{h(mk["title"])}</h2>'
            f'<div class="mod-meta">সময়: {mk["duration_min"]} মিনিট · প্রশ্ন: {len(qs)}টি · প্রতি সঠিক: +{mk["mark_per_q"]} · প্রতি ভুল: −{mk["neg_mark"]} · মোট নম্বর: {mk["total_marks"]}</div></div>'
            f'<div class="score-strip">'
            f'<div class="score-cell"><strong>সঠিক</strong><br/>&nbsp;</div>'
            f'<div class="score-cell"><strong>ভুল</strong><br/>&nbsp;</div>'
            f'<div class="score-cell"><strong>স্কিপ</strong><br/>&nbsp;</div>'
            f'<div class="score-cell"><strong>নেগেটিভ কাটা</strong><br/>&nbsp;</div>'
            f'<div class="score-cell"><strong>চূড়ান্ত স্কোর</strong><br/>/ {mk["total_marks"]}</div>'
            f'</div>'
            f'<div class="mock-grid">'
        )
        cur_sec = None
        for q_i, q in enumerate(qs, start=1):
            sec = q.get("section", "General")
            if sec != cur_sec:
                cur_sec = sec
                parts.append(f'<div class="mock-sec">{h(sec)}</div>')
            labels = EN_LETTERS if is_english_stem(q, "English" if "English" in sec else "GK") else BN_LETTERS
            o_str = " &nbsp;|&nbsp; ".join(f"<strong>{labels[i]})</strong> {h(q['options'][i])}" for i in range(4))
            parts.append(
                f'<div class="mock-q"><div><strong>{q_i}.</strong> {h(q["question"])}</div>'
                f'<div class="mock-q-opts">{o_str}</div></div>'
            )
        parts.append("</div>")

    # Answer Key Section at the back
    parts.append('<div class="page-break"></div>')
    parts.append('<div class="mod-banner"><h2>সকল মক টেস্টের উত্তরমালা ও সংক্ষিপ্ত ব্যাখ্যা</h2><div class="mod-meta">পরীক্ষা শেষে মিলিয়ে নাও এবং প্রতিটি ভুল প্রশ্ন নিজের মিস্টেক খাতায় লিখো</div></div>')
    for mk in mocks:
        qs = mk.get("questions", [])
        parts.append(f'<h3 class="sec-title">{h(mk["title"])} — উত্তরমালা ({len(qs)}টি)</h3>')
        rows = []
        for q_i, q in enumerate(qs, start=1):
            sec = q.get("section", "")
            labels = EN_LETTERS if is_english_stem(q, "English" if "English" in sec else "GK") else BN_LETTERS
            ci = int(q["correct_idx"])
            rows.append([str(q_i), f"**{labels[ci]})** {q['options'][ci]}", q.get("short_note", "PYQ")])
        parts.append(render_html_table(["নং", "সঠিক উত্তর", "সংক্ষিপ্ত ব্যাখ্যা / সূত্র"], rows, cls="ak-table"))

    parts.append("</body></html>")
    return "\n".join(parts)


def find_browser_exe() -> str:
    candidates = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    ]
    for c in candidates:
        if os.path.exists(c):
            return c
    raise FileNotFoundError("Neither Chrome nor Edge found for PDF rendering.")


def render_pdfs(html_jobs: list[tuple[Path, Path, str]]):
    from playwright.sync_api import sync_playwright

    exe = find_browser_exe()
    print(f"Rendering PDFs using browser: {exe}", flush=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=exe, headless=True)
        for html_path, pdf_path, doc_label in html_jobs:
            ctx = browser.new_context()
            page = ctx.new_page()
            page.goto(html_path.as_uri(), wait_until="networkidle")
            page.wait_for_timeout(400)
            header_tpl = (
                f'<div style="width:100%;font-size:7.5pt;color:#64748b;padding:0 12mm;'
                f'font-family:\'Kalpurush\',\'Nirmala UI\',sans-serif;display:flex;justify-content:space-between;">'
                f'<span>BD Admission 15-Day Master Prep</span><span>{html.escape(doc_label)}</span></div>'
            )
            footer_tpl = (
                '<div style="width:100%;font-size:7.5pt;color:#64748b;padding:0 12mm;'
                'font-family:\'Kalpurush\',\'Nirmala UI\',sans-serif;display:flex;justify-content:space-between;">'
                '<span>JnU B · JU C · BUP FASS · BMU FMGP</span>'
                '<span>পৃষ্ঠা <span class="pageNumber"></span> / <span class="totalPages"></span></span></div>'
            )
            page.pdf(
                path=str(pdf_path),
                format="A4",
                print_background=True,
                display_header_footer=True,
                header_template=header_tpl,
                footer_template=footer_tpl,
                margin={"top": "15mm", "bottom": "15mm", "left": "11mm", "right": "11mm"},
            )
            ctx.close()
            size_kb = pdf_path.stat().st_size / 1024
            print(f"  [PDF OK] {pdf_path.name} ({size_kb:.1f} KB)", flush=True)
        browser.close()


def main():
    stats_path = SCRIPTS_DATA / "processing_stats.json"
    scrape_stats = {}
    if stats_path.exists():
        with open(stats_path, "r", encoding="utf-8") as f:
            scrape_stats = json.load(f)

    mods = load_modules()
    mocks = load_mocks()
    print(f"Loaded {len(mods)} modules and {len(mocks)} mocks.", flush=True)

    # 1. Write 13 module Markdown files
    for mod in mods:
        out_path = ROOT / mod["output_md"]
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(render_module_md(mod), encoding="utf-8")
        print(f"  [MD OK] {mod['output_md']} ({len(mod.get('questions', []))} Qs)", flush=True)

    # 2. Write 4 mock Markdown files
    for mk in mocks:
        out_path = ROOT / mk["output_md"]
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(render_mock_md(mk), encoding="utf-8")
        print(f"  [MOCK MD OK] {mk['output_md']} ({len(mk.get('questions', []))} Qs)", flush=True)

    # 3. Write Roadmap & .base tracker
    (ROOT / "00_Start_Here_15Day_Roadmap.md").write_text(
        render_roadmap_md(mods, mocks, scrape_stats), encoding="utf-8"
    )
    (ROOT / "00_Progress_Tracker.base").write_text(render_base_yaml(), encoding="utf-8")
    print("  [MD/BASE OK] 00_Start_Here_15Day_Roadmap.md + 00_Progress_Tracker.base", flush=True)

    # 4. Build HTML and render PDFs
    if "--skip-pdf" not in sys.argv:
        master_html = HTML_DIR / "00_master.html"
        pocket_html = HTML_DIR / "01_pocket.html"
        mocks_html = HTML_DIR / "02_mocks.html"

        master_html.write_text(build_master_html(mods, scrape_stats), encoding="utf-8")
        pocket_html.write_text(build_pocket_html(mods), encoding="utf-8")
        mocks_html.write_text(build_mocks_html(mocks), encoding="utf-8")

        render_pdfs(
            [
                (master_html, PDF_DIR / "00_Complete_15Day_Master_Booklet.pdf", "১৫ দিনের মাস্টার বুকলেট"),
                (pocket_html, PDF_DIR / "01_Cheat_Tables_Day15_Pocket_Sheet.pdf", "Day 14–15 পকেট চিট-শিট"),
                (mocks_html, PDF_DIR / "02_Mock_Tests_Printable_Pack.pdf", "৪টি পূর্ণাঙ্গ মক টেস্ট"),
            ]
        )


if __name__ == "__main__":
    main()
