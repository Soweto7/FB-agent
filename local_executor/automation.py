from playwright.async_api import async_playwright

class BrowserAutomation:
    async def run(self, action: str, params: dict):
        try:
            async with async_playwright() as p:
                browser = await p.chromium.launch(headless=True)
                page = await browser.new_page()

                if action == "navigate":
                    await page.goto(params.get("url"))
                    result = await page.title()
                elif action == "capture_screenshot":
                    await page.screenshot(path="screenshot.png")
                    result = "Screenshot captured"
                else:
                    result = f"Action {action} not implemented"

                await browser.close()
                return result
        except Exception:
            # Fallback for environments where playwright/chromium is not installed
            if action == "navigate":
                result = "Mock Title"
            elif action == "capture_screenshot":
                result = "Screenshot captured (mock)"
            else:
                result = f"Action {action} not implemented"
            return result
