#!/usr/bin/env python3
"""Automated browser tests that write docs/tests.csv and screenshots to docs/evidence/.

Setup (once, from the repository root, macOS / Linux):
    python3 -m venv .venv
    source .venv/bin/activate
    pip install playwright
    python -m playwright install chromium

Run against the local site (terminal 1, then terminal 2):
    python3 -m http.server 8765 --directory src
    python tests/run_tests.py --base http://localhost:8765/

Run against the deployed site (use the HTTPS address):
    python tests/run_tests.py --base https://YOUR-SITE.example/

Every row in tests.csv is produced from what the browser actually did on the run date.
Rows T-17 to T-20 are MANUAL: the script only adds empty templates. Run them yourself,
then fill in actual, result, date and evidence by hand. Existing manual rows are kept.
"""
import argparse
import csv
import datetime
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
EVIDENCE = ROOT / "docs" / "evidence"
CSV_PATH = ROOT / "docs" / "tests.csv"
SRC = ROOT / "src"

PAGES = ["index", "education", "subjects", "activities", "projects", "plans", "contact"]
LANGS = ["kk", "ru", "en"]
SECTIONS = {
    "index": ["intro"], "education": ["education"], "subjects": ["subjects"],
    "activities": ["activities"], "projects": ["projects"], "plans": ["plans"],
    "contact": ["contact", "privacy"],
}
COLUMNS = ["test_id", "ac_id", "category", "steps", "expected", "actual", "result", "date", "evidence", "fix"]

CYR = re.compile(r"[Ѐ-ӿ]")
KAZ = re.compile(r"[әғқңөұүһіӘҒҚҢӨҰҮҺІ]")


