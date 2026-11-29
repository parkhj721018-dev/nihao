"""로컬 index.html을 headless chromium으로 캡처해 preview-*.png를 만든다.

사용: python3 tools/capture.py  (저장소 루트 기준, preview-*.png는 .gitignore 대상)
"""
import asyncio, os, sys
from playwright.async_api import async_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = ROOT
URL = "file://" + os.path.join(BASE, "index.html")

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(args=["--force-color-profile=srgb", "--font-render-hinting=none"])

        # ---------- 데스크톱 1440x900 ----------
        ctx = await browser.new_context(viewport={"width": 1440, "height": 900},
                                        device_scale_factor=2, locale="ko-KR")
        page = await ctx.new_page()
        await page.goto(URL, wait_until="load")
        await page.wait_for_timeout(1200)  # fonts
        await page.screenshot(path=os.path.join(BASE, "preview-desktop.png"))
        await page.screenshot(path=os.path.join(BASE, "preview-desktop-full.png"), full_page=True)

        # 전체 높이 / 콘솔 오류 확인
        h = await page.evaluate("document.documentElement.scrollHeight")
        overflow = await page.evaluate(
            "Array.from(document.querySelectorAll('*')).filter(e=>e.scrollWidth>e.clientWidth+1"
            "&&getComputedStyle(e).overflowX==='visible').slice(0,8).map(e=>e.tagName+'.'+e.className)"
        )
        print("desktop height:", h)
        print("h-overflow:", overflow)
        await ctx.close()

        # ---------- 모바일 390x844 ----------
        ctx2 = await browser.new_context(viewport={"width": 390, "height": 844},
                                         device_scale_factor=2, locale="ko-KR",
                                         is_mobile=True, has_touch=True,
                                         user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) "
                                                    "AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")
        pg = await ctx2.new_page()
        await pg.goto(URL, wait_until="load")
        await pg.wait_for_timeout(1200)
        await pg.screenshot(path=os.path.join(BASE, "preview-mobile.png"))
        await pg.screenshot(path=os.path.join(BASE, "preview-mobile-full.png"), full_page=True)
        h2 = await pg.evaluate("document.documentElement.scrollHeight")
        ow = await pg.evaluate("document.documentElement.scrollWidth")
        print("mobile height:", h2, "scrollWidth:", ow)
        await ctx2.close()

        await browser.close()

asyncio.run(main())
