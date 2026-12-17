from camoufox.sync_api import Camoufox
# from playwright.sync_api import Playwright, sync_playwright
from browserforge.fingerprints import Screen
import random
import time
import json
from urllib.parse import quote_plus, quote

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

def route_intercept(route):
    if route.request.resource_type == "image":
        print(f"Blocking the image request to: {route.request.url}")
        return route.abort()
    if "google" in route.request.url:
        print(f"blocking {route.request.url} as it contains Google")
        return route.abort()
    return route.continue_()



padd=str(random.choice(proxypools)).split('@')
proxy_address = padd[1]
login = padd[0].split(":")[0]
password = padd[0].split(":")[1]
# geo.iproyal.com:12321:qCVIVja9MOwhXLdq:agcOHyRhV4b6DWCn_country-ae,id_session-VFij1XDP_lifetime-10m
proxy = {"server": f"http://{proxy_address}",
            "username": login,
            "password": password
        }
url = "https://www.hermes.com/us/en/product/lindy-ii-mini-bag-H085956CK55/"
with Camoufox(headless=True, proxy=proxy, geoip=True, os=('macos'),screen=Screen(max_width=1920, max_height=1080)) as browser:
    page = browser.new_page(locale="en-US")
    while True:
        response = page.goto(url, wait_until="networkidle")
        restext = response.body().decode("utf-8")
        resheaders = response.all_headers()
        captcha_url = ""
        if response.status == 403 or "geo.captcha-delivery.com" in restext:
            # breakpoint()
            if 'dd=' in restext:
                
                dd = restext.split('dd=')[1]
                dd = dd.split('</script')[0]
                dd = json.loads(dd.replace("'", '"'))
                cid = resheaders.get('set-cookie').split('datadome=')[1]
                cid = cid.split(';')[0]
                try:
                    captcha_url = f"https://geo.captcha-delivery.com/captcha/?initialCid={dd['cid']}&hash={dd['hsh']}&cid={cid}&t={dd['t']}&referer={quote_plus(url)}&s={dd['s']}&e={dd['e']}"
                except:
                    time.sleep(random.choice(range(5,20)))
                    continue
            else:
                possible_paths = ["/captcha/", "/interstitial/"]
                for path in possible_paths:
                    start_index = restext.find(f"https://geo.captcha-delivery.com{path}")
                    if start_index != -1:
                        end_index = restext.find('"', start_index)
                        captcha_url = restext[start_index:end_index]

            # print(captcha_url)
            if "t=fe" in captcha_url:
                print(captcha_url)
                breakpoint()
            time.sleep(random.choice(range(5,20)))
            continue
        else:
            break
    print(response.status)
    response.body()
    breakpoint()
