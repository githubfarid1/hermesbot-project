# import asyncio
from playwright.sync_api import sync_playwright
from playwright_stealth import stealth_sync
import random
import json
from urllib.parse import quote_plus, quote
import time
from fake_useragent import UserAgent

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

def emulate_human_like_behavior(page):
    # Mimic mouse movements and interactions
    page.mouse.move(100, 100)
    page.mouse.down()
    time.sleep(random.uniform(0.5, 1))
    page.mouse.move(200, 200)
    time.sleep(random.uniform(0.5, 1))
    page.mouse.up()

def get_random_user_agent():
    ua = UserAgent(browsers=['firefox'], min_version=120.0, os='windows')
    return ua.random

def get_random_locale():
    with open('Test/browser_settings/locale.txt', 'r') as file:
        locale = file.readlines()

    # Remove leading and trailing whitespace, and choose a random locale
    random_locale = random.choice(locale).strip()
    return random_locale

def get_random_timezone_id():
    with open('Test/browser_settings/timezone_id.txt', 'r') as file:
        timezone_id = file.readlines()

    # Remove leading and trailing whitespace, and choose a random timezone_id
    random_timezone_id = random.choice(timezone_id).strip()
    return random_timezone_id

def get_random_viewport_size():
    # Define a range for random width and height
    min_width = 800
    max_width = 1600
    min_height = 600
    max_height = 1200    
    # Generate random width and height while maintaining aspect ratio
    width = random.randint(min_width, max_width)
    height = width * (max_height - min_height) // (max_width - min_width)
    return width, height



def main():
    padd=str(random.choice(proxypools)).split('@')
    proxy_address = padd[1]
    login = padd[0].split(":")[0]
    password = padd[0].split(":")[1]

    proxy = {"server": proxy_address,
            "username": login,
            "password": password
            }
    # Launch the Playwright instance
    with sync_playwright() as pr:
        # Iterate over the available browser types (Chromium, Firefox, WebKit)
        for browser_type in [pr.firefox]: #, p.firefox, p.webkit]:
            # Launch the browser of the current browser_type
            browser = browser_type.launch(headless=False, proxy=proxy)
            width, height = get_random_viewport_size()
            # Create new context 
            context = browser.new_context(user_agent = get_random_user_agent(),
                                  viewport={"width": width, "height": height},
                                  screen= {"width": width, "height": height},
                                  is_mobile=False,)
 
            # Create new page within the context
            page = context.new_page()
            stealth_sync(page)
 
            # Navigate to the desired URL
            page.goto('https://www.hermes.com/us/en/product/lindy-ii-mini-bag-H085956CK55/')
 
            # Wait for any dynamic content to load
            page.wait_for_load_state("networkidle")
        
            # Take a screenshot of the page and save it with the browser_type name
            # await page.screenshot(path="screenshot.png")
            
            # print("Screenshot captured successfully.")
            breakpoint()

            # Close the browser
            browser.close()
 
main()
