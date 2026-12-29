"""Optional UI tests. Use --channel chrome to run with an installed Chrome browser."""
import argparse
from pathlib import Path
from playwright.sync_api import sync_playwright

URL = (Path(__file__).resolve().parents[1] / "site" / "index.html").as_uri()


def validate(browser):
    page = browser.new_page(viewport={"width": 1280, "height": 900}, reduced_motion="reduce")
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.goto(URL)
    for locale in ("zh-CN", "zh-Hant", "en", "ja"):
        if locale != "zh-CN":
            with page.expect_navigation():
                page.select_option("select", locale)
        page.evaluate("document.fonts.ready")
        assert page.locator("html").get_attribute("lang") == locale
        assert page.locator(".motion-switch").is_hidden()
        assert page.evaluate("!document.getAnimations().some(a => a instanceof CSSAnimation)")
        links = page.locator(".offer").evaluate_all("items => items.map(a => a.href)")
        assert links == ["https://linoroute.com/", "https://shop.linoroute.com/"]
        assert page.locator(".launch").count() == page.locator(".code").count() == 3
        for width in [320, 390, 791, 980, 1440]:
            page.set_viewport_size({"width": width, "height": 860})
            assert page.evaluate("document.documentElement.scrollWidth") == width, (locale, width)
            assert page.locator(".details, .pitch").evaluate_all(
                "items => items.every(el => el.scrollWidth <= el.clientWidth + 1)"
            ), (locale, width)
    page.close()

    page = browser.new_page(viewport={"width": 390, "height": 844}, has_touch=True,
                            is_mobile=True, reduced_motion="no-preference")
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.goto(URL)
    page.wait_for_selector(".cad .scene.offscreen")
    page.locator(".shop").scroll_into_view_if_needed()
    page.wait_for_selector(".sky.offscreen")
    page.wait_for_function("""() => {
        const animations = document.querySelector('.sky').getAnimations({subtree: true});
        return animations.length && animations.every(a => a.playState === 'paused');
    }""", timeout=3000)
    switch = page.locator(".motion-switch")
    switch.tap()
    page.reload()
    assert switch.get_attribute("aria-label") == "播放动效"
    switch.tap()
    page.wait_for_function("document.getAnimations().some(a => a.animationName === 'drift' && a.playState === 'running')")
    page.close()
    assert not errors, errors


if __name__ == "__main__":
    options = argparse.ArgumentParser(description=__doc__)
    options.add_argument("--channel", help="Browser channel supported by Playwright")
    args = options.parse_args()
    with sync_playwright() as pw:
        browser = pw.chromium.launch(channel=args.channel)
        validate(browser)
        browser.close()
    print("Project links, sponsors, four languages, mobile layout and motion checks passed.")