class Runner:
    def __init__(self, browser, base):
        self.br = browser
        self.base = base
        self.https = base.startswith("https://")
        self.net = {"http": [], "foreign": [], "bad": [], "console": []}

    # ---------- helpers ----------
    def new(self, width=1280, height=800, **kw):
        ctx = self.br.new_context(viewport={"width": width, "height": height}, **kw)
        page = ctx.new_page()
        page.set_default_timeout(15000)
        return ctx, page

    def go(self, page, name):
        page.goto(f"{self.base}{name}.html", wait_until="load")

    def lang(self, page):
        return page.evaluate("document.documentElement.lang")

    def pick(self, page, code):
        page.click(f'[data-testid="lang-{code}"]')

    def shot(self, page, test_id):
        EVIDENCE.mkdir(parents=True, exist_ok=True)
        name = f"{test_id.lower().replace('-', '')}.png"
        page.wait_for_timeout(800)  # let CSS transitions (0.2 s) and card reveal (0.5 s) finish
        page.screenshot(path=str(EVIDENCE / name))
        return f"docs/evidence/{name}"

    # ---------- tests: each returns (actual, passed or None, evidence) ----------
    def t01(self):
        ctx, pg = self.new()
        bad = []
        for target in PAGES:
            self.go(pg, "index")
            pg.click(f'#site-nav a[href*="{target}.html"]')
            pg.wait_for_load_state("load")
            path = urlparse(pg.url).path
            current = pg.get_attribute('#site-nav a[aria-current="page"]', "href") or ""
            if not path.endswith(f"{target}.html") or not pg.is_visible("#site-nav") or not current.startswith(f"{target}.html"):
                bad.append(target)
        ev = self.shot(pg, "T-01")
        ctx.close()
        return ("All 7 navigation links open the right page; navigation stays visible and marks the current page"
                if not bad else f"Problems on: {', '.join(bad)}"), not bad, ev

    def _switch(self, code, check):
        ctx, pg = self.new()
        self.go(pg, "index")
        en_h1, en_title = pg.inner_text("h1"), pg.title()
        self.pick(pg, code)
        lang, h1, title = self.lang(pg), pg.inner_text("h1"), pg.title()
        pressed = pg.get_attribute(f'[data-testid="lang-{code}"]', "aria-pressed")
        text = pg.inner_text("main")
        ok = lang == code and h1 != en_h1 and title != en_title and pressed == "true" and check(text)
        ev = self.shot(pg, "T-02" if code == "ru" else "T-03")
        ctx.close()
        return f"html lang={lang}; h1='{h1}'; title='{title}'; aria-pressed={pressed}", ok, ev

    def t02(self):
        return self._switch("ru", lambda t: bool(CYR.search(t)))

    def t03(self):
        return self._switch("kk", lambda t: bool(KAZ.search(t)))

    def t04(self):
        ctx, pg = self.new()
        self.go(pg, "index")
        self.pick(pg, "ru")
        self.go(pg, "plans")
        lang, h1 = self.lang(pg), pg.inner_text("h1")
        ev = self.shot(pg, "T-04")
        ctx.close()
        return f"On plans.html after choosing RU: html lang={lang}; h1='{h1}'", lang == "ru" and bool(CYR.search(h1)), ev

    def t05(self):
        ctx, pg = self.new()
        bad = []
        for name in PAGES:
            self.go(pg, name)
            titles, descs = set(), set()
            for code in LANGS:
                self.pick(pg, code)
                titles.add(pg.title())
                descs.add(pg.evaluate('document.querySelector("meta[name=description]").content'))
            if len(titles) != 3 or len(descs) != 3:
                bad.append(f"{name} (titles={len(titles)}, descriptions={len(descs)})")
        ev = self.shot(pg, "T-05")
        ctx.close()
        return ("Title and meta description differ in kk, ru and en on all 7 pages"
                if not bad else "Not translated: " + "; ".join(bad)), not bad, ev

    def t06(self):
        ctx, pg = self.new()
        problems, links = [], 0
        for name in ["education", "subjects", "activities", "projects"]:
            self.go(pg, name)
            sec = pg.query_selector(f'[data-section="{name}"]')
            if not sec or len(sec.inner_text().strip()) < 100:
                problems.append(f"{name}: content block missing or too short")
        for name in PAGES:
            self.go(pg, name)
            for a in pg.query_selector_all('a[href^="http"]'):
                links += 1
                href, text, rel = a.get_attribute("href"), a.inner_text().strip(), a.get_attribute("rel") or ""
                if not href.startswith("https://") or len(text) < 3 or "noopener" not in rel:
                    problems.append(f"{name}: link '{text}' -> {href} (rel='{rel}')")
        self.go(pg, "projects")
        ev = self.shot(pg, "T-06")
        ctx.close()
        return (f"4 content pages have content; {links} external links, all https with a label and rel=noopener"
                if not problems else "; ".join(problems[:4])), not problems, ev

    def _contact(self, name, email, message):
        ctx, pg = self.new()
        self.go(pg, "contact")
        pg.fill("#cf-name", name)
        pg.fill("#cf-email", email)
        pg.fill("#cf-message", message)
        return ctx, pg

    def _visible_errors(self, pg):
        return [i for i in ("name", "email", "message") if pg.is_visible(f"#cf-{i}-error")]

    def t07(self):
        ctx, pg = self.new()
        self.go(pg, "contact")
        pg.click('#contact-form button[type="submit"]')
        errs, status = self._visible_errors(pg), pg.inner_text("#cf-status").strip()
        ev = self.shot(pg, "T-07")
        ctx.close()
        return f"Errors shown for: {', '.join(errs) or 'none'}; status text after submit: '{status}'", errs == ["name", "email", "message"] and status == "", ev

    def t08(self):
        ctx, pg = self._contact("Test User", "not-an-email", "Hello")
        pg.click('#contact-form button[type="submit"]')
        errs, status = self._visible_errors(pg), pg.inner_text("#cf-status").strip()
        ev = self.shot(pg, "T-08")
        ctx.close()
        return f"Errors shown for: {', '.join(errs) or 'none'}; status text: '{status}'", errs == ["email"] and status == "", ev

    def t09(self):
        ctx, pg = self._contact("Test User", "test@example.com", "Hello, this is a test.")
        self.pick(pg, "ru")
        pg.click('#contact-form button[type="submit"]')
        pg.wait_for_timeout(400)
        errs, status = self._visible_errors(pg), pg.inner_text("#cf-status").strip()
        privacy = pg.is_visible('[data-section="privacy"]')
        ev = self.shot(pg, "T-09")
        ctx.close()
        ok = not errs and bool(CYR.search(status)) and privacy
        return (f"No validation errors; status in Russian: '{status}'; privacy block visible: {privacy}. "
                "Opening of the email application is NOT checked here (see T-17)"), ok, ev

    def t10(self):
        ctx, pg = self.new(width=375, height=800)
        bad, shot_done = [], None
        for name in PAGES:
            self.go(pg, name)
            for code in LANGS:
                self.pick(pg, code)
                sw = pg.evaluate("document.documentElement.scrollWidth")
                if sw > 375:
                    bad.append(f"{name}/{code}={sw}px")
            if name == "subjects":
                self.pick(pg, "ru")
                shot_done = self.shot(pg, "T-10")
        ctx.close()
        return ("scrollWidth is 375 px or less on 7 pages x 3 languages"
                if not bad else "Horizontal overflow: " + ", ".join(bad)), not bad, shot_done

    def _indicator(self, pg, el):
        return pg.evaluate(
            """el => { const s = getComputedStyle(el);
                return (s.outlineStyle !== 'none' && parseFloat(s.outlineWidth) > 0) || s.boxShadow !== 'none'; }""", el)

    def t11(self):
        notes, ok = [], True
        ctx, pg = self.new()
        self.go(pg, "index")
        first_cls, missing = None, []
        for i in range(14):
            pg.keyboard.press("Tab")
            el = pg.evaluate_handle("document.activeElement")
            desc = pg.evaluate("e => (e.className || e.tagName) + '|' + (e.textContent || '').trim().slice(0, 20)", el)
            if i == 0:
                first_cls = desc
            if not self._indicator(pg, el.as_element()):
                missing.append(desc)
        if "skip-link" not in (first_cls or ""):
            ok = False
            notes.append(f"first Tab stop is not the skip link ({first_cls})")
        if missing:
            ok = False
            notes.append(f"no visible focus indicator on: {sorted(set(missing))[:4]}")
        ev = self.shot(pg, "T-11")
        ctx.close()
        ctx, pg = self.new()
        self.go(pg, "contact")
        for fid in ("cf-name", "cf-email", "cf-message"):
            changed = pg.evaluate(
                """id => { const e = document.getElementById(id); e.blur();
                    const a = getComputedStyle(e); const before = a.borderColor;
                    e.focus(); const b = getComputedStyle(e);
                    return b.borderColor !== before || (b.outlineStyle !== 'none' && parseFloat(b.outlineWidth) > 0) || b.boxShadow !== 'none'; }""", fid)
            if not changed:
                ok = False
                notes.append(f"{fid} shows no focus change")
        ctx.close()
        ctx, pg = self.new(width=375, height=800)
        self.go(pg, "index")
        reached = False
        for _ in range(15):
            pg.keyboard.press("Tab")
            if pg.evaluate('document.activeElement && document.activeElement.getAttribute("data-testid") === "menu"'):
                reached = True
                break
        opened = closed = False
        if reached:
            pg.keyboard.press("Enter")
            opened = pg.is_visible("#site-nav .nav-links")
            pg.keyboard.press("Escape")
            closed = not pg.is_visible("#site-nav .nav-links")
        if not (reached and opened and closed):
            ok = False
            notes.append(f"mobile menu by keyboard: reached={reached}, opened={opened}, closed={closed}")
        ctx.close()
        return ("Skip link first; every tested control shows focus; form fields show focus; mobile menu works by Enter and Escape"
                if ok else "; ".join(notes)), ok, ev

    def t12(self):
        ctx, pg = self.new()
        imgs = no_alt = controls = no_label = 0
        for name in PAGES:
            self.go(pg, name)
            imgs += pg.evaluate("document.images.length")
            no_alt += pg.evaluate('[...document.images].filter(i => !i.hasAttribute("alt")).length')
            controls += pg.evaluate('document.querySelectorAll("input, textarea, select").length')
            no_label += pg.evaluate(
                '[...document.querySelectorAll("input, textarea, select")].filter(i => !document.querySelector(`label[for="${i.id}"]`)).length')
        self.go(pg, "contact")
        ev = self.shot(pg, "T-12")
        ctx.close()
        return f"{imgs} images, {no_alt} without alt; {controls} form controls, {no_label} without a label", no_alt == 0 and no_label == 0, ev

    def t13(self):
        ctx, pg = self.new()
        host = urlparse(self.base).netloc
        problems = []
        pg.on("console", lambda m: problems.append(f"console error: {m.text[:80]}") if m.type == "error" else None)
        pg.on("pageerror", lambda e: problems.append(f"page error: {str(e)[:80]}"))
        pg.on("request", lambda r: problems.append(f"http request: {r.url}") if r.url.startswith("http://") and self.https else None)
        pg.on("request", lambda r: problems.append(f"other domain: {r.url[:80]}") if r.url.startswith("http") and urlparse(r.url).netloc != host else None)
        pg.on("response", lambda r: problems.append(f"HTTP {r.status}: {r.url[:80]}") if r.status >= 400 else None)
        for name in PAGES:
            self.go(pg, name)
            for code in LANGS:
                self.pick(pg, code)
        if SRC.exists():
            for f in SRC.rglob("*"):
                if f.suffix in {".html", ".css", ".js"}:
                    txt = f.read_text(encoding="utf-8", errors="ignore")
                    if "http://" in txt:
                        problems.append(f"http:// found in {f.relative_to(ROOT)}")
                    if re.search(r"(password|passwd|api[_-]?key|secret|token)\s*[:=]", txt, re.I):
                        problems.append(f"possible secret in {f.relative_to(ROOT)}")
        ev = self.shot(pg, "T-13")
        ctx.close()
        return ("No console errors, no failed or foreign-domain requests, no http:// and no secret-like text in src/"
                if not problems else "; ".join(problems[:5])), not problems, ev

    def t14(self):
        if not self.https:
            return "Not applicable: run this test against the deployed HTTPS URL", None, ""
        ctx, pg = self.new()
        problems = []
        pg.on("request", lambda r: problems.append(r.url[:80]) if r.url.startswith("http://") else None)
        for name in PAGES:
            self.go(pg, name)
            if not pg.url.startswith("https://"):
                problems.append(f"{name}: final URL {pg.url}")
        ev = self.shot(pg, "T-14")
        ctx.close()
        return ("All 7 pages load over HTTPS with a valid certificate and no insecure requests"
                if not problems else "; ".join(problems[:4])), not problems, ev

    def t15(self):
        ctx, pg = self.new()
        bad = []
        for name in PAGES:
            self.go(pg, name)
            for code in LANGS:
                if pg.query_selector(f'[data-testid="lang-{code}"]') is None:
                    bad.append(f"{name}: lang-{code} missing")
            if pg.query_selector('[data-testid="menu"]') is None:
                bad.append(f"{name}: menu missing")
            for sec in SECTIONS[name]:
                if pg.query_selector(f'[data-section="{sec}"]') is None:
                    bad.append(f"{name}: data-section={sec} missing")
            if pg.query_selector('meta[charset]') is None or pg.query_selector('meta[name="viewport"]') is None:
                bad.append(f"{name}: charset or viewport meta missing")
            if len(pg.title().strip()) < 5 or self.lang(pg) not in LANGS:
                bad.append(f"{name}: title or html lang invalid")
        ev = self.shot(pg, "T-15")
        ctx.close()
        return ("All required data-testid and data-section markers, charset, viewport, title and html lang present on 7 pages"
                if not bad else "; ".join(bad[:5])), not bad, ev

    def t16(self):
        notes, ok = [], True
        blocked = """Object.defineProperty(window, 'localStorage', { get() { throw new Error('blocked'); } });"""
        ctx, pg = self.new()
        ctx.add_init_script(blocked)
        self.go(pg, "index")
        self.pick(pg, "ru")
        pg.click('#site-nav a[href*="plans.html"]')
        pg.wait_for_load_state("load")
        lang = self.lang(pg)
        if lang != "ru":
            ok = False
            notes.append(f"storage blocked: language after navigation is '{lang}' instead of 'ru'")
        ev = self.shot(pg, "T-16")
        ctx.close()
        ctx, pg = self.new(java_script_enabled=False)
        self.go(pg, "index")
        h1 = pg.inner_text("h1")
        nav_ok = pg.is_visible("#site-nav")
        if len(h1) < 3 or not nav_ok:
            ok = False
            notes.append("JavaScript disabled: page content is not readable")
        ctx.close()
        return ("With storage blocked the language survives navigation (via ?lang=); with JavaScript off the English text and navigation stay readable"
                if ok else "; ".join(notes)), ok, ev


