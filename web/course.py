"""Data Mining: details of the course website. Change them here only.

The other files in web/ are the same in the four course repositories, except
figure.svg (the picture at the top of the course page).
"""

import re
from urllib.parse import unquote

from kit import EN, ROOT, Part, Session, cells, closest, fa, first_number, plain

KEY = "dm"
COURSE_TITLE = "داده‌کاوی"
COURSE_EN = "Data Mining"
DESCRIPTION = "از شناخت داده و پیش‌پردازش تا رگرسیون، طبقه‌بندی و خوشه‌بندی، همراه با کارگاه‌های پایتون."
FACTS = [
    ("مقطع", "کارشناسی آمار، ۳ واحد"),
    ("محتوا", "۳۱ جلسه و ۴ پروژه"),
    ("پیش‌نیاز", "برنامه‌نویسی پایتون و آمار توصیفی"),
    ("ارزشیابی", "پایانی ۴۰٪، میان‌ترم ۲۵٪، پروژه ۲۵٪، تکالیف ۱۰٪"),
]
COLOR, SPARK = "#5b2a58", "#ffb38a"
UNIT = "جلسه"
ALL_PDF = "all-sessions.pdf"
LOGO = "img/pgu_logo.png"
SITE_URL = "haghbinh.github.io/DM_Course"
CONTENT = ["Part *", "img", "Teaching Plan.md"]
PAGES = [("طرح درس", "Teaching Plan.md")]
HOME_NOTES = """
## طرح درس و داده‌ها

[طرح درس کامل](Teaching%20Plan.md) اهداف، سرفصل جلسه‌ها، تمرین‌ها و نحوهٔ ارزشیابی را دارد. داده‌های درس در [پوشهٔ data](https://github.com/haghbinh/DM_Course/tree/main/data) هستند. نوت‌بوک هر کارگاه را از داخل پوشهٔ همان بخش اجرا کنید تا مسیر داده‌ها درست باشد.
"""


def parts():
    """Parts and sessions, from the headings and tables of README.md.

    A session is found by its number, so renaming a note in Obsidian does not
    break the site; if two notes have the same number, the one whose name is
    most like the title in README.md is used. Projects are found by file name.
    """
    lines = (ROOT / "README.md").read_text(encoding="utf-8").splitlines()
    out = []
    for i, line in enumerate(lines):
        if m := re.match(r"##\s+(بخش\s+\S+?):\s*(.+)", line):
            title = re.sub(r"\s*\([A-Za-z ]+\)$", "", m[2]).split("—")[-1].strip()
            out.append(Part(m[1], title, lines[i + 2].strip()))
        elif out and (m := re.match(r"\|\s*([۰-۹]+)\s*\|\s*\[.*?\]\((Part%20.*?)/.*\.md\)", line)):
            folder, n = ROOT / unquote(m[2]), int(m[1].translate(EN))
            title = plain(cells(line)[1])
            files = [p for p in folder.iterdir()
                     if first_number(p.name) == n and not re.match(r"\s*پروژه", p.name)
                     and "conflicted copy" not in p.name]
            note = closest([p for p in files if p.suffix == ".md"], title)
            if note is None:
                print(f"WARNING: no note for session {n} in {folder.name}")
                continue
            lab = closest([p for p in files if p.suffix == ".ipynb"], title)
            out[-1].sessions.append(Session(
                title, note.relative_to(ROOT).as_posix(), f"session-{n:02d}.pdf", number=m[1],
                notebook=lab.relative_to(ROOT).as_posix() if lab else ""))
    for part in out:
        if part.sessions:
            folder = (ROOT / part.sessions[0].src).parent
            for p in sorted(folder.glob("پروژه *.md")):
                n = first_number(p.stem)
                name = re.sub(r"^\D*\d+\s*-\s*", "", p.stem.translate(EN))
                name = PROJECT_NAMES.get(n, name)
                part.sessions.append(Session(f"پروژهٔ {fa(n)}: {name}",
                                             p.relative_to(ROOT).as_posix(), f"project-{n}.pdf"))
    return out


# File names cannot hold a half-space reliably, so the titles are written here
PROJECT_NAMES = {
    2: "پیش‌بینی مونوکسید کربن از حسگرهای ارزان",
    3: "پیش‌بینی پاسخ مشتری به کمپین تلفنی بانک",
    4: "بخش‌بندی مشتریان یک عمده‌فروش",
}
