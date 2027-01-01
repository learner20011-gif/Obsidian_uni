import html
import json
import os
import re
import sys
from pathlib import Path

from pypdf import PdfReader, PdfWriter

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent  # BD_Admission_15Day_Prep/
DATA_DIR = Path(__file__).resolve().parent / "data"
MODULES_DIR = DATA_DIR / "modules"
MOCKS_DIR = DATA_DIR / "mocks"
HTML_DIR = Path(__file__).resolve().parent / "html_build" / "by_folder"
OUT_DIR = ROOT / "PDF_Booklets" / "By_Folder"
HTML_DIR.mkdir(parents=True, exist_ok=True)
OUT_DIR.mkdir(parents=True, exist_ok=True)

BN_LETTERS = ["ক", "খ", "গ", "ঘ"]
EN_LETTERS = ["A", "B", "C", "D"]
ANCHOR_RE = re.compile(r"@@A:([a-zA-Z0-9_\-]+)@@")

FOLDERS = [
    {
        "kind": "modules",
        "filename": "01_Bangla.pdf",
        "label": "বাংলা সম্পূর্ণ বুকলেট",
        "cover_tag": "FOLDER 01 · BANGLA COMPLETE PACK",
        "title": "বাংলা সম্পূর্ণ প্রস্তুতি বুকলেট",
        "subtitle": "HSC বাংলা ১ম পত্র (সাহিত্যপাঠ) · বাংলা ২য় পত্র ব্যাকরণ · বাংলা সাহিত্যের ইতিহাস — শূন্য থেকে ELI5 ব্যাখ্যা ও ১-প্রশ্নে-১০-প্রশ্ন ফ্যামিলি টেবিলসহ",
        "module_ids": ["01_bangla_1st_paper", "02_bangla_grammar", "03_bangla_literature"],
        "theme": {
            "primary": "#881337",
            "primary_dark": "#5f0c27",
            "accent": "#be123c",
            "secondary": "#b45309",
            "soft": "#fff1f2",
            "soft_alt": "#fef3c7",
            "border": "#fecdd3",
            "tbl_a": "#7f1d1d",
            "tbl_b": "#9f1239",
            "zebra": "#fff5f6",
            "cover_bg_a": "#fff1f2",
            "cover_bg_b": "#fef9ee",
            "eli5_bg": "#fef2f2",
            "eli5_border": "#be123c",
        },
        "study_tip": "প্রতিদিন সকালের ফ্রেশ মাইন্ডে HSC ১ম পত্র ও ব্যাকরণের টেবিলগুলো পড়ো। প্রতিটি প্রশ্ন খোলার আগে অপশন ঢেকে নিজে উত্তর ভাবো — তাহলে পরীক্ষায় কনফিউশন শূন্যে নেমে আসবে!",
    },
    {
        "kind": "modules",
        "filename": "02_English.pdf",
        "label": "English Complete Booklet",
        "cover_tag": "FOLDER 02 · ENGLISH COMPLETE PACK",
        "title": "English সম্পূর্ণ প্রস্তুতি বুকলেট",
        "subtitle": "Grammar Core · Vocabulary, Prepositions, Idioms ও Analogies · English Literature (JU C) ও Reading Hacks — ইংরেজি প্রশ্ন ও সহজ বাংলা ELI5 ব্যাখ্যা",
        "module_ids": ["04_english_grammar", "05_english_vocab", "06_english_lit_reading"],
        "theme": {
            "primary": "#1e3a8a",
            "primary_dark": "#172554",
            "accent": "#2563eb",
            "secondary": "#0f766e",
            "soft": "#eff6ff",
            "soft_alt": "#f0fdfa",
            "border": "#bfdbfe",
            "tbl_a": "#1e3a8a",
            "tbl_b": "#1d4ed8",
            "zebra": "#f4f8ff",
            "cover_bg_a": "#eff6ff",
            "cover_bg_b": "#f0fdfa",
            "eli5_bg": "#eef6ff",
            "eli5_border": "#2563eb",
        },
        "study_tip": "ইংরেজি ভীতি দূর করার সেরা উপায়: নিয়ম মুখস্থ নয়, উদাহরণ দেখে বাংলা যুক্তিটা ধরো! BUP FASS-এ ৪০ নম্বর ও JnU B-তে ৩২ প্রশ্ন এই ৩টি অধ্যায় থেকেই আসে।",
    },
    {
        "kind": "modules",
        "filename": "03_GK_Core_and_Current_Affairs.pdf",
        "label": "GK & Current Affairs",
        "cover_tag": "FOLDER 03 + 04 · GK & CURRENT AFFAIRS",
        "title": "সাধারণ জ্ঞান ও কারেন্ট অ্যাফেয়ার্স",
        "subtitle": "বাংলাদেশের ইতিহাস ও মুক্তিযুদ্ধ · সংবিধান, শাসনব্যবস্থা ও ভূগোল · আন্তর্জাতিক বিষয়াবলি · যাচাইকৃত ২০২৪–২০২৬ কারেন্ট অ্যাফেয়ার্স (নতুন নির্বাচন, বাজেট ও নোবেলসহ)",
        "module_ids": ["07_gk_bd_history", "08_gk_bd_const_geo", "09_gk_international", "10_current_affairs_2024_2026"],
        "theme": {
            "primary": "#065f46",
            "primary_dark": "#022c22",
            "accent": "#059669",
            "secondary": "#b45309",
            "soft": "#ecfdf5",
            "soft_alt": "#fffbeb",
            "border": "#a7f3d0",
            "tbl_a": "#064e3b",
            "tbl_b": "#047857",
            "zebra": "#f2fdf7",
            "cover_bg_a": "#ecfdf5",
            "cover_bg_b": "#fefce8",
            "eli5_bg": "#ecfdf5",
            "eli5_border": "#059669",
        },
        "study_tip": "ঘটনাগুলো সাল ধরে বিচ্ছিন্নভাবে না পড়ে গল্পের মতো টাইমলাইন ধরে পড়ো। শেষে দেওয়া ২০২৪–২০২৬ কারেন্ট অ্যাফেয়ার্স অধ্যায়টি সব ৪টি পরীক্ষার জন্য সুপার হাই-সিগন্যাল!",
    },
    {
        "kind": "modules",
        "filename": "05_Delta_Packs.pdf",
        "label": "JU C · BUP FASS · BMU Delta",
        "cover_tag": "FOLDER 05 · UNIVERSITY DELTA PACKS",
        "title": "ইউনিভার্সিটি স্পেশাল ডেল্টা প্যাক",
        "subtitle": "JU C Unit (ইতিহাস, দর্শন, সাংবাদিকতা, চারুকলা) · BUP FASS (English GK ও −0.50 নির্ভুলতা ড্রিল) · BMU FMGP (মেরিটাইম আইন, UNCLOS ও Analytical Ability)",
        "module_ids": ["11_delta_ju_c", "12_delta_bup_fass", "13_delta_bmu_maritime"],
        "theme": {
            "primary": "#4c1d95",
            "primary_dark": "#2e1065",
            "accent": "#7c3aed",
            "secondary": "#0369a1",
            "soft": "#f5f3ff",
            "soft_alt": "#f0f9ff",
            "border": "#ddd6fe",
            "tbl_a": "#4c1d95",
            "tbl_b": "#6d28d9",
            "zebra": "#f8f5ff",
            "cover_bg_a": "#f5f3ff",
            "cover_bg_b": "#f0f9ff",
            "eli5_bg": "#f5f3ff",
            "eli5_border": "#7c3aed",
        },
        "study_tip": "ইউনিভার্সাল কোর শেষ করার পর Day 10–11 এ এই ৩টি ডেল্টা অধ্যায় পড়ো। প্রতিটি অধ্যায় তোমাকে নির্দিষ্ট বিশ্ববিদ্যালয়ের ইউনিক প্রশ্নগুলোর ওপর স্পষ্ট এগিয়ে রাখবে!",
    },
    {
        "kind": "mocks",
        "filename": "06_Mock_Tests.pdf",
        "label": "4 Full-Length Mock Tests",
        "cover_tag": "FOLDER 06 · FULL-LENGTH TIMED MOCKS",
        "title": "৪টি পূর্ণাঙ্গ মক টেস্ট প্যাক",
        "subtitle": "JnU B (96 Qs) · JU C (80 Qs) · BUP FASS (100 Qs · −0.50!) · BMU FMGP (100 Qs) — স্টাডি ব্যাংকের সাথে শূন্য ওভারল্যাপ (376টি অদেখা PYQ) + আলাদা উত্তরমালা",
        "mock_ids": ["mock_01_jnu_b", "mock_02_ju_c", "mock_03_bup_fass", "mock_04_bmu_fmgp"],
        "theme": {
            "primary": "#0f172a",
            "primary_dark": "#020617",
            "accent": "#c2410c",
            "secondary": "#0369a1",
            "soft": "#fff7ed",
            "soft_alt": "#f0f9ff",
            "border": "#fed7aa",
            "tbl_a": "#0f172a",
            "tbl_b": "#1e3a5f",
            "zebra": "#f8fafc",
            "cover_bg_a": "#f1f5f9",
            "cover_bg_b": "#fff7ed",
            "eli5_bg": "#fff7ed",
            "eli5_border": "#c2410c",
        },
        "mock_palettes": [
            {"a": "#881337", "b": "#1e3a5f", "tag": "JnU B Unit"},
            {"a": "#065f46", "b": "#1e3a5f", "tag": "JU C Unit"},
            {"a": "#9a3412", "b": "#dc2626", "tag": "BUP FASS · −0.50!"},
            {"a": "#0c4a6e", "b": "#0284c7", "tag": "BMU FMGP"},
        ],
    },
]


