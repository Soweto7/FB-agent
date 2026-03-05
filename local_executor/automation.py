from playwright.async_api import async_playwright
import asyncio
import os
import base64
from typing import Optional, Dict, Any

class BrowserAutomation:
    def __init__(self):
        self.pw = None
        self.browser = None
        self.context = None
        self.page = None
        self.storage_state_path = "storage_state.json"

    async def _ensure_browser(self):
        if self.pw is None:
            self.pw = await async_playwright().start()

        if self.browser is None:
            self.browser = await self.pw.chromium.launch(headless=True)
            storage_state = self.storage_state_path if os.path.exists(self.storage_state_path) else None
            self.context = await self.browser.new_context(storage_state=storage_state)
            self.page = await self.context.new_page()

    async def run(self, action: str, params: Dict[str, Any]):
        await self._ensure_browser()

        try:
            if action == "navigate":
                await self.page.goto(params.get("url"), wait_until="networkidle")
                return {"status": "success", "title": await self.page.title(), "url": self.page.url}
            elif action == "click":
                await self.page.click(params.get("selector"))
                return {"status": "success", "message": f"Clicked {params.get('selector')}"}
            elif action == "type":
                await self.page.fill(params.get("selector"), params.get("text"))
                return {"status": "success", "message": f"Typed into {params.get('selector')}"}
            elif action == "wait":
                await asyncio.sleep(params.get("timeout", 5000) / 1000)
                return {"status": "success", "message": "Waited"}
            elif action == "scroll":
                amount = params.get("amount", 500)
                if params.get("direction") == "down":
                    await self.page.evaluate(f"window.scrollBy(0, {amount})")
                else:
                    await self.page.evaluate(f"window.scrollBy(0, -{amount})")
                return {"status": "success", "message": "Scrolled"}
            elif action == "capture_screenshot":
                screenshot_bytes = await self.page.screenshot()
                return {"status": "success", "screenshot": base64.b64encode(screenshot_bytes).decode('utf-8')}
            elif action == "save_session":
                await self.context.storage_state(path=self.storage_state_path)
                return {"status": "success", "message": "Session saved"}
            else:
                raise NotImplementedError(f"Action {action} not implemented")
        except Exception as e:
            return {"status": "error", "message": str(e)}

    async def close(self):
        if self.context:
            await self.context.storage_state(path=self.storage_state_path)
        if self.browser:
            await self.browser.close()
        if self.pw:
            await self.pw.stop()

automation = BrowserAutomation()