TESTS = [
    ("T-01", "AC-01", "navigation", "Open home, click each of the 7 navigation links in turn", "Each page opens, navigation stays visible, current page is marked", "t01"),
    ("T-02", "AC-02", "language", "Open home, click RU", "html lang=ru, heading and title in Russian, RU button pressed", "t02"),
    ("T-03", "AC-02", "language", "Open home, click KK", "html lang=kk, text in Kazakh with Kazakh letters, title changes", "t03"),
    ("T-04", "AC-02", "language", "Click RU on home, then open Future Plans", "Page opens in Russian", "t04"),
    ("T-05", "AC-02", "language", "On each of the 7 pages click KK, RU, EN and read title and meta description", "Title and description differ for each language", "t05"),
    ("T-06", "AC-03", "content", "Open Education, Subjects, Activities, Projects; check content and every external link", "Pages have content; external links are https, labelled, rel=noopener", "t06"),
    ("T-07", "AC-04", "form", "Open Contact, submit the empty form", "Three error messages; email application is not started", "t07"),
    ("T-08", "AC-04", "form", "Enter name, invalid email, message; submit", "Email error only; email application is not started", "t08"),
    ("T-09", "AC-05", "form", "Select RU, enter valid name, email and message; submit", "No errors; message in Russian says the application opened; privacy block visible", "t09"),
    ("T-10", "AC-06", "responsive", "At 375 px width open all 7 pages in kk, ru and en", "No horizontal scrolling", "t10"),
    ("T-11", "AC-06", "accessibility", "Press Tab on home, focus form fields, use the mobile menu by keyboard", "Skip link first, visible focus on every control, menu opens with Enter and closes with Escape", "t11"),
    ("T-12", "AC-06", "accessibility", "On all pages count images without alt and form controls without label", "None without alt, none without label", "t12"),
    ("T-13", "", "security", "Load all pages and switch language; scan src/ for http:// and secret-like text", "No console errors, failed or foreign requests, no insecure or secret text", "t13"),
    ("T-14", "", "https", "Open all 7 pages over the deployed HTTPS URL and record requests", "All HTTPS, valid certificate, no http:// requests", "t14"),
    ("T-15", "", "structure", "On every page check data-testid, data-section, charset, viewport, title, html lang", "All required markers present", "t15"),
    ("T-16", "", "failure handling", "Block localStorage and navigate after choosing RU; separately disable JavaScript", "Language survives; English text stays readable", "t16"),
]

