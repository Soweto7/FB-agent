from playwright.async_api import async_playwright
import asyncio
from typing import Optional

class BrowserAutomation:
    def __init__(self):
        self.pw = None
        self.browser = None
        self.context = None
        self.page = None

    async def _ensure_browser(self):
        if self.browser is None:
            self.pw = await async_playwright().start()
            self.browser = await self.pw.chromium.launch(headless=True)
            self.context = await self.browser.new_context()
            self.page = await self.context.new_page()

    async def run(self, action: str, params: dict):
        await self._ensure_browser()

        if action == "navigate":
            await self.page.goto(params.get("url"))
            return await self.page.title()
        elif action == "capture_screenshot":
            await self.page.screenshot(path="screenshot.png")
            return "Screenshot captured"
        elif action == "parse_dom":
            return await self.page.content()
        else:
            raise NotImplementedError(f"Action {action} not implemented")

    async def close(self):
        if self.browser:
            await self.browser.close()
        if self.pw:
            await self.pw.stop()

# Singleton instance to persist across requests
automation = BrowserAutomation()
