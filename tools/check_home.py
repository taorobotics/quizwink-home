"""Test the local homepage or pass --url to check a deployment. Links are never followed off-site."""
import argparse
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

from playwright.sync_api import sync_playwright

SITE = Path(__file__).resolve().parents[1] / "site"
URL = (SITE / "index.html").as_uri()
PORTAL_HOSTS = ("quizwink.com", "www.quizwink.com")
LOCALES = ("zh-CN", "zh-Hant", "en", "ja")
PROJECTS = {
    "edu": ("edu", "AI_Education"),
    "svg": ("svg", "svg-picker"),
    "cad": ("cad", "lino-cad"),
    "classroom": ("class", "lino-class"),
    "slides": ("slides", "lino-slides"),
    "hongbao": ("hongbao", "hongbao-studio"),
    "muse": ("muse", "muse-prompts"),
    "film": ("film", "jianxiaoxu"),
}
SPONSORS = ["https://linoroute.com/", "https://shop.linoroute.com/"]
CLASS_SCENE = "article.classroom .scene"
NO_MOTION = "!document.getAnimations().some(a => a instanceof CSSAnimation)"


def wait_motion(page, selector, state):
    # Include nested SVG groups. Ignore hover transitions and don't depend on keyframe names.
    page.wait_for_function("""([selector, state]) => {
        const animations = document.querySelector(selector).getAnimations({subtree: true})
            .filter(a => a instanceof CSSAnimation);
        return state === 'running' ? animations.some(a => a.playState === 'running')
            : animations.length > 0 && animations.every(a => a.playState === 'paused');
    }""", arg=[selector, state], timeout=5000)


def check_motion(browser, mobile, errors, url):
    viewport = {"width": 390, "height": 844} if mobile else {"width": 1280, "height": 900}
    page = browser.new_page(viewport=viewport, has_touch=mobile, is_mobile=mobile, reduced_motion="no-preference")
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.goto(url)
    wait_motion(page, ".sky", "running")
    page.evaluate("localStorage.setItem('quizwink.motion', 'paused')")
    page.reload()
    assert page.locator("header button, .motion-switch").count() == 0
    wait_motion(page, ".sky", "running")
    assert page.evaluate("localStorage.getItem('quizwink.motion')") == "paused"

    if mobile:
        page.wait_for_selector(".cad .scene.offscreen")
        page.wait_for_selector(CLASS_SCENE + ".offscreen")
        wait_motion(page, CLASS_SCENE, "paused")
    page.locator(CLASS_SCENE).scroll_into_view_if_needed()
    wait_motion(page, CLASS_SCENE, "running")
    page.locator("article.slides").scroll_into_view_if_needed()
    wait_motion(page, ".slides .scene", "running")
    page.locator("article.hongbao").scroll_into_view_if_needed()
    wait_motion(page, ".hongbao .scene", "running")
    page.locator("article.muse").scroll_into_view_if_needed()
    wait_motion(page, ".muse .scene", "running")
    page.locator("article.film").scroll_into_view_if_needed()
    wait_motion(page, ".film .jx-high", "running")
    wait_motion(page, ".film .jx-upper", "running")
    page.emulate_media(reduced_motion="reduce")
    page.wait_for_function(NO_MOTION)
    page.emulate_media(reduced_motion="no-preference")
    wait_motion(page, ".film .jx-high", "running")
    page.locator("article.muse").scroll_into_view_if_needed()
    wait_motion(page, ".muse .scene", "running")
    page.locator("article.hongbao").scroll_into_view_if_needed()
    wait_motion(page, ".hongbao .scene", "running")
    page.locator("article.slides").scroll_into_view_if_needed()
    wait_motion(page, ".slides .scene", "running")
    page.locator(CLASS_SCENE).scroll_into_view_if_needed()
    wait_motion(page, CLASS_SCENE, "running")

    # Headless tabs can remain visible in the background. Simulate the browser event.
    page.evaluate("""() => {
        Object.defineProperty(document, 'hidden', {value: true, configurable: true});
        document.dispatchEvent(new Event('visibilitychange'));
    }""")
    wait_motion(page, ".sky", "paused")
    wait_motion(page, CLASS_SCENE, "paused")
    page.evaluate("""() => {
        delete document.hidden;
        document.dispatchEvent(new Event('visibilitychange'));
    }""")
    wait_motion(page, CLASS_SCENE, "running")
    if mobile:
        page.locator(".shop").scroll_into_view_if_needed()
        page.wait_for_selector(".sky.offscreen")
        wait_motion(page, ".sky", "paused")
        page.locator("header").scroll_into_view_if_needed()
        wait_motion(page, CLASS_SCENE, "paused")
        wait_motion(page, ".film .jx-upper", "paused")
    wait_motion(page, ".sky", "running")
    page.close()