def h(s) -> str:
    return html.escape(str(s if s is not None else ""), quote=True)


def md_inline_to_html(s: str) -> str:
    s = h(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"(?<!\*)\*([^\*\n]+)\*(?!\*)", r"<em>\1</em>", s)
    return s.replace("\n", "<br/>")


def is_english_stem(q: dict, mod_subject: str) -> bool:
    if mod_subject == "English":
        return True
    txt = q.get("question", "")
    ascii_letters = sum(1 for c in txt if c.isascii() and c.isalpha())
    bn_chars = sum(1 for c in txt if "\u0980" <= c <= "\u09ff")
    return ascii_letters > bn_chars * 1.5 and ascii_letters > 12


def opt_labels(q: dict, mod_subject: str) -> list[str]:
    return EN_LETTERS if is_english_stem(q, mod_subject) else BN_LETTERS


def marker_html(key: str, pass_num: int) -> str:
    # Chrome native named destinations from <a href="#key"> -> id="key" handle all page lookups!
    return ""


def page_num_str(page_map: dict, key: str, pass_num: int) -> str:
    if pass_num == 1 or key not in page_map:
        return "00"
    return str(page_map[key])


def build_css(t: dict) -> str:
    return f"""
@page {{
  size: A4;
  margin: 15mm 13mm 16mm 13mm;
}}
* {{ box-sizing: border-box; }}
body {{
  font-family: 'Kalpurush', 'Nirmala UI', 'Noto Sans', sans-serif;
  font-size: 10pt;
  line-height: 1.6;
  color: #1e293b;
  margin: 0;
  padding: 0;
  background: #ffffff;
}}
a {{ color: inherit; text-decoration: none; }}
code {{
  font-family: Consolas, 'Nirmala UI', monospace;
  font-size: 8.8pt;
  background: {t['soft']};
  color: {t['primary']};
  padding: 1px 5px;
  border-radius: 4px;
  border: 0.5pt solid {t['border']};
}}
.anc-m {{
  color: transparent;
  font-size: 1pt;
  line-height: 0;
  user-select: none;
  position: absolute;
  left: 0;
  top: 0;
}}
.rel {{ position: relative; }}

/* ---- COVER PAGE ---- */
.cover {{
  page-break-after: always;
  min-height: 256mm;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  border-radius: 14px;
  overflow: hidden;
  border: 2pt solid {t['primary']};
  background: linear-gradient(155deg, {t['cover_bg_a']} 0%, #ffffff 48%, {t['cover_bg_b']} 100%);
}}
.cover-hero {{
  background: linear-gradient(125deg, {t['primary_dark']} 0%, {t['primary']} 52%, {t['accent']} 100%);
  color: #ffffff;
  padding: 26mm 18mm 18mm 18mm;
  border-bottom: 5pt solid {t['secondary']};
}}
.cover-pill {{
  display: inline-block;
  background: rgba(255,255,255,0.18);
  border: 1pt solid rgba(255,255,255,0.45);
  color: #ffffff;
  font-size: 9pt;
  font-weight: 700;
  padding: 4px 14px;
  border-radius: 999px;
  letter-spacing: 0.6px;
  margin-bottom: 14px;
}}
.cover-hero h1 {{
  font-size: 27pt;
  line-height: 1.28;
  margin: 0 0 12px 0;
  color: #ffffff;
}}
.cover-hero p {{
  font-size: 11.4pt;
  line-height: 1.55;
  margin: 0;
  color: rgba(255,255,255,0.92);
}}
.cover-body {{
  padding: 16mm 18mm 12mm 18mm;
  flex: 1;
}}
.kpi-row {{
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 11px;
  margin-bottom: 18px;
}}
.kpi-card {{
  background: #ffffff;
  border: 1pt solid {t['border']};
  border-top: 4pt solid {t['accent']};
  border-radius: 9px;
  padding: 11px 8px;
  text-align: center;
}}
.kpi-card:nth-child(even) {{ border-top-color: {t['secondary']}; }}
.kpi-val {{
  font-size: 18pt;
  font-weight: 700;
  color: {t['primary']};
  line-height: 1.2;
}}
.kpi-lbl {{
  font-size: 8.3pt;
  color: #475569;
  margin-top: 3px;
}}
.cover-tip {{
  background: {t['soft']};
  border: 1pt solid {t['border']};
  border-left: 5pt solid {t['secondary']};
  border-radius: 8px;
  padding: 12px 15px;
  font-size: 9.8pt;
  line-height: 1.58;
  color: #1e293b;
  margin-bottom: 14px;
}}
.cover-chapters {{
  background: #ffffff;
  border: 1pt solid #e2e8f0;
  border-radius: 9px;
  padding: 12px 15px;
}}
.cover-chapters h3 {{
  margin: 0 0 7px 0;
  font-size: 10.6pt;
  color: {t['primary']};
}}
.cover-ch-item {{
  font-size: 9.4pt;
  padding: 3.5px 0;
  border-bottom: 0.5pt dashed #cbd5e1;
  display: flex;
  justify-content: space-between;
  align-items: center;
}}
.cover-ch-item:last-child {{ border-bottom: none; }}
.cover-foot {{
  background: {t['soft']};
  border-top: 1pt solid {t['border']};
  padding: 10px 18mm;
  font-size: 8.2pt;
  color: #475569;
  display: flex;
  justify-content: space-between;
}}

/* ---- CONTENTS INDEX ---- */
.toc-page {{
  page-break-after: always;
}}
.toc-banner {{
  background: linear-gradient(120deg, {t['primary']} 0%, {t['accent']} 100%);
  color: #fff;
  padding: 9px 14px;
  border-radius: 9px;
  margin-bottom: 9px;
  border-left: 6pt solid {t['secondary']};
}}
.toc-banner h2 {{ margin: 0; font-size: 14.5pt; color: #fff; }}
.toc-banner p {{ margin: 1px 0 0 0; font-size: 8.1pt; color: rgba(255,255,255,0.9); }}
.toc-ch-card {{
  border: 1pt solid {t['border']};
  border-radius: 8px;
  margin-bottom: 7px;
  overflow: hidden;
  break-inside: avoid;
}}
.toc-ch-head {{
  background: {t['soft']};
  padding: 4.5px 10px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  border-bottom: 0.7pt solid {t['border']};
  font-weight: 700;
  color: {t['primary']};
  font-size: 9.2pt;
}}
.toc-pg-pill {{
  background: {t['primary']};
  color: #fff;
  font-size: 7.7pt;
  font-weight: 700;
  padding: 1px 8px;
  border-radius: 999px;
  min-width: 42px;
  text-align: center;
  font-variant-numeric: tabular-nums;
}}
.toc-sub-grid {{
  padding: 3px 10px 4px 10px;
  background: #fff;
}}
.toc-row {{
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  font-size: 7.9pt;
  line-height: 1.32;
  padding: 1.5px 0;
  border-bottom: 0.4pt dotted #cbd5e1;
  color: #334155;
}}
.toc-row:last-child {{ border-bottom: none; }}
.toc-row-pg {{
  font-weight: 700;
  color: {t['accent']};
  min-width: 26px;
  text-align: right;
  font-variant-numeric: tabular-nums;
}}
.toc-q-chips {{
  padding: 3.5px 10px 4.5px 10px;
  background: #fcfcfd;
  border-top: 0.5pt solid #e2e8f0;
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 1px 12px;
  font-size: 7.1pt;
  line-height: 1.28;
  color: #475569;
}}
.toc-q-chip {{
  display: flex;
  justify-content: space-between;
  gap: 5px;
  border-bottom: 0.3pt dotted #e2e8f0;
  padding: 0.8px 0;
}}
.toc-q-chip span:last-child {{
  color: {t['secondary']};
  font-weight: 700;
  font-variant-numeric: tabular-nums;
}}

/* ---- CHAPTER BANNER ---- */
.page-break {{ page-break-before: always; }}
.ch-banner {{
  background: linear-gradient(125deg, {t['primary_dark']} 0%, {t['primary']} 58%, {t['accent']} 100%);
  color: #ffffff;
  padding: 13px 16px;
  border-radius: 10px;
  border-bottom: 4pt solid {t['secondary']};
  margin-bottom: 11px;
  break-after: avoid;
}}
.ch-kicker {{
  display: inline-block;
  background: rgba(255,255,255,0.2);
  font-size: 8pt;
  font-weight: 700;
  padding: 1.5px 9px;
  border-radius: 999px;
  margin-bottom: 4px;
}}
.ch-banner h2 {{ margin: 0; font-size: 15.2pt; line-height: 1.3; color: #fff; }}
.ch-meta {{ font-size: 8.6pt; color: rgba(255,255,255,0.9); margin-top: 3px; }}
.intro-box {{
  background: {t['soft']};
  border: 0.9pt solid {t['border']};
  border-left: 4.5pt solid {t['accent']};
  border-radius: 0 8px 8px 0;
  padding: 8.5px 12px;
  font-size: 9.4pt;
  line-height: 1.58;
  margin-bottom: 12px;
  break-inside: avoid;
}}
h3.sec-title {{
  font-size: 11pt;
  color: {t['primary']};
  border-bottom: 2pt solid {t['border']};
  padding: 0 0 3px 0;
  margin: 13px 0 7px 0;
  break-after: avoid;
  display: flex;
  align-items: center;
  gap: 6px;
}}
.sec-dot {{
  display: inline-block;
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: {t['secondary']};
}}

/* ---- TABLES ---- */
table {{
  width: 100%;
  border-collapse: separate;
  border-spacing: 0;
  margin: 5px 0 9px 0;
  font-size: 8.6pt;
  line-height: 1.44;
  border-radius: 7px;
  overflow: hidden;
  border: 0.7pt solid {t['border']};
}}
thead th {{
  background: linear-gradient(90deg, {t['tbl_a']} 0%, {t['tbl_b']} 100%);
  color: #ffffff;
  font-weight: 700;
  text-align: left;
  padding: 5.5px 7.5px;
  border-right: 0.5pt solid rgba(255,255,255,0.2);
}}
thead th:last-child {{ border-right: none; }}
tbody td {{
  padding: 4.5px 7.5px;
  border-top: 0.5pt solid #e2e8f0;
  border-right: 0.5pt solid #e2e8f0;
  vertical-align: top;
}}
tbody td:last-child {{ border-right: none; }}
tbody tr:nth-child(even) {{ background: {t['zebra']}; }}
.ref-wrap {{ break-inside: avoid; margin-bottom: 10px; }}

/* ---- SUPER-MCQ CARDS ---- */
.q-card {{
  border: 0.9pt solid #cbd5e1;
  border-left: 4pt solid {t['accent']};
  border-radius: 8px;
  margin-bottom: 9px;
  background: #ffffff;
  overflow: hidden;
  break-inside: avoid;
}}
.q-card.t1 {{ border-left-color: #b91c1c; }}
.q-card.t2 {{ border-left-color: #b45309; }}
.q-card.t3 {{ border-left-color: #047857; }}
.q-top {{
  background: {t['soft']};
  padding: 5.5px 9.5px 4.5px 9.5px;
  border-bottom: 0.6pt solid {t['border']};
}}
.q-head {{
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  gap: 7px;
}}
.q-stem {{ font-weight: 700; font-size: 9.4pt; line-height: 1.4; color: #0f172a; }}
.qid-pill {{
  display: inline-block;
  background: {t['primary']};
  color: #fff;
  font-size: 7.3pt;
  font-weight: 700;
  padding: 0.8px 6px;
  border-radius: 4px;
  margin-right: 4px;
  vertical-align: middle;
}}
.badge {{
  display: inline-block;
  font-size: 7.1pt;
  font-weight: 700;
  padding: 1.5px 7px;
  border-radius: 999px;
  white-space: nowrap;
}}
.badge-t1 {{ background: #fee2e2; color: #991b1b; border: 0.5pt solid #fca5a5; }}
.badge-t2 {{ background: #fef3c7; color: #92400e; border: 0.5pt solid #fcd34d; }}
.badge-t3 {{ background: #dcfce7; color: #166534; border: 0.5pt solid #86efac; }}
.q-meta {{ font-size: 7.4pt; color: #475569; margin-top: 2px; line-height: 1.3; }}
.q-body {{ padding: 5.5px 9.5px 6px 9.5px; }}
.opts-grid {{
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 3.5px 8px;
  margin-bottom: 4.5px;
}}
.opt {{
  border: 0.6pt solid #e2e8f0;
  background: #f8fafc;
  border-radius: 5px;
  padding: 2.5px 6.5px;
  font-size: 8.6pt;
  line-height: 1.34;
}}
.opt.correct {{
  background: #dcfce7;
  border: 0.9pt solid #16a34a;
  color: #14532d;
  font-weight: 700;
}}
.ans-bar {{
  background: #ecfdf5;
  border: 0.6pt solid #86efac;
  border-radius: 5px;
  padding: 2.5px 7.5px;
  font-size: 8.4pt;
  color: #14532d;
  font-weight: 700;
  margin-bottom: 3.5px;
  line-height: 1.35;
}}
.eli5-box {{
  background: {t['eli5_bg']};
  border-left: 3pt solid {t['eli5_border']};
  border-radius: 0 5px 5px 0;
  padding: 4px 7.5px;
  font-size: 8.3pt;
  line-height: 1.44;
  margin-bottom: 3.5px;
}}
.autopsy-box {{
  background: #f8fafc;
  border: 0.5pt solid #e2e8f0;
  border-radius: 5px;
  padding: 3.2px 7.5px 3px 7.5px;
  margin-bottom: 3.5px;
}}
.autopsy-title {{ font-size: 7.5pt; font-weight: 700; color: #334155; margin-bottom: 1px; }}
.autopsy-list {{ margin: 0 0 0 13px; padding: 0; font-size: 7.7pt; line-height: 1.36; color: #334155; }}
.autopsy-list li {{ margin-bottom: 0.8px; }}
.fam-title {{
  font-size: 7.9pt;
  font-weight: 700;
  color: {t['primary']};
  margin: 2.5px 0 1.5px 0;
}}
.fam-table {{ font-size: 7.6pt; margin: 1px 0 3px 0; line-height: 1.3; }}
.fam-table thead th {{ padding: 2.5px 5px; font-size: 7.4pt; }}
.fam-table tbody td {{ padding: 2.2px 5px; }}
.trap-box {{
  background: #fff7ed;
  border: 0.6pt solid #fdba74;
  border-left: 3pt solid #ea580c;
  border-radius: 0 5px 5px 0;
  padding: 3px 7.5px;
  font-size: 7.7pt;
  line-height: 1.36;
  color: #9a3412;
  margin-top: 2.5px;
}}

/* ---- MOCK TEST LAYOUT ---- */
.mock-banner {{
  color: #fff;
  padding: 12px 16px;
  border-radius: 10px;
  margin-bottom: 8px;
  break-after: avoid;
}}
.mock-banner h2 {{ margin: 0; font-size: 15pt; color: #fff; }}
.mock-banner-meta {{ font-size: 8.8pt; color: rgba(255,255,255,0.92); margin-top: 3px; }}
.mock-tip {{
  background: #f8fafc;
  border: 0.8pt solid #cbd5e1;
  border-left: 4pt solid {t['secondary']};
  border-radius: 0 6px 6px 0;
  padding: 5.5px 10px;
  font-size: 8.4pt;
  margin-bottom: 7px;
  color: #334155;
}}
.score-strip {{
  display: grid;
  grid-template-columns: repeat(5, 1fr);
  gap: 6px;
  border: 1pt solid #cbd5e1;
  background: #f8fafc;
  padding: 6px;
  border-radius: 7px;
  margin-bottom: 9px;
  font-size: 8.1pt;
  text-align: center;
}}
.score-cell {{
  border: 0.8pt dashed #64748b;
  background: #fff;
  padding: 4.5px 4px;
  border-radius: 4px;
}}
.mock-grid {{
  column-count: 2;
  column-gap: 15px;
  font-size: 8.5pt;
  line-height: 1.46;
}}
.mock-sec {{
  column-span: all;
  background: linear-gradient(90deg, #e2e8f0 0%, #f1f5f9 100%);
  color: #0f172a;
  font-weight: 700;
  font-size: 9.4pt;
  padding: 4px 10px;
  margin: 8px 0 5px 0;
  border-left: 4pt solid {t['accent']};
  border-radius: 0 5px 5px 0;
}}
.mock-q {{
  break-inside: avoid;
  margin-bottom: 6.5px;
  padding-bottom: 4px;
  border-bottom: 0.4pt dotted #e2e8f0;
}}
.mock-q-num {{ color: {t['accent']}; font-weight: 700; }}
.mock-q-opts {{ margin-top: 2px; color: #334155; font-size: 8.1pt; }}
.ak-table {{ font-size: 7.7pt; line-height: 1.32; }}
.ak-table thead th {{ padding: 4px 5.5px; }}
.ak-table tbody td {{ padding: 2.8px 5.5px; }}
"""


