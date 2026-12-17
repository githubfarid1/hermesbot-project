import webbrowser
from datetime import datetime
from pathlib import Path
from playwright.sync_api import sync_playwright, Page
from undetected_playwright import Tarnished
import random
from playwright_stealth import stealth_sync, StealthConfig

proxypools = [
"u0a8c217b562505b8-zone-custom-session-7P98CJj07-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-session-Epn29Yrwu-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-session-6FfDvUkIu-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-session-p1ZXJcpdR-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-session-UFMNMvEIL-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-session-1RCArCw8X-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-session-3wkuB5PZP-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-session-y5sVtgoGZ-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-session-A2ScVvYjv-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-session-fgAOzkcvE-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-session-odrUEJXZn-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-session-qCWg0Nwv0-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-session-NFw7gmzGe-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-session-HbKYL0KIQ-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-session-oO3s0jCZe-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-session-3UlvC3inQ-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-session-grorF1XQi-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-session-ghBHJTWQf-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-session-HWqCvPCBn-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-session-G51xyKNZQ-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-session-zeatCnr7P-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-session-wDcl2sq5O-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-session-YnaBbK5P7-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-session-6N9FVlzS4-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-session-pBGwKRl90-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-session-5Xzr5KM0w-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-session-ZJsyOgV7C-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-session-vvEAmZUed-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-session-F8S9PdIPk-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-session-spciHTFUl-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-session-1jXdUEqC6-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-session-4poShsrvi-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-session-gRb9nIG6f-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-session-kIeXnCMtr-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-session-qz5wQP4rX-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-session-MoCpk1pBb-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-session-5FJAxvT4a-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-session-DBNmCzyFJ-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-session-7lw5szbz7-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-session-bOOoNyMSA-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-session-tml2qnfjo-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-session-BPTrQuZcf-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-session-IDfNhDXtO-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-session-tB1rOr12W-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-session-wbr4N9Mts-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-session-U0RpzoZ2r-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-session-utnUcSFsO-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-session-PRsjZBO5q-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-session-u96osTCLZ-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-session-YAoBcLYOP-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",

]


def cache_screenshot(page: Page):
    _now = datetime.now().strftime("%Y-%m-%d")
    _suffix = f"-view-new-{datetime.now().strftime('%H%M%S')}"
    path = f"result/{_now}/sannysoft{_suffix}.png"
    page.screenshot(path=path, full_page=True)

    webbrowser.open(f"file://{Path(path).resolve()}")


def main():
    # Chrome 112+
    # args = ["--headless=new", "--dump-dom"]
    args = ["--dump-dom"]
    padd=str(random.choice(proxypools)).split('@')
    proxy_address = padd[1]
    login = padd[0].split(":")[0]
    password = padd[0].split(":")[1]

    proxy = {"server": proxy_address,
            "username": login,
            "password": password
            }


    with sync_playwright() as p:
        args = []
        args.append("--disable-blink-features=AutomationControlled")

        browser = p.chromium.launch(headless=False, args=args)
        page = browser.new_page()
        config = StealthConfig(navigator_languages=False, navigator_vendor=False, navigator_user_agent=False)
        # stealth_sync(page, config) # Use correct playwright_stealth configuration!

        # browser = p.chromium.launch(args=args, headless=False)
        # context = browser.new_context(locale="en-US")

        # # Injecting Context
        # Tarnished.apply_stealth(context)
        # page = context.new_page()

        page.goto("https://bot.sannysoft.com/", wait_until="networkidle")
        # cache_screenshot(page)
        
        breakpoint()
        browser.close()


if __name__ == "__main__":
    main()


# from playwright.sync_api import Page, sync_playwright
# from playwright_stealth import stealth_sync, StealthConfig

# api_key = "YOUR_API_KEY_HERE"

# with sync_playwright() as p:
#     browser = p.chromium.launch(headless=False)
#     page = browser.new_page()
#     config = StealthConfig(navigator_languages=False, navigator_vendor=False, navigator_user_agent=False)
#     stealth_sync(page, config) # Use correct playwright_stealth configuration!
    
#     # Playwright code that causes a TikTok or Douyin captcha...

#     sadcaptcha = PlaywrightSolver(page, api_key)
#     sadcaptcha.solve_captcha_if_present()    