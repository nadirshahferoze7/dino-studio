import os
from pathlib import Path
from playwright.sync_api import sync_playwright

folder = Path(__file__).resolve().parent
mission = (folder.parent / "Woodland_Clinic_Mission_1.html").as_uri()
ids = [
    "open", "q43", "no-row", "count-2024", "share-2024", "count-2025", "share-2025",
    "total-2024", "total-2025", "scope", "format", "calculate", "chart", "write", "send",
]
with sync_playwright() as engine:
    browser = engine.chromium.launch(executable_path=os.getenv("CHROMIUM_EXECUTABLE") or None, args=["--no-sandbox"])
    for width, height in [(390, 844), (320, 650), (1366, 850)]:
        page = browser.new_page(viewport={"width": width, "height": height}, offline=True,
                                has_touch=width < 450, is_mobile=width < 450)
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(mission)
        for index, element_id in enumerate(ids):
            assert page.locator("button:enabled:visible").evaluate_all("(buttons) => buttons.map(button => button.id)") == [element_id]
            assert page.locator("#progress").get_attribute("value") == str(index)
            assert page.evaluate("document.documentElement.scrollWidth === innerWidth"), (width, element_id)
            page.locator("#replay").dispatch_event("click")
            assert page.locator("#progress").get_attribute("value") == str(index)
            if width < 450:
                page.locator("#" + element_id).tap()
            elif index == 0:
                page.keyboard.press("Tab")
                assert page.evaluate("document.activeElement.id") == element_id
                page.keyboard.press("Enter")
            else:
                assert page.evaluate("document.activeElement.id") == element_id
                page.keyboard.press("Enter")
            if element_id == "write":
                assert page.locator("#formula").inner_text() == "24% − 23% = 1 percentage point"
                assert page.locator("#bars .bar").all_text_contents() == ["23%", "24%"]
                assert page.locator("#work-rows td").all_text_contents() == ["8,389", "23%", "36,357", "8,023", "24%", "33,204"]
                assert page.locator("#scope-copy").is_visible()
        assert page.locator("#handoff-title").inner_text() == "Report delivered"
        assert "33,204 versus 36,357" in page.locator("#delivered").inner_text()
        assert page.locator("button:enabled:visible").count() == 1
        page.locator("#replay").click()
        assert page.locator("#open").is_enabled()
        assert page.locator("#progress").get_attribute("value") == "0"
        assert page.locator("#work-rows td").all_text_contents() == ["—"] * 6
        assert not errors, errors
        print(f"{width}x{height}: all 15 steps, action lock, report and replay verified offline")
        page.close()
    browser.close()