def check_links(page, locale, scripts):
    cards = page.locator(".projects > article")
    assert cards.count() == page.locator(".launch").count() == page.locator(".code").count() == len(PROJECTS)
    for i, (name, (site, repo)) in enumerate(PROJECTS.items()):
        card = cards.nth(i)
        assert name in card.get_attribute("class").split(), (locale, name)
        launch = card.locator(f'.launch[data-site="{site}"]')
        expected = f"https://{site}.quizwink.com/"
        if site == "hongbao":
            if scripts and urlsplit(page.url).hostname not in PORTAL_HOSTS:
                expected = "hongbao/index.html"
            if locale != "zh-CN":
                expected += "?lang=" + locale
            assert "AI" in card.locator(".details p").inner_text()
            assert card.locator(".scene .hb-lamb").is_visible()
            assert card.locator("h2").inner_text() == {
                "zh-CN": "岁笺 · 红包封面", "zh-Hant": "歲箋 · 紅包封面",
                "en": "Suijian", "ja": "歳箋・紅包カバー",
            }[locale]
        elif site == "class":
            expected += "?lang=" + ("zh" if locale == "zh-CN" else locale)
        elif site in ("svg", "cad", "slides", "muse", "film") and locale != "zh-CN":
            lang = "zh-TW" if (site, locale) == ("svg", "zh-Hant") else locale
            expected += "?lang=" + lang
        assert launch.get_attribute("href") == expected, (locale, name, launch.get_attribute("href"))
        assert card.locator(".code").get_attribute("href") == "https://github.com/taorobotics/" + repo
        source = card.locator(".code")
        assert source.get_attribute("download") is None, (locale, name)
        assert source.locator('img[src="github.svg"][alt=""]').evaluate(
            "i => i.complete && i.naturalWidth > 0 && i.getBoundingClientRect().width > 0"
        ), (locale, name)
        expected_label = {"zh-CN": "源码", "zh-Hant": "原始碼", "en": "Source", "ja": "ソース"}[locale]
        assert source.inner_text().strip() == expected_label, (locale, name)
        assert card.locator(".scene svg").first.is_visible(), (locale, name)
    assert page.locator(CLASS_SCENE + " svg .class-proof").count() > 0
    assert page.locator("article.classroom h2").inner_text().strip() == "Lino Class"
    assert page.locator("article.slides h2").inner_text().strip() == "Lino Slides"
    assert page.locator("article.slides .slide-bar").count() == 4
    assert page.locator("article.muse h2").inner_text().strip() == "Muse Gallery"
    assert page.locator("article.muse .mg-clap").is_visible()
    assert "Muse Video 2" in page.locator("article.muse .details p").inner_text()
    film = page.locator("article.film")
    assert film.locator("h2").inner_text() == {
        "zh-CN": "剪小叙", "zh-Hant": "剪小敘", "en": "Jianxiaoxu", "ja": "Jianxiaoxu",
    }[locale]
    assert film.locator(".jx-upper").is_visible()
    copy = film.locator(".details p").inner_text()
    assert "SRT" in copy and "MP4" in copy
    assert page.locator("[data-i]").evaluate_all(
        "items => items.every(el => el.textContent.trim() && el.textContent.trim() !== 'undefined')"
    ), locale
    assert page.locator(".offer").evaluate_all("items => items.map(a => a.href)") == SPONSORS


