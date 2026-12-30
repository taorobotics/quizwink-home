"""Optional UI tests. Use --channel chrome to run with an installed Chrome browser."""
import argparse
from pathlib import Path
from playwright.sync_api import sync_playwright

URL = (Path(__file__).resolve().parents[1] / "site" / "index.html").as_uri()


def check_motion(browser, mobile, errors):
    viewport = {"width": 390, "height": 844} if mobile else {"width": 1280, "height": 900}
    page = browser.new_page(viewport=viewport, has_touch=mobile, is_mobile=mobile, reduced_motion="no-preference")
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.goto(URL)
    running = "document.getAnimations().some(a => a.animationName === 'drift' && a.playState === 'running')"
    sky_paused = """() => {
        const animations = document.querySelector('.sky').getAnimations({subtree: true});
        return animations.length && animations.every(a => a.playState === 'paused');
    }"""
    page.wait_for_function(running)
    page.evaluate("localStorage.setItem('quizwink.motion', 'paused')")
    page.reload()
    assert page.locator("header button, .motion-switch").count() == 0
    page.wait_for_function(running)
    assert page.evaluate("localStorage.getItem('quizwink.motion')") == "paused"

    page.emulate_media(reduced_motion="reduce")
    page.wait_for_function("!document.getAnimations().some(a => a instanceof CSSAnimation)")
    page.emulate_media(reduced_motion="no-preference")
    page.wait_for_function(running)

    # Headless tabs can remain visible in the background. Simulate the browser event.
    page.evaluate("""() => {
        Object.defineProperty(document, 'hidden', {value: true, configurable: true});
        document.dispatchEvent(new Event('visibilitychange'));
    }""")
    page.wait_for_function(sky_paused)
    page.evaluate("""() => {
        delete document.hidden;
        document.dispatchEvent(new Event('visibilitychange'));
    }""")
    page.wait_for_function(running)
    if mobile:
        page.wait_for_selector(".cad .scene.offscreen")
        page.locator(".shop").scroll_into_view_if_needed()
        page.wait_for_selector(".sky.offscreen")
        page.wait_for_function(sky_paused)
        page.locator("header").scroll_into_view_if_needed()
        page.wait_for_function(running)
    page.close()


def validate(browser):
    page = browser.new_page(viewport={"width": 1280, "height": 900}, reduced_motion="reduce")
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.goto(URL)
    for locale in ("zh-CN", "zh-Hant", "en", "ja"):
        if locale != "zh-CN":
            page.locator(".language summary").click()
            with page.expect_navigation():
                page.locator(f'.language a[lang="{locale}"]').click()
        page.evaluate("document.fonts.ready")
        assert page.locator("html").get_attribute("lang") == locale
        assert page.locator(".language a[aria-current]").get_attribute("lang") == locale
        trigger = page.locator(".language summary")
        trigger.press("ArrowUp")
        assert page.locator(".language a:last-child").evaluate("el => document.activeElement === el")
        page.keyboard.press("Escape")
        assert not page.locator(".language nav").is_visible()
        assert trigger.evaluate("el => document.activeElement === el")
        assert page.locator("header button, .motion-switch").count() == 0
        assert page.evaluate("!document.getAnimations().some(a => a instanceof CSSAnimation)")
        links = page.locator(".offer").evaluate_all("items => items.map(a => a.href)")
        assert links == ["https://linoroute.com/", "https://shop.linoroute.com/"]
        assert page.locator(".launch").count() == page.locator(".code").count() == 3
        for width in [320, 390, 791, 980, 1440]:
            page.set_viewport_size({"width": width, "height": 860})
            trigger.click()
            popup = page.locator(".language nav").bounding_box()
            assert 0 <= popup["x"] <= width - popup["width"], (locale, width)
            page.mouse.click(2, 2)
            assert not page.locator(".language nav").is_visible()
            assert page.evaluate("document.documentElement.scrollWidth") == width, (locale, width)
            assert page.locator(".details, .pitch").evaluate_all(
                "items => items.every(el => el.scrollWidth <= el.clientWidth + 1)"
            ), (locale, width)
    page.close()

    for mobile in (False, True):
        check_motion(browser, mobile, errors)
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
