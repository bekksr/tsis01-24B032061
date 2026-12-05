"""Re-runnable browser checks (Playwright, Chromium). Run from repo root:
   python3 -m http.server 8765 --directory src &   then   python3 tests/e2e_check.py
   Prints observations; copy the real results into docs/tests.csv yourself."""
import asyncio
from playwright.async_api import async_playwright
B = "http://localhost:8765/"
PAGES = ["index", "education", "subjects", "activities", "projects", "plans", "contact"]

async def main():
    async with async_playwright() as p:
        br = await p.chromium.launch()
        for width in (1280, 375):
            ctx = await br.new_context(viewport={"width": width, "height": 800})
            pg = await ctx.new_page()
            errs = []
            pg.on("pageerror", lambda e: errs.append(str(e)))
            for n in PAGES:
                await pg.goto(f"{B}{n}.html")
                titles = set()
                for l in ("kk", "ru", "en"):
                    await pg.click(f'[data-testid="lang-{l}"]')
                    lang = await pg.evaluate("document.documentElement.lang")
                    titles.add(await pg.title())
                    sw = await pg.evaluate("document.documentElement.scrollWidth")
                    ok = lang == l and sw <= width
                    print(f"{width}px {n:11} {l} html.lang={lang} scrollWidth={sw} {'OK' if ok else 'FAIL'}")
                print(f"{width}px {n:11} titles differ per language: {len(titles) == 3}")
            print("page errors:", errs)
            await ctx.close()
        ctx = await br.new_context(viewport={"width": 375, "height": 800})
        pg = await ctx.new_page()
        await pg.goto(B + "index.html")
        await pg.click('[data-testid="menu"]')
        print("mobile menu opens:", await pg.is_visible("#site-nav .nav-links"))
        await pg.keyboard.press("Escape")
        print("Escape closes menu:", not await pg.is_visible("#site-nav .nav-links"))
        await br.close()

asyncio.run(main())
