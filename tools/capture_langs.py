"""세 언어 페이지(en/zh 포함) 로컬 캡처 + 레이아웃 점검.
사용: python3 tools/capture_langs.py
결과: preview-l10n-*.png (gitignore 대상)
"""
import asyncio, os
from playwright.async_api import async_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGES = [
    ("ko", "index.html"),
    ("zh", "zh/index.html"),
    ("en", "en/index.html"),
]

SECTIONS = ["top", "deadlines", "scholarships", "service", "faq", "consult"]


async def shoot(page, name):
    await page.screenshot(path=os.path.join(ROOT, "preview-l10n-%s.png" % name))
    el = await page.query_selector("#top")
    # 히어로 + 헤더만 잘라 보기
    await page.screenshot(path=os.path.join(ROOT, "preview-l10n-%s-head.png" % name),
                          clip={"x": 0, "y": 0, "width": page.viewport_size["width"], "height": 700})


async def check(page, tag):
    return await page.evaluate(
        """() => {
            const over = Array.from(document.querySelectorAll('body *'))
              .filter(e => e.scrollWidth > e.clientWidth + 2 &&
                           getComputedStyle(e).overflowX === 'visible')
              .slice(0, 10)
              .map(e => e.tagName + '#' + (e.id||'') + '.' + (typeof e.className === 'string' ? e.className : ''));
            return {
              bodyScroll: document.documentElement.scrollWidth,
              winW: window.innerWidth,
              over: over,
              langActive: Array.from(document.querySelectorAll('.site-header .lang-btn'))
                 .map(a => [a.textContent.trim(), a.getAttribute('href'), a.classList.contains('is-active')]),
              dd: Array.from(document.querySelectorAll('.dl td.date .dd')).slice(0, 3).map(e => e.textContent),
              navH: document.querySelector('.header-in') ? document.querySelector('.header-in').getBoundingClientRect().height : 0,
              title: document.title
            };
        }"""
    )


async def main():
    errors = []
    async with async_playwright() as p:
        browser = await p.chromium.launch(
            args=["--force-color-profile=srgb", "--font-render-hinting=none", "--no-sandbox"])

        for width, tag in [(1440, "desk1440"), (1180, "desk1180"), (390, "mob390"), (360, "mob360")]:
            for lang, rel in PAGES:
                ctx = await browser.new_context(
                    viewport={"width": width, "height": 900}, device_scale_factor=1,
                    locale={"ko": "ko-KR", "zh": "zh-CN", "en": "en-US"}[lang],
                    is_mobile=(width < 500), has_touch=(width < 500))
                page = await ctx.new_page()
                page.on("console", lambda m: errors.append((lang, tag, m.type, m.text)) if m.type == "error" else None)
                page.on("pageerror", lambda e: errors.append((lang, tag, "pageerror", str(e))))
                await page.goto("file://" + os.path.join(ROOT, rel), wait_until="load")
                await page.wait_for_timeout(900)
                info = await check(page, lang)
                print("%-9s %-3s" % (tag, lang), info["bodyScroll"], "/", info["winW"], "lang:", info["langActive"], "dd:", info["dd"])
                if info["over"]:
                    print("    overflow:", info["over"])
                await shoot(page, "%s-%s" % (tag, lang))

        # 데스크톱 전체 페이지 (한국어 / 중국어 / 영어)
        for lang, rel in PAGES:
            ctx = await browser.new_context(viewport={"width": 1440, "height": 900}, locale="ko-KR")
            page = await ctx.new_page()
            await page.goto("file://" + os.path.join(ROOT, rel), wait_until="load")
            await page.wait_for_timeout(800)
            await page.add_style_tag(content=".site-header{position:static !important}")
            for s in SECTIONS:
                el = await page.query_selector("#" + s)
                if el:
                    try:
                        await el.screenshot(path=os.path.join(ROOT, "preview-l10n-%s-%s.png" % (lang, s)))
                    except Exception as e:
                        print("section shot fail", lang, s, e)
            await ctx.close()

        await browser.close()
    print("\nconsole errors:", errors if errors else "none")


asyncio.run(main())
