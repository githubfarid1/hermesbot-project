from camoufox.sync_api import Camoufox
# from playwright.sync_api import Playwright, sync_playwright
from browserforge.fingerprints import Screen
import random
import time
import json
from urllib.parse import quote_plus, quote

proxypools = [
"u0a8c217b562505b8-zone-custom-region-rsa-session-WWs1wLdmM-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-region-rsa-session-JQfsFRTEI-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-region-rsa-session-ZCxl76Ow1-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-region-rsa-session-XMtdgkG0f-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-region-rsa-session-LvlxF0uZs-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-region-rsa-session-Bii1hfhHR-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-region-rsa-session-wdsi7zbUb-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-region-rsa-session-waPdj1OvR-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-region-rsa-session-SciGklAUr-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-region-rsa-session-iYAdkg5dP-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-region-rsa-session-aZfy0DbA5-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-region-rsa-session-f5iYeDytN-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-region-rsa-session-t8fPbcTQp-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-region-rsa-session-Mnn9I34bq-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-region-rsa-session-bvwnRvFZ0-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-region-rsa-session-C2CpjpR91-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-region-rsa-session-DYUS6HJkM-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-region-rsa-session-U65arIxy6-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-region-rsa-session-M4uwTyqy1-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-region-rsa-session-fK7WYBKC2-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-region-rsa-session-Pq2ow06Ae-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-region-rsa-session-mS0aRhKU2-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-region-rsa-session-ByjKEHQUN-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-region-rsa-session-lKAj8tPjt-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-region-rsa-session-o329Ilr6Q-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-region-rsa-session-J2kmnfb46-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-region-rsa-session-algVggXmr-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-region-rsa-session-HDAmzCY6w-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-region-rsa-session-rfmXMsylR-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-region-rsa-session-p6Gz0Fjfg-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-region-rsa-session-sRHSNrvKy-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-region-rsa-session-0O7vU7Vjy-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-region-rsa-session-x8frYskSq-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-region-rsa-session-lW6GkexAq-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-region-rsa-session-qETbXoWAj-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-region-rsa-session-7H1yZLWOS-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-region-rsa-session-g92FSpJUJ-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-region-rsa-session-o2sM6Yfu8-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-region-rsa-session-0yhvT7L3S-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-region-rsa-session-UlB4BZuPZ-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-region-rsa-session-UcHip200h-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-region-rsa-session-n8TdP58nH-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-region-rsa-session-9TkwxFrFQ-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-region-rsa-session-g5EdC47f5-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-region-rsa-session-okZd0Zqq8-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-region-rsa-session-ZJ3Caf6ai-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-region-rsa-session-vjPxkg9qH-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-region-rsa-session-hxYqZtGFN-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-region-rsa-session-FzaloZSZx-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-region-rsa-session-7V2YMPFtf-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",

]
urls = [
    "https://www.hermes.com/us/en/product/lindy-ii-mini-bag-H085956CC89/",
    "https://www.hermes.com/us/en/product/lindy-ii-mini-bag-H085956CK09/",
    "https://www.hermes.com/us/en/product/lindy-ii-mini-bag-H085956CK55/",
    "https://www.hermes.com/us/en/product/lindy-26-bag-H073428CK37/",
    "https://www.hermes.com/us/en/product/lindy-ii-mini-bag-H085956CKT7/",
    "https://www.hermes.com/us/en/product/lindy-26-bag-H073428CK55/",
    "https://www.hermes.com/us/en/product/lindy-26-bag-H073428CK89/",
    "https://www.hermes.com/us/en/product/lindy-26-bag-H073430CC8L/",
    "https://www.hermes.com/us/en/product/lindy-ii-mini-bag-H085956CK18/",
    "https://www.hermes.com/us/en/product/lindy-ii-mini-bag-H085956CK8Q/",
    "https://www.hermes.com/us/en/product/lindy-ii-mini-bag-H085956CKU4/",
    "https://www.hermes.com/us/en/product/lindy-ii-mini-bag-H085956CK37/",
    "https://www.hermes.com/us/en/product/lindy-ii-mini-bag-H085956CC8Q/",
    "https://www.hermes.com/us/en/product/constance-long-to-go-wallet-H080125CK89/",
    "https://www.hermes.com/us/en/product/constance-long-to-go-wallet-H080125CK10/",

]
def route_intercept(route):
    # if route.request.resource_type in ['image', 'stylesheet', 'font']:
    #     # print(f"Blocking the image request to: {route.request.url}")
    #     return route.abort()
    print(route.request.url)
    if   "google" in route.request.url or "facebook" in route.request.url or "contentsquare" in route.request.url:
        print(f"blocking {route.request.url}")
        return route.abort()
    return route.continue_()

def get_new_proxy():
    padd=str(random.choice(proxypools)).split('@')
    proxy_address = padd[1]
    login = padd[0].split(":")[0]
    password = padd[0].split(":")[1]
    # geo.iproyal.com:12321:qCVIVja9MOwhXLdq:agcOHyRhV4b6DWCn_country-ae,id_session-VFij1XDP_lifetime-10m
    return {"server": f"http://{proxy_address}",
                "username": login,
                "password": password
    }

def main():
    proxy = get_new_proxy()
    uidx = 0
    while True:
        if uidx >= len(urls):
            break
        with Camoufox(headless=True, proxy=proxy, geoip=True, os=('macos'),screen=Screen(max_width=1920, max_height=1080)) as browser:
            page = browser.new_page(locale="en-US")
            trial = 0
            while True:
                trial += 1
                print('trial', trial)
                if trial > 3:
                    break
                page.route("**/*", route_intercept)
                try:
                    response = page.goto(urls[uidx], wait_until="networkidle", timeout=30000)
                except Exception as e:
                    print("error:", e)
                    continue
                print(response.status)
                if response.status == 403:
                    time.sleep(random.choice(range(5,20)))
                    continue
                else:
                    print("tes", response.status)
                    break
            if trial > 3:
                proxy = get_new_proxy()
            else:
                uidx += 1
            print(response.status)
            if response.status == 404:
                breakpoint()
        time.sleep(random.choice(range(5,20)))

if __name__ == '__main__':
    main()