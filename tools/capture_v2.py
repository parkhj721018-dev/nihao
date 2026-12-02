"""로컬 index.html 캡처 (headless_shell + 시스템 라이브러리 shadow).

사용: LD_LIBRARY_PATH=/workspace/.tmp/syslibs/usr/lib/x86_64-linux-gnu python3 tools/capture_v2.py
"""
import asyncio, os
from playwright.async_api import async_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
URL = "file://" + os.path.join(ROOT, "index.html")


async def shots(page, prefix, sections):
    # 섹션 단독 캡처에서는 sticky 헤더가 중간에 겹치지 않도록 고정을 푼다
    await page.add_style_tag(content=".site-header{position:static !important}")
    for name in sections:
        el = await page.query_selector("#" + name)
        if el:
            await el.screenshot(path=os.path.join(ROOT, "preview-%s-%s.png" % (prefix, name)))


async def main():
    errors = []
    async with async_playwright() as p:
        browser = await p.chromium.launch(
            args=["--force-color-profile=srgb", "--font-render-hinting=none", "--no-sandbox"],
        )

        # ---------- 데스크톱 1440 ----------
        ctx = await browser.new_context(viewport={"width": 1440, "height": 900},
                                        device_scale_factor=1, locale="ko-KR")
        page = await ctx.new_page()
        page.on("console", lambda m: errors.append("console " + m.type + ": " + m.text[:160])
                if m.type == "error" else None)
        page.on("pageerror", lambda e: errors.append("pageerror: " + str(e)[:200]))
        await page.goto(URL, wait_until="load")
        await page.wait_for_timeout(1200)
        await page.screenshot(path=os.path.join(ROOT, "preview-desktop-full.png"), full_page=True)
        await page.screenshot(path=os.path.join(ROOT, "preview-desktop-top.png"))
        await shots(page, "desktop", ["deadlines", "scholarships", "service", "process", "faq", "consult"])

        info = await page.evaluate(
            """(() => {
              const nav = document.querySelector('.nav');
              const r = nav.getBoundingClientRect();
              const over = Array.from(document.querySelectorAll('*'))
                .filter(e => e.scrollWidth > e.clientWidth + 1 && getComputedStyle(e).overflowX === 'visible')
                .slice(0, 8).map(e => e.tagName + '.' + e.className);
              return {h: document.documentElement.scrollHeight, nav: [Math.round(r.left), Math.round(r.right)], over: over};
            })()"""
        )
        print("desktop:", info)
        await ctx.close()

        # ---------- 노트북 1280 · 1180 (내비 폭 확인) ----------
        for w in (1280, 1180, 1024):
            c = await browser.new_context(viewport={"width": w, "height": 820},
                                          device_scale_factor=1, locale="ko-KR")
            pg = await c.new_page()
            await pg.goto(URL, wait_until="load")
            await pg.wait_for_timeout(500)
            nav = await pg.evaluate(
                """(() => {
                  const n = document.querySelector('.nav');
                  const r = n.getBoundingClientRect();
                  const hr = document.querySelector('.header-right').getBoundingClientRect();
                  return {navRight: Math.round(r.right), navScroll: n.scrollWidth,
                          navClient: n.clientWidth, headerRightLeft: Math.round(hr.left)};
                })()"""
            )
            print("nav@%s:" % w, nav)
            if w == 1180:
                await pg.screenshot(path=os.path.join(ROOT, "preview-1180-top.png"))
            await c.close()

        # ---------- 모바일 390 ----------
        ctx2 = await browser.new_context(viewport={"width": 390, "height": 844},
                                         device_scale_factor=2, locale="ko-KR",
                                         is_mobile=True, has_touch=True,
                                         user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) "
                                                    "AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")
        page2 = await ctx2.new_page()
        await page2.goto(URL, wait_until="load")
        await page2.wait_for_timeout(1000)
        await page2.screenshot(path=os.path.join(ROOT, "preview-mobile-top.png"))
        await shots(page2, "mobile", ["deadlines", "scholarships", "service", "faq", "consult"])
        info2 = await page2.evaluate(
            """(() => {
              const over = Array.from(document.querySelectorAll('*'))
                .filter(e => e.scrollWidth > e.clientWidth + 1 && getComputedStyle(e).overflowX === 'visible')
                .slice(0, 8).map(e => e.tagName + '.' + e.className);
              return {h: document.documentElement.scrollHeight, over: over};
            })()"""
        )
        print("mobile:", info2)
        await ctx2.close()

        print("errors:", errors)
        await browser.close()


asyncio.run(main())