def render_table(headers: list[str], rows: list[list[str]], cls: str = "") -> str:
    ths = "".join(f"<th>{md_inline_to_html(c)}</th>" for c in headers)
    trs = []
    for r in rows:
        padded = list(r) + [""] * (len(headers) - len(r))
        tds = "".join(f"<td>{md_inline_to_html(c)}</td>" for c in padded[: len(headers)])
        trs.append(f"<tr>{tds}</tr>")
    return f'<table class="{cls}"><thead><tr>{ths}</tr></thead><tbody>{"".join(trs)}</tbody></table>'


def load_json_map(directory: Path, id_key: str) -> dict[str, dict]:
    out = {}
    for f in sorted(directory.glob("*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        out[d[id_key]] = d
    return out


def build_modules_html(folder_cfg: dict, mods: list[dict], page_map: dict, pass_num: int) -> tuple[str, list[tuple[str, str, int]]]:
    t = folder_cfg["theme"]
    total_q = sum(len(m.get("questions", [])) for m in mods)
    total_refs = sum(len(m.get("reference_tables", [])) for m in mods)
    total_min = sum(int(m.get("est_minutes", 60)) for m in mods)
    exams_all = sorted({e for m in mods for e in m.get("exam_targets", [])})

    # Cover chapter list
    cover_ch_rows = "".join(
        f'<div class="cover-ch-item"><span><strong>অধ্যায় {i}:</strong> {h(m["title"])}</span>'
        f'<span style="color:{t["accent"]};font-weight:700;font-size:8.6pt;">Day {m["study_day"]} · {len(m["questions"])} Q</span></div>'
        for i, m in enumerate(mods, 1)
    )

    # TOC Cards (Chapters + Ref Tables + QID index)
    toc_cards = []
    for i, m in enumerate(mods, 1):
        ch_key = f"ch_{i}"
        ch_pg = page_num_str(page_map, ch_key, pass_num)
        ref_rows = []
        for r_i, rt in enumerate(m.get("reference_tables", []), 1):
            rk = f"ch_{i}_ref_{r_i}"
            ref_rows.append(
                f'<a class="toc-row" href="#{rk}"><span>▸ [রেফারেন্স ছক] {h(rt["title"])}</span>'
                f'<span class="toc-row-pg">{page_num_str(page_map, rk, pass_num)}</span></a>'
            )
        # Compact topic chips grouped in pairs for QIDs (so TOC fits cleanly on 1–2 pages)
        q_chips = []
        for q_i, q in enumerate(m.get("questions", []), 1):
            qk = f"ch_{i}_q_{q_i}"
            sub = str(q.get("subtopic", ""))
            if len(sub) > 34:
                sub = sub[:32] + "…"
            q_chips.append(
                f'<a class="toc-q-chip" href="#{qk}"><span><strong>{h(q.get("qid",""))}</strong> · {h(sub)}</span>'
                f'<span>{page_num_str(page_map, qk, pass_num)}</span></a>'
            )
        toc_cards.append(
            f'<div class="toc-ch-card">'
            f'<a class="toc-ch-head" href="#{ch_key}">'
            f'<span>অধ্যায় {i}: {h(m["title"])} <span style="font-weight:400;font-size:8.3pt;color:#475569;">(Day {m["study_day"]} · {len(m["questions"])} Q · ~{m.get("est_minutes",60)} মি.)</span></span>'
            f'<span class="toc-pg-pill">পৃ. {ch_pg}</span></a>'
            + (f'<div class="toc-sub-grid">{"".join(ref_rows)}</div>' if ref_rows else "")
            + f'<div class="toc-q-chips">{"".join(q_chips)}</div>'
            f'</div>'
        )

    parts = [
        f'<!DOCTYPE html><html lang="bn"><head><meta charset="utf-8"/><title>{h(folder_cfg["title"])}</title><style>{build_css(t)}</style></head><body>',
        # Cover
        f"""
        <div class="cover">
          <div class="cover-hero rel">{marker_html("cover", pass_num)}
            <span class="cover-pill">{h(folder_cfg["cover_tag"])}</span>
            <h1>{h(folder_cfg["title"])}</h1>
            <p>{h(folder_cfg["subtitle"])}</p>
          </div>
          <div class="cover-body">
            <div class="kpi-row">
              <div class="kpi-card"><div class="kpi-val">{len(mods)}</div><div class="kpi-lbl">অধ্যায় / মডিউল</div></div>
              <div class="kpi-card"><div class="kpi-val">{total_q}</div><div class="kpi-lbl">মাস্টার সুপার-MCQ</div></div>
              <div class="kpi-card"><div class="kpi-val">{total_refs + total_q}</div><div class="kpi-lbl">মোট ছক ও ফ্যামিলি টেবিল</div></div>
              <div class="kpi-card"><div class="kpi-val">~{round(total_min/60, 1)}h</div><div class="kpi-lbl">আনুমানিক পড়ার সময়</div></div>
            </div>
            <div class="cover-tip"><strong>পড়ার সেরা কৌশল:</strong> {h(folder_cfg["study_tip"])}</div>
            <div class="cover-chapters">
              <h3>এই বুকলেটে যা থাকছে</h3>
              {cover_ch_rows}
            </div>
          </div>
          <div class="cover-foot">
            <span>টার্গেট পরীক্ষা: <strong>{h(" · ".join(exams_all))}</strong></span>
            <span>BD Admission 15-Day Master Prep · সংস্করণ জানুয়ারি ২০২৭</span>
          </div>
        </div>
        """,
        # TOC
        f"""
        <div class="toc-page">
          <div class="toc-banner rel" id="toc">{marker_html("toc", pass_num)}
            <h2>সূচিপত্র (Contents Index)</h2>
            <p>যেকোনো অধ্যায়, রেফারেন্স টেবিল বা সুপার-MCQ কোডে ক্লিক করলে সরাসরি সেই পৃষ্ঠায় চলে যাবে!</p>
          </div>
          {"".join(toc_cards)}
        </div>
        """,
    ]

    # Chapter content
    for i, m in enumerate(mods, 1):
        ch_key = f"ch_{i}"
        qs = m.get("questions", [])
        if i > 1:
            parts.append('<div class="page-break"></div>')
        parts.append(
            f'<div class="ch-banner rel" id="{ch_key}">{marker_html(ch_key, pass_num)}'
            f'<span class="ch-kicker">অধ্যায় {i} · DAY {m["study_day"]} · {h(m["subject"])}</span>'
            f'<h2>{h(m["title"])}</h2>'
            f'<div class="ch-meta">টার্গেট: {h(", ".join(m.get("exam_targets", [])))} · {len(qs)}টি সুপার-MCQ · ~{m.get("est_minutes", 60)} মিনিট</div></div>'
        )
        if m.get("intro_eli5"):
            parts.append(f'<div class="intro-box"><strong>শুরুতে এক নজরে:</strong> {md_inline_to_html(m["intro_eli5"])}</div>')

        for r_i, rt in enumerate(m.get("reference_tables", []), 1):
            rk = f"ch_{i}_ref_{r_i}"
            parts.append(
                f'<div class="ref-wrap rel" id="{rk}">{marker_html(rk, pass_num)}'
                f'<h3 class="sec-title"><span class="sec-dot"></span>{h(rt["title"])}</h3>'
                f'{render_table(rt["headers"], rt["rows"])}</div>'
            )

        parts.append(f'<h3 class="sec-title"><span class="sec-dot"></span>হাই-সিগন্যাল সুপার-MCQ ও সহজ ELI5 ব্যাখ্যা ({len(qs)}টি)</h3>')
        for q_i, q in enumerate(qs, 1):
            qk = f"ch_{i}_q_{q_i}"
            tier = int(q.get("tier", 1))
            labels = opt_labels(q, m["subject"])
            ci = int(q["correct_idx"])
            opts_html = "".join(
                f'<div class="opt {"correct" if idx == ci else ""}"><strong>{labels[idx]})</strong> {h(q["options"][idx])}{" ✓" if idx == ci else ""}</div>'
                for idx in range(4)
            )
            autopsy_html = "".join(f"<li>{md_inline_to_html(a)}</li>" for a in q.get("option_autopsy", []))
            ft = q.get("family_table")
            ft_html = ""
            if ft and ft.get("headers") and ft.get("rows"):
                ft_html = f'<div class="fam-title">★ ১ প্রশ্নে অনেক প্রশ্ন — {h(ft["title"])}</div>{render_table(ft["headers"], ft["rows"], cls="fam-table")}'
            trap_html = ""
            if q.get("trap_alert"):
                trap_html = f'<div class="trap-box"><strong>⚠ নেগেটিভ মার্কিং ফাঁদ:</strong> {md_inline_to_html(q["trap_alert"])}</div>'
            badges = " · ".join(q.get("exam_badges", []))
            rep = q.get("repeat_count", 1)
            rep_txt = f"রিপিট: {rep}×" if rep > 1 else "হাই-সিগন্যাল"
            tier_txt = "Tier 1 · অতি গুরুত্বপূর্ণ" if tier == 1 else ("Tier 2 · গুরুত্বপূর্ণ" if tier == 2 else "Tier 3 · বোনাস")
            parts.append(
                f"""
                <div class="q-card t{tier} rel" id="{qk}">{marker_html(qk, pass_num)}
                  <div class="q-top">
                    <div class="q-head">
                      <div class="q-stem"><span class="qid-pill">{h(q.get("qid",""))}</span>{md_inline_to_html(q["question"])}</div>
                      <span class="badge badge-t{tier}">{tier_txt}</span>
                    </div>
                    <div class="q-meta">সাবটপিক: <strong>{h(q.get("subtopic",""))}</strong> · {h(badges)} · {rep_txt}</div>
                  </div>
                  <div class="q-body">
                    <div class="opts-grid">{opts_html}</div>
                    <div class="ans-bar">✓ সঠিক উত্তর: {labels[ci]}) {h(q["options"][ci])}</div>
                    <div class="eli5-box"><strong>সহজ ব্যাখ্যা (ELI5):</strong> {md_inline_to_html(q.get("eli5",""))}</div>
                    <div class="autopsy-box">
                      <div class="autopsy-title">▸ ৪-ইন-১ অপশন ব্যবচ্ছেদ</div>
                      <ul class="autopsy-list">{autopsy_html}</ul>
                    </div>
                    {ft_html}
                    {trap_html}
                  </div>
                </div>
                """
            )

    parts.append("</body></html>")

    outline_spec = [("কভার", "cover", 0), ("সূচিপত্র (Contents Index)", "toc", 0)]
    for i, m in enumerate(mods, 1):
        outline_spec.append((f"অধ্যায় {i}: {m['title']}", f"ch_{i}", 0))
        for r_i, rt in enumerate(m.get("reference_tables", []), 1):
            outline_spec.append((f"ছক: {rt['title']}", f"ch_{i}_ref_{r_i}", 1))
    return "\n".join(parts), outline_spec


def build_mocks_html(folder_cfg: dict, mocks: list[dict], page_map: dict, pass_num: int) -> tuple[str, list[tuple[str, str, int]]]:
    t = folder_cfg["theme"]
    palettes = folder_cfg["mock_palettes"]
    total_q = sum(len(mk.get("questions", [])) for mk in mocks)

    score_rows = "".join(
        f'<tr><td style="padding:6px 8px;"><strong>{h(mk["title"])}</strong></td>'
        f'<td style="padding:6px 6px;text-align:center;">{mk["duration_min"]} মি.</td>'
        f'<td style="padding:6px 6px;text-align:center;color:#b91c1c;font-weight:700;">−{mk["neg_mark"]}</td>'
        f'<td></td><td></td><td></td>'
        f'<td style="padding:6px 8px;text-align:center;font-weight:700;">/ {mk["total_marks"]}</td></tr>'
        for mk in mocks
    )

    toc_cards = []
    for i, mk in enumerate(mocks, 1):
        mk_key = f"mock_{i}"
        ak_key = f"ak_{i}"
        pal = palettes[(i - 1) % len(palettes)]
        # Distinct sections
        secs = []
        for q in mk.get("questions", []):
            s = q.get("section", "General")
            if s not in secs:
                secs.append(s)
        sec_rows = "".join(
            f'<a class="toc-row" href="#{mk_key}_s_{s_i}"><span>▸ {h(s)}</span>'
            f'<span class="toc-row-pg">{page_num_str(page_map, f"{mk_key}_s_{s_i}", pass_num)}</span></a>'
            for s_i, s in enumerate(secs, 1)
        )
        sec_rows += (
            f'<a class="toc-row" href="#{ak_key}" style="color:{pal["a"]};font-weight:700;">'
            f'<span>★ উত্তরমালা ও সংক্ষিপ্ত ব্যাখ্যা — {h(pal["tag"])}</span>'
            f'<span class="toc-row-pg" style="color:{pal["a"]};">{page_num_str(page_map, ak_key, pass_num)}</span></a>'
        )
        toc_cards.append(
            f'<div class="toc-ch-card" style="border-color:{pal["a"]}44;">'
            f'<a class="toc-ch-head" href="#{mk_key}" style="background:linear-gradient(90deg,{pal["a"]}14,#fff);color:{pal["a"]};">'
            f'<span>মক {i}: {h(mk["title"])} <span style="font-weight:400;font-size:8.2pt;color:#475569;">({mk["duration_min"]} মি. · −{mk["neg_mark"]})</span></span>'
            f'<span class="toc-pg-pill" style="background:{pal["a"]};">পৃ. {page_num_str(page_map, mk_key, pass_num)}</span></a>'
            f'<div class="toc-sub-grid">{sec_rows}</div></div>'
        )

    parts = [
        f'<!DOCTYPE html><html lang="bn"><head><meta charset="utf-8"/><title>{h(folder_cfg["title"])}</title><style>{build_css(t)}</style></head><body>',
        f"""
        <div class="cover">
          <div class="cover-hero rel">{marker_html("cover", pass_num)}
            <span class="cover-pill">{h(folder_cfg["cover_tag"])}</span>
            <h1>{h(folder_cfg["title"])}</h1>
            <p>{h(folder_cfg["subtitle"])}</p>
          </div>
          <div class="cover-body">
            <div class="kpi-row">
              <div class="kpi-card"><div class="kpi-val">{len(mocks)}</div><div class="kpi-lbl">পূর্ণাঙ্গ মক টেস্ট</div></div>
              <div class="kpi-card"><div class="kpi-val">{total_q}</div><div class="kpi-lbl">অদেখা PYQ প্রশ্ন</div></div>
              <div class="kpi-card"><div class="kpi-val">0</div><div class="kpi-lbl">স্টাডি ব্যাংক ওভারল্যাপ</div></div>
              <div class="kpi-card"><div class="kpi-val">4</div><div class="kpi-lbl">আলাদা উত্তরমালা</div></div>
            </div>
            <div class="cover-tip"><strong>পরীক্ষা দেওয়ার সোনালি নিয়ম:</strong> (১) ঘড়ি ধরে বসো — মাঝখানে উত্তরমালা দেখবে না! (২) <strong>BUP FASS-এ (−0.50)</strong> অন্ধ অনুমান একেবারেই নিষেধ; ৩টি অপশন বাদ না গেলে স্কিপ করো। (৩) পরীক্ষা শেষে প্রতিটি ভুল প্রশ্ন নিজের মিস্টেক খাতায় লিখো।</div>
            <div class="cover-chapters">
              <h3>এই প্যাকের ৪টি পরীক্ষা (রঙিন কোডসহ)</h3>
              {"".join(f'<div class="cover-ch-item"><span><strong style="color:{palettes[i]["a"]};">●</strong> <strong>{h(mk["title"])}</strong></span><span style="font-size:8.6pt;color:#475569;">Day {mk.get("study_day",12)} · {mk["duration_min"]} মি.</span></div>' for i, mk in enumerate(mocks))}
            </div>
          </div>
          <div class="cover-foot">
            <span>টার্গেট: <strong>JnU B · JU C · BUP FASS · BMU FMGP</strong></span>
            <span>BD Admission 15-Day Master Prep · সংস্করণ জানুয়ারি ২০২৭</span>
          </div>
        </div>
        """,
        f"""
        <div class="toc-page">
          <div class="toc-banner rel" id="toc">{marker_html("toc", pass_num)}
            <h2>সূচিপত্র ও স্কোর কার্ড ট্র্যাকার</h2>
            <p>প্রতিটি মক টেস্ট ও তার আলাদা উত্তরমালায় ক্লিক করে সরাসরি চলে যাও।</p>
          </div>
          {"".join(toc_cards)}
          <h3 class="sec-title"><span class="sec-dot"></span>স্কোর কার্ড ট্র্যাকার (পরীক্ষা দিয়ে পূরণ করো)</h3>
          <table style="table-layout:fixed;">
            <thead><tr>
              <th style="width:40%;">মক টেস্ট</th>
              <th style="width:10%;text-align:center;">সময়</th>
              <th style="width:10%;text-align:center;">নেগেটিভ</th>
              <th style="width:8%;text-align:center;">সঠিক</th>
              <th style="width:7%;text-align:center;">ভুল</th>
              <th style="width:8%;text-align:center;">স্কিপ</th>
              <th style="width:17%;text-align:center;min-width:72px;">চূড়ান্ত স্কোর</th>
            </tr></thead>
            <tbody>{score_rows}</tbody>
          </table>
          <div class="intro-box" style="margin-top:8px;"><strong>হিসাবের সূত্র:</strong> <code>চূড়ান্ত স্কোর = (সঠিক × প্রশ্নের মান) − (ভুল × নেগেটিভ মার্ক)</code><br/>সতর্কতা: স্কোরকার্ড পূরণ করার আগে উত্তরমালার পাতা উল্টাবে না!</div>
        </div>
        """,
    ]

    outline_spec = [("কভার", "cover", 0), ("সূচিপত্র ও স্কোর কার্ড", "toc", 0)]
    for i, mk in enumerate(mocks, 1):
        mk_key = f"mock_{i}"
        pal = palettes[(i - 1) % len(palettes)]
        qs = mk.get("questions", [])
        if i > 1:
            parts.append('<div class="page-break"></div>')
        parts.append(
            f'<div class="mock-banner rel" id="{mk_key}" style="background:linear-gradient(125deg,{pal["a"]} 0%,{pal["b"]} 100%);border-bottom:4pt solid #f59e0b;">'
            f'{marker_html(mk_key, pass_num)}'
            f'<span class="ch-kicker">{h(pal["tag"])} · DAY {mk.get("study_day",12)}</span>'
            f'<h2>{h(mk["title"])}</h2>'
            f'<div class="mock-banner-meta">সময়: {mk["duration_min"]} মিনিট · প্রশ্ন: {len(qs)}টি · প্রতি সঠিক: +{mk["mark_per_q"]} · প্রতি ভুল: −{mk["neg_mark"]} · মোট নম্বর: {mk["total_marks"]}</div></div>'
            f'<div class="mock-tip"><strong>কৌশল:</strong> {h(mk.get("strategy_tip",""))}</div>'
            f'<div class="score-strip">'
            f'<div class="score-cell"><strong>সঠিক</strong><br/>&nbsp;</div>'
            f'<div class="score-cell"><strong>ভুল</strong><br/>&nbsp;</div>'
            f'<div class="score-cell"><strong>স্কিপ</strong><br/>&nbsp;</div>'
            f'<div class="score-cell"><strong>নেগেটিভ কাটা</strong><br/>&nbsp;</div>'
            f'<div class="score-cell"><strong>চূড়ান্ত স্কোর</strong><br/>/ {mk["total_marks"]}</div>'
            f'</div><div class="mock-grid">'
        )
        cur_sec = None
        sec_idx = 0
        for q_i, q in enumerate(qs, 1):
            sec = q.get("section", "General")
            if sec != cur_sec:
                cur_sec = sec
                sec_idx += 1
                sk = f"{mk_key}_s_{sec_idx}"
                parts.append(f'<div class="mock-sec rel" id="{sk}" style="border-left-color:{pal["a"]};">{marker_html(sk, pass_num)}{h(sec)}</div>')
            labels = EN_LETTERS if is_english_stem(q, "English" if "English" in sec else "GK") else BN_LETTERS
            o_str = " &nbsp;|&nbsp; ".join(f"<strong>{labels[k]})</strong> {h(q['options'][k])}" for k in range(4))
            parts.append(
                f'<div class="mock-q"><div><span class="mock-q-num" style="color:{pal["a"]};">{q_i}.</span> {h(q["question"])}</div>'
                f'<div class="mock-q-opts">{o_str}</div></div>'
            )
        parts.append("</div>")
        outline_spec.append((f"মক {i}: {pal['tag']} ({len(qs)} Q)", mk_key, 0))

    # Detached Answer Keys at the back
    parts.append('<div class="page-break"></div>')
    parts.append(
        f'<div class="toc-banner rel" id="ak_all">{marker_html("ak_all", pass_num)}'
        f'<h2>সকল মক টেস্টের উত্তরমালা ও সংক্ষিপ্ত ব্যাখ্যা</h2>'
        f'<p>পরীক্ষা শেষ না করে এই অংশটি দেখবে না! প্রতিটি ভুল প্রশ্ন আলাদা খাতায় টুকে রাখো।</p></div>'
    )
    outline_spec.append(("উত্তরমালা (সব ৪টি মক)", "ak_all", 0))
    for i, mk in enumerate(mocks, 1):
        ak_key = f"ak_{i}"
        pal = palettes[(i - 1) % len(palettes)]
        qs = mk.get("questions", [])
        if i > 1:
            parts.append('<div class="page-break"></div>')
        parts.append(
            f'<div class="rel" id="{ak_key}">{marker_html(ak_key, pass_num)}'
            f'<h3 class="sec-title" style="color:{pal["a"]};border-bottom-color:{pal["a"]}66;">'
            f'<span class="sec-dot" style="background:{pal["a"]};"></span>উত্তরমালা — {h(mk["title"])} ({len(qs)}টি)</h3></div>'
        )
        rows = []
        for q_i, q in enumerate(qs, 1):
            sec = q.get("section", "")
            labels = EN_LETTERS if is_english_stem(q, "English" if "English" in sec else "GK") else BN_LETTERS
            ci = int(q["correct_idx"])
            rows.append([str(q_i), f"**{labels[ci]})** {q['options'][ci]}", q.get("short_note", "PYQ")])
        parts.append(render_table(["নং", "সঠিক উত্তর", "সংক্ষিপ্ত ব্যাখ্যা / সূত্র"], rows, cls="ak-table"))
        outline_spec.append((f"উত্তরমালা: {pal['tag']}", ak_key, 1))

    parts.append("</body></html>")
    return "\n".join(parts), outline_spec


def extract_anchor_pages(pdf_path: Path) -> tuple[dict[str, int], int]:
    """Use Chrome's native PDF named destinations for 100% exact 1-based page lookup."""
    reader = PdfReader(str(pdf_path))
    found = {"cover": 1, "toc": 2}
    nd = reader.named_destinations or {}
    for dest_name, dest_obj in nd.items():
        key = str(dest_name).lstrip("/")
        pg_num = reader.get_destination_page_number(dest_obj)
        if pg_num is not None:
            found[key] = pg_num + 1
    # Also scan any text markers as fallback (none needed when named destinations exist)
    for p_idx, page in enumerate(reader.pages, start=1):
        txt = page.extract_text() or ""
        for m in ANCHOR_RE.finditer(txt):
            key = m.group(1)
            if key not in found:
                found[key] = p_idx
    # If ak_all wasn't directly linked, anchor it to ak_1's exact page
    if "ak_all" not in found and "ak_1" in found:
        found["ak_all"] = found["ak_1"]
    return found, len(reader.pages)


def add_bookmarks_preserving_links(pdf_path: Path, outline_spec: list[tuple[str, str, int]], page_map: dict[str, int]):
    reader = PdfReader(str(pdf_path))
    writer = PdfWriter(clone_from=reader)
    parent = None
    added = 0
    for title, key, level in outline_spec:
        pg = page_map.get(key)
        if pg is None:
            continue
        p0 = max(0, min(pg - 1, len(writer.pages) - 1))
        if level == 0:
            parent = writer.add_outline_item(title, p0)
        else:
            writer.add_outline_item(title, p0, parent=parent)
        added += 1
    tmp_path = pdf_path.with_suffix(".tmp.pdf")
    with open(tmp_path, "wb") as fp:
        writer.write(fp)
    os.replace(tmp_path, pdf_path)
    return added


def find_browser_exe() -> str:
    for c in [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    ]:
        if os.path.exists(c):
            return c
    raise FileNotFoundError("Chrome/Edge not found for PDF rendering.")


def render_html_to_pdf(browser, html_path: Path, pdf_path: Path, doc_label: str, theme: dict):
    ctx = browser.new_context()
    page = ctx.new_page()
    page.goto(html_path.as_uri(), wait_until="networkidle")
    page.wait_for_timeout(350)
    header_tpl = (
        f'<div style="width:100%;font-size:7.6pt;color:{theme["primary"]};padding:0 13mm;'
        f'font-family:\'Kalpurush\',\'Nirmala UI\',sans-serif;display:flex;justify-content:space-between;'
        f'border-bottom:0.6pt solid {theme["border"]};padding-bottom:2px;">'
        f'<span><strong>BD Admission 15-Day Prep</strong></span><span>{html.escape(doc_label)}</span></div>'
    )
    footer_tpl = (
        f'<div style="width:100%;font-size:7.6pt;color:#64748b;padding:0 13mm;'
        f'font-family:\'Kalpurush\',\'Nirmala UI\',sans-serif;display:flex;justify-content:space-between;'
        f'border-top:0.5pt solid #e2e8f0;padding-top:2px;">'
        f'<span>JnU B · JU C · BUP FASS · BMU FMGP</span>'
        f'<span>পৃষ্ঠা <strong style="color:{theme["primary"]};"><span class="pageNumber"></span></strong> / <span class="totalPages"></span></span></div>'
    )
    page.pdf(
        path=str(pdf_path),
        format="A4",
        print_background=True,
        display_header_footer=True,
        header_template=header_tpl,
        footer_template=footer_tpl,
        margin={"top": "15mm", "bottom": "15mm", "left": "12mm", "right": "12mm"},
    )
    ctx.close()


def main():
    from playwright.sync_api import sync_playwright

    mods_map = load_json_map(MODULES_DIR, "id")
    mocks_map = load_json_map(MOCKS_DIR, "mock_id")
    exe = find_browser_exe()
    print(f"Building 5 colorful folder PDFs using: {exe}", flush=True)

    summary = []
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=exe, headless=True)
        for cfg in FOLDERS:
            fn = cfg["filename"]
            pass1_html = HTML_DIR / f"{fn}.p1.html"
            pass1_pdf = HTML_DIR / f"{fn}.p1.pdf"
            pass2_html = HTML_DIR / f"{fn}.p2.html"
            final_pdf = OUT_DIR / fn

            # Pass 1 with invisible anchor markers
            if cfg["kind"] == "modules":
                items = [mods_map[mid] for mid in cfg["module_ids"]]
                html1, outline_spec = build_modules_html(cfg, items, {}, pass_num=1)
            else:
                items = [mocks_map[mid] for mid in cfg["mock_ids"]]
                html1, outline_spec = build_mocks_html(cfg, items, {}, pass_num=1)

            pass1_html.write_text(html1, encoding="utf-8")
            render_html_to_pdf(browser, pass1_html, pass1_pdf, cfg["label"], cfg["theme"])
            page_map, p1_pages = extract_anchor_pages(pass1_pdf)

            # Pass 2 with exact real page numbers and ZERO markers
            if cfg["kind"] == "modules":
                html2, _ = build_modules_html(cfg, items, page_map, pass_num=2)
            else:
                html2, _ = build_mocks_html(cfg, items, page_map, pass_num=2)

            pass2_html.write_text(html2, encoding="utf-8")
            render_html_to_pdf(browser, pass2_html, final_pdf, cfg["label"], cfg["theme"])

            # Verify zero marker leakage & add sidebar outlines
            chk_reader = PdfReader(str(final_pdf))
            p2_pages = len(chk_reader.pages)
            leaked = sum(1 for pg in chk_reader.pages if "@@A:" in (pg.extract_text() or ""))
            link_annots = sum(
                1
                for pg in chk_reader.pages
                for ann in (pg.get("/Annots") or [])
                if ann.get_object().get("/Subtype") == "/Link"
            )
            bm_added = add_bookmarks_preserving_links(final_pdf, outline_spec, page_map)
            post_reader = PdfReader(str(final_pdf))
            post_links = sum(
                1
                for pg in post_reader.pages
                for ann in (pg.get("/Annots") or [])
                if ann.get_object().get("/Subtype") == "/Link"
            )
            size_kb = final_pdf.stat().st_size / 1024
            drift = p2_pages - p1_pages
            info = {
                "file": fn,
                "pages": p2_pages,
                "drift": drift,
                "size_kb": round(size_kb, 1),
                "bookmarks": bm_added,
                "anchors_found": len(page_map),
                "links_before_bm": link_annots,
                "links_after_bm": post_links,
                "markers_leaked": leaked,
            }
            summary.append(info)
            print(
                f"  [OK] {fn}: {p2_pages} pages (drift={drift}), {size_kb:.1f} KB, "
                f"bookmarks={bm_added}, links={post_links}/{link_annots}, anchors={len(page_map)}, leaked={leaked}",
                flush=True,
            )
        browser.close()

    (HTML_DIR / "folder_pdfs_summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print("\nALL 5 COLORFUL FOLDER PDFs GENERATED!", flush=True)


if __name__ == "__main__":
    main()
