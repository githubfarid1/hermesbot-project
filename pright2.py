import asyncio
from undetected_playwright.async_api import async_playwright, Playwright
from playwright_stealth import stealth_async

# from playwright.async_api import async_playwright, Playwright
import random

proxypools = [
"u0a8c217b562505b8-zone-custom-region-eu-session-qTm5Nque2-sessTime-10:u0a8c217b562505b8@118.193.59.102:2333",
"u0a8c217b562505b8-zone-custom-region-eu-session-Or1o91SYQ-sessTime-10:u0a8c217b562505b8@118.193.59.102:2333",
"u0a8c217b562505b8-zone-custom-region-eu-session-4e7mP1wKL-sessTime-10:u0a8c217b562505b8@118.193.59.102:2333",
"u0a8c217b562505b8-zone-custom-region-eu-session-3FhrJopPf-sessTime-10:u0a8c217b562505b8@118.193.59.102:2333",
"u0a8c217b562505b8-zone-custom-region-eu-session-xmmvryb2Q-sessTime-10:u0a8c217b562505b8@118.193.59.102:2333",
"u0a8c217b562505b8-zone-custom-region-eu-session-NIIcGjQkF-sessTime-10:u0a8c217b562505b8@118.193.59.102:2333",
"u0a8c217b562505b8-zone-custom-region-eu-session-PgKFaWZkO-sessTime-10:u0a8c217b562505b8@118.193.59.102:2333",
"u0a8c217b562505b8-zone-custom-region-eu-session-JtRPZwzHm-sessTime-10:u0a8c217b562505b8@118.193.59.102:2333",
"u0a8c217b562505b8-zone-custom-region-eu-session-paYInPPGJ-sessTime-10:u0a8c217b562505b8@118.193.59.102:2333",
"u0a8c217b562505b8-zone-custom-region-eu-session-ThKNyjjNy-sessTime-10:u0a8c217b562505b8@118.193.59.102:2333",
"u0a8c217b562505b8-zone-custom-region-eu-session-4pUPsPOoC-sessTime-10:u0a8c217b562505b8@118.193.59.102:2333",
"u0a8c217b562505b8-zone-custom-region-eu-session-MVGXpXIj7-sessTime-10:u0a8c217b562505b8@118.193.59.102:2333",
"u0a8c217b562505b8-zone-custom-region-eu-session-PhKbOKJeB-sessTime-10:u0a8c217b562505b8@118.193.59.102:2333",
"u0a8c217b562505b8-zone-custom-region-eu-session-Ej3kZuzvY-sessTime-10:u0a8c217b562505b8@118.193.59.102:2333",
"u0a8c217b562505b8-zone-custom-region-eu-session-XtX1xLEwW-sessTime-10:u0a8c217b562505b8@118.193.59.102:2333",
"u0a8c217b562505b8-zone-custom-region-eu-session-sYvlkTAcA-sessTime-10:u0a8c217b562505b8@118.193.59.102:2333",
"u0a8c217b562505b8-zone-custom-region-eu-session-JKz9f6hMv-sessTime-10:u0a8c217b562505b8@118.193.59.102:2333",
"u0a8c217b562505b8-zone-custom-region-eu-session-nWmPLnRXq-sessTime-10:u0a8c217b562505b8@118.193.59.102:2333",
"u0a8c217b562505b8-zone-custom-region-eu-session-yqpsAsWga-sessTime-10:u0a8c217b562505b8@118.193.59.102:2333",
"u0a8c217b562505b8-zone-custom-region-eu-session-eHFzFsPpL-sessTime-10:u0a8c217b562505b8@118.193.59.102:2333",
"u0a8c217b562505b8-zone-custom-region-eu-session-5cxu1xVwL-sessTime-10:u0a8c217b562505b8@118.193.59.102:2333",
"u0a8c217b562505b8-zone-custom-region-eu-session-cgQcjusrF-sessTime-10:u0a8c217b562505b8@118.193.59.102:2333",
"u0a8c217b562505b8-zone-custom-region-eu-session-lXd9YEPwL-sessTime-10:u0a8c217b562505b8@118.193.59.102:2333",
"u0a8c217b562505b8-zone-custom-region-eu-session-N5bZroVTt-sessTime-10:u0a8c217b562505b8@118.193.59.102:2333",
"u0a8c217b562505b8-zone-custom-region-eu-session-MWdcCMoow-sessTime-10:u0a8c217b562505b8@118.193.59.102:2333",
"u0a8c217b562505b8-zone-custom-region-eu-session-rg2SVUFLk-sessTime-10:u0a8c217b562505b8@118.193.59.102:2333",
"u0a8c217b562505b8-zone-custom-region-eu-session-DCcLyYNpI-sessTime-10:u0a8c217b562505b8@118.193.59.102:2333",
"u0a8c217b562505b8-zone-custom-region-eu-session-HI7b9OOxh-sessTime-10:u0a8c217b562505b8@118.193.59.102:2333",
"u0a8c217b562505b8-zone-custom-region-eu-session-WkIiZNuYR-sessTime-10:u0a8c217b562505b8@118.193.59.102:2333",
"u0a8c217b562505b8-zone-custom-region-eu-session-i0ELS965n-sessTime-10:u0a8c217b562505b8@118.193.59.102:2333",
"u0a8c217b562505b8-zone-custom-region-eu-session-iagbeoiFq-sessTime-10:u0a8c217b562505b8@118.193.59.102:2333",
"u0a8c217b562505b8-zone-custom-region-eu-session-Be7yi2k43-sessTime-10:u0a8c217b562505b8@118.193.59.102:2333",
"u0a8c217b562505b8-zone-custom-region-eu-session-3rXatPmkV-sessTime-10:u0a8c217b562505b8@118.193.59.102:2333",
"u0a8c217b562505b8-zone-custom-region-eu-session-ofLzrxsha-sessTime-10:u0a8c217b562505b8@118.193.59.102:2333",
"u0a8c217b562505b8-zone-custom-region-eu-session-l3wEY2Z92-sessTime-10:u0a8c217b562505b8@118.193.59.102:2333",
"u0a8c217b562505b8-zone-custom-region-eu-session-IxuKT5Zqx-sessTime-10:u0a8c217b562505b8@118.193.59.102:2333",
"u0a8c217b562505b8-zone-custom-region-eu-session-zujziyUrU-sessTime-10:u0a8c217b562505b8@118.193.59.102:2333",
"u0a8c217b562505b8-zone-custom-region-eu-session-SNelkowKa-sessTime-10:u0a8c217b562505b8@118.193.59.102:2333",
"u0a8c217b562505b8-zone-custom-region-eu-session-5dxUgwuk1-sessTime-10:u0a8c217b562505b8@118.193.59.102:2333",
"u0a8c217b562505b8-zone-custom-region-eu-session-pX3V6vFif-sessTime-10:u0a8c217b562505b8@118.193.59.102:2333",
"u0a8c217b562505b8-zone-custom-region-eu-session-clKXEn02L-sessTime-10:u0a8c217b562505b8@118.193.59.102:2333",
"u0a8c217b562505b8-zone-custom-region-eu-session-OPdjmWGQD-sessTime-10:u0a8c217b562505b8@118.193.59.102:2333",
"u0a8c217b562505b8-zone-custom-region-eu-session-s7mbeRiB1-sessTime-10:u0a8c217b562505b8@118.193.59.102:2333",
"u0a8c217b562505b8-zone-custom-region-eu-session-GntUdeL4B-sessTime-10:u0a8c217b562505b8@118.193.59.102:2333",
"u0a8c217b562505b8-zone-custom-region-eu-session-lYwXEZ6bS-sessTime-10:u0a8c217b562505b8@118.193.59.102:2333",
"u0a8c217b562505b8-zone-custom-region-eu-session-IaxcBaMv2-sessTime-10:u0a8c217b562505b8@118.193.59.102:2333",
"u0a8c217b562505b8-zone-custom-region-eu-session-EdLG9kcmH-sessTime-10:u0a8c217b562505b8@118.193.59.102:2333",
"u0a8c217b562505b8-zone-custom-region-eu-session-rqcn15p55-sessTime-10:u0a8c217b562505b8@118.193.59.102:2333",
"u0a8c217b562505b8-zone-custom-region-eu-session-MkhVRhk2H-sessTime-10:u0a8c217b562505b8@118.193.59.102:2333",
"u0a8c217b562505b8-zone-custom-region-eu-session-uGQKCe8i0-sessTime-10:u0a8c217b562505b8@118.193.59.102:2333",

]

async def scrape_data(playwright: Playwright):
    padd=str(random.choice(proxypools)).split('@')
    proxy_address = padd[1]
    login = padd[0].split(":")[0]
    password = padd[0].split(":")[1]

    proxy = {"server": proxy_address,
            "username": login,
            "password": password
            }

    args = []
    args.append("--disable-blink-features=AutomationControlled")
    browser = await playwright.chromium.launch(headless=False, args=args, proxy=proxy)
    page = await browser.new_page()
    stealth_async(page)
    # await page.goto("https://www.browserscan.net/")
    # await page.goto("https://abrahamjuliot.github.io/creepjs/")
    await page.goto("https://www.hermes.com/us/en/product/lindy-ii-mini-bag-H085956CK55/")

    
    input("Press ENTER to exit:")
    await browser.close()

async def main():
    async with async_playwright() as playwright:
        await scrape_data(playwright)

if __name__ == "__main__":
    loop = asyncio.ProactorEventLoop()
    loop.run_until_complete(main())