def check_layout(page, width, locale, scripts):
    assert page.evaluate("document.documentElement.scrollWidth") == width, (locale, width)
    assert page.locator(".details, .actions, .pitch").evaluate_all(
        "items => items.every(el => el.scrollWidth <= el.clientWidth + 1)"
    ), (locale, width)
    boxes = page.locator(".projects > article").evaluate_all(
        "items => items.map(el => el.getBoundingClientRect().toJSON())"
    )
    columns = 1 if width <= 664 else 2 if width < 980 else 4
    expected_rows = [columns] * (8 // columns)
    assert len(boxes) == sum(expected_rows)
    partners = page.locator(".partners > .offer").evaluate_all(
        "items => items.map(el => el.getBoundingClientRect().toJSON())"
    )
    offset = 0
    previous_bottom = 0
    for count in expected_rows:
        row = boxes[offset:offset + count]
        assert row[0]["top"] >= previous_bottom, (locale, width, offset)
        assert abs(row[0]["left"] + row[-1]["right"] - width) < 2, (locale, width, offset)
        assert abs(row[0]["left"] - partners[0]["left"]) < 1, (locale, width, offset)
        assert abs(row[-1]["right"] - partners[-1]["right"]) < 1, (locale, width, offset)
        if columns > 1:
            mid = columns // 2
            assert abs(row[mid-1]["right"] - partners[0]["right"]) < 1, (locale, width, offset)
            assert abs(row[mid]["left"] - partners[1]["left"]) < 1, (locale, width, offset)
        for i, box in enumerate(row):
            assert box["width"] > 0 and 0 <= box["left"] < box["right"] <= width, (locale, width, i)
            assert abs(box["top"] - row[0]["top"]) < 1, (locale, width, i)
            if i:
                assert row[i-1]["right"] <= box["left"], (locale, width, i)
        previous_bottom = max(box["bottom"] for box in row)
        offset += count
    if width in (390, 768, 1440):
        # Trial clicks check actual pointer hit targets, including the stretched launch overlay.
        check_links(page, locale, scripts)
        for link in page.locator(".launch, .code, .offer").all():
            link.click(trial=True, timeout=3000)


def check_languages(browser, errors, url, scripts):
    page = browser.new_page(viewport={"width": 1280, "height": 900}, reduced_motion="reduce",
                            java_script_enabled=scripts)
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.goto(url)
    descriptions = set()
    trigger = page.locator(".language summary")
    for requested in LOCALES:
        if requested != "zh-CN":
            trigger.click()
            with page.expect_navigation():
                page.locator(f'.language a[lang="{requested}"]').click()
        page.evaluate("document.fonts.ready")
        # Without JS the native details menu and all links still work in the static Chinese page.
        locale = requested if scripts else "zh-CN"
        assert page.locator("html").get_attribute("lang") == locale
        if scripts:
            assert page.locator(".language a[aria-current]").get_attribute("lang") == locale
            trigger.press("ArrowUp")
            assert page.locator(".language a:last-child").evaluate("el => document.activeElement === el")
            page.keyboard.press("Escape")
            assert not page.locator(".language nav").is_visible()
            assert trigger.evaluate("el => document.activeElement === el")
        assert page.locator("header button, .motion-switch").count() == 0
        assert page.evaluate(NO_MOTION)
        check_links(page, locale, scripts)
        descriptions.add(page.locator("article.classroom .details p").inner_text().strip())
        if not scripts and requested != "zh-CN":
            continue
        for width in (320, 390, 664, 665, 768, 791, 979, 980, 1259, 1260, 1280, 1440, 1679, 1680, 1760, 1920, 2560):
            page.set_viewport_size({"width": width, "height": 860})
            trigger.click()
            popup = page.locator(".language nav").bounding_box()
            assert 0 <= popup["x"] <= width - popup["width"], (locale, width)
            if scripts:
                page.mouse.click(2, 2)
            else:
                trigger.click()
            assert not page.locator(".language nav").is_visible()
            check_layout(page, width, locale, scripts)
    assert len(descriptions) == (4 if scripts else 1), descriptions
    page.close()


def check_hongbao_hosts(browser, errors):
    """Serve the local homepage under simulated hosts. No external requests or link clicks."""
    assert (SITE / "hongbao/index.html").is_file()

    def local_only(route):
        target = urlsplit(route.request.url)
        if target.hostname not in (*PORTAL_HOSTS, "preview.invalid"):
            errors.append(f"Unexpected external request: {target.hostname}")
            return route.abort()
        path = target.path.removeprefix("/preview/").lstrip("/") or "index.html"
        file = SITE / path
        if file.resolve().is_relative_to(SITE) and file.is_file():
            return route.fulfill(path=file)
        return route.abort()

    for scripts in (True, False):
        page = browser.new_page(java_script_enabled=scripts, reduced_motion="reduce", service_workers="block")
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.route("**/*", local_only)
        for host in (*PORTAL_HOSTS, "preview.invalid"):
            preview = host == "preview.invalid"
            base = f"https://{host}/" + ("preview/" if preview else "")
            for locale in LOCALES:
                query = "" if locale == "zh-CN" else "?lang=" + locale
                page.goto(base + query)
                expected = "hongbao/index.html" if preview and scripts else "https://hongbao.quizwink.com/"
                if scripts:
                    expected += query
                for width in (390, 1440):
                    page.set_viewport_size({"width": width, "height": 860})
                    for site in ("muse", "film"):
                        launch = page.locator(f".{site} .launch")
                        assert launch.get_attribute("href") == f"https://{site}.quizwink.com/" + (query if scripts else "")
                    link = page.locator(".hongbao .launch")
                    assert link.is_visible()
                    assert link.get_attribute("href") == expected, (host, scripts, locale, width)
        page.close()


def validate(browser, url=URL):
    parts = urlsplit(url)
    query = [(k, v) for k, v in parse_qsl(parts.query) if k != "lang"]
    url = urlunsplit(parts._replace(query=urlencode(query), fragment=""))
    errors = []
    check_hongbao_hosts(browser, errors)
    for scripts in (True, False):
        check_languages(browser, errors, url, scripts)
    for mobile in (False, True):
        check_motion(browser, mobile, errors, url)
    assert not errors, errors


if __name__ == "__main__":
    options = argparse.ArgumentParser(description=__doc__)
    options.add_argument("--channel", help="Browser channel supported by Playwright")
    options.add_argument("--url", default=URL, help="Homepage URL (default: local site/index.html)")
    args = options.parse_args()
    with sync_playwright() as pw:
        browser = pw.chromium.launch(channel=args.channel)
        try:
            validate(browser, args.url)
        finally:
            browser.close()
    print("Eight projects, sponsors, locales, static fallback, responsive layouts and motion passed.")
