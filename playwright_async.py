"""
Python Async Playwright example with country-targeted rotating & sticky residential proxies.
"""
import asyncio
import os
import uuid
from playwright.async_api import async_playwright


async def run(country: str = "gb", sticky_minutes: int = 30):
    host = os.environ.get("PROXY_HOST", "rs.hasproxy.com")
    port = os.environ.get("PROXY_HTTP_PORT", "8082")
    user = os.environ["PROXY_USER"]
    password = os.environ["PROXY_PASS"]

    session = uuid.uuid4().hex[:10]
    proxy_user = (
        f"{user}+country={country}+mode=normal+session={session}+time={sticky_minutes}"
        if sticky_minutes
        else f"{user}+country={country}+mode=fast"
    )

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context(
            proxy={"server": f"http://{host}:{port}", "username": proxy_user, "password": password}
        )
        page = await context.new_page()
        await page.route(
            "**/*",
            lambda route: route.abort() if route.request.resource_type in ("image", "font", "media") else route.continue_(),
        )
        await page.goto("https://hasproxy.com/api/tools/my-ip")
        print("Exit IP:", await page.inner_text("body"))
        await browser.close()


if __name__ == "__main__":
    asyncio.run(run())