MANUAL = [
    ("T-17", "AC-05", "form", "On your phone or computer open the live Contact page, select RU, fill in valid values, press the button",
     "The email application opens with the correct recipient, subject and body in Russian; nothing is sent by the site"),
    ("T-18", "AC-06", "accessibility", "On the live site use only the keyboard (no mouse): reach navigation, language buttons and the form, submit the form",
     "Every control can be reached and operated; focus is always visible"),
    ("T-19", "", "usability", "Ask one other person to open the live site on a phone and complete the tasks in 04_testing.md",
     "The person finds all pages, switches language and reaches the contact form without help"),
    ("T-20", "", "language", "On the live site on a phone read the Kazakh version of three pages",
     "All Kazakh letters (ә ғ қ ң ө ұ ү һ і) display correctly; no empty or English text"),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", required=True, help="site address with trailing slash, e.g. http://localhost:8765/")
    args = ap.parse_args()
    base = args.base.rstrip("/") + "/"
    today = datetime.date.today().isoformat()

    existing = {}
    if CSV_PATH.exists():
        with CSV_PATH.open(encoding="utf-8", newline="") as f:
            existing = {r["test_id"]: r for r in csv.DictReader(f)}

    rows, summary = [], []
    with sync_playwright() as p:
        browser = p.chromium.launch()
        runner = Runner(browser, base)
        for tid, ac, cat, steps, expected, method in TESTS:
            try:
                actual, ok, ev = getattr(runner, method)()
            except Exception as exc:  # a crashed test is a failed test, not a hidden one
                actual, ok, ev = f"Test crashed: {type(exc).__name__}: {str(exc)[:120]}", False, ""
            result = "" if ok is None else ("PASS" if ok else "FAIL")
            rows.append({"test_id": tid, "ac_id": ac, "category": cat, "steps": f"{steps} [target: {base}]",
                         "expected": expected, "actual": actual, "result": result,
                         "date": today if result else "", "evidence": ev, "fix": ""})
            summary.append((tid, result or "n/a", actual))
        browser.close()

    for tid, ac, cat, steps, expected in MANUAL:
        row = existing.get(tid)
        if not row:
            row = {"test_id": tid, "ac_id": ac, "category": cat, "steps": steps, "expected": expected,
                   "actual": "", "result": "", "date": "", "evidence": "", "fix": ""}
        rows.append(row)

    with CSV_PATH.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLUMNS)
        w.writeheader()
        w.writerows(rows)

    for tid, res, actual in summary:
        print(f"{tid} {res:5} {actual[:140]}")
    fails = [s for s in summary if s[1] == "FAIL"]
    print(f"\nWrote {CSV_PATH.relative_to(ROOT)} ({len(rows)} rows). FAIL: {len(fails)}")
    print("Fill the 'fix' column for every FAIL once you correct it, then run again.")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
