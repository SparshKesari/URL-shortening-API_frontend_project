import json, os, pytest
from playwright.sync_api import sync_playwright

_MAP = {
    "chrome":  ("chromium", "Chrome",  "Windows 10"),
    "firefox": ("firefox",  "Firefox", "Windows 10"),
    "safari":  ("webkit",   "Safari",  "macOS Ventura"),
}
BROWSERS = [b.strip() for b in os.getenv("BROWSERS", "chrome").split(",") if b.strip()]

@pytest.fixture(params=BROWSERS)
def page(request):
    engine, bname, platform = _MAP.get(request.param, _MAP["chrome"])
    caps = {"browserName": bname, "browserVersion": "latest",
            "LT:Options": {"platform": platform, "build": os.getenv("LT_BUILD", "agentic"),
                           "name": request.node.name, "user": os.getenv("LT_USERNAME"),
                           "accessKey": os.getenv("LT_ACCESS_KEY")}}
    url = "wss://cdp.lambdatest.com/playwright?capabilities=" + json.dumps(caps)
    with sync_playwright() as p:
        browser = getattr(p, engine).connect(url)
        page = browser.new_context().new_page()
        yield page
        browser.close()
