import requests
import random
from tls_client import Session
import json
import time
from browserforge.fingerprints import Screen, FingerprintGenerator


#2chaptcha
proxypools = [
"u0a8c217b562505b8-zone-custom-region-sg-session-GsiKOoRmO-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-region-sg-session-5az5C9fjA-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-region-sg-session-Ssxc6Ejc6-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-region-sg-session-lsSvUbP5r-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-region-sg-session-ghjJwHift-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-region-sg-session-JaDzmUlx9-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-region-sg-session-wILSRO4Ct-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-region-sg-session-UCgdgZCQg-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-region-sg-session-H4GTvQYJl-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
"u0a8c217b562505b8-zone-custom-region-sg-session-Snu7YwteH-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
]

# cookies = {
# 		"__cf_bm": "AFK5.G7k2H9j1p9BOy39aKO_Qe1eVel0daaHrlEukD4-1728281485-1.0.1.1-G2aVoEGzqU_t3VxczisLaxMOuT6A5cdg_LFfyBV2gmk4EEdw7BTOLMUUmbrVQENfFIPMKIvUt7w4ke17CjHPsw",
# 		"datadome": "OMr8uJWfe9gDn13UAIVeY9LldmIZBbvGa8PX6y6rBfLVRrb7o2s1vq3Ls_VWH_avzcNW2HKdUoRsUxNameq3n6ij~6Z7aymwl~TE3OSYi1iuyyHtp0DJxuQrw5MR_N5a"
# }
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:131.0) Gecko/20100101 Firefox/131.0',
    'Accept': 'application/json, text/plain, */*',
    # 'Accept-Language': 'en-US,en;q=0.5',
    # 'Accept-Encoding': 'gzip, deflate, br, zstd',
    'Referer': 'https://www.hermes.com/',
    'x-hermes-locale': 'us_en',
    'Origin': 'https://www.hermes.com',
    'Connection': 'keep-alive',
    # 'Cookie': '_cs_id=286667c5-3df6-a473-a45b-c7da2a47cc9d.1728215062.1.1728215062.1728215062.1.1762379062949.1; _cs_s=1.0.0.1728216862957; datadome=l4JugI6Ef_AcrC2Er5hQRUff5qGSrkpssJGrXdhDOPhBddoZcLw4YGtmLeDPDgqZiGILrKhD9B4sXuUPBlviIW6UiJQM5qrIST2y41TChffLcOqC3Lx2ohnxE6OnwIav; __cf_bm=AfGPp9aJsiqIY1v8cid3VFFNINCilyM8g.ckH_t27U0-1728215065-1.0.1.1-dqFTf5U4Qj9lYfw7EQo_pclPMJe7PJxeiMtZTpBmGltrkGbGnWscwQlH4vX0zYRliQbUXJWOO884pkMRSVlY3g; _ga_Y862HCHCQ7=GS1.1.1728215065.5.0.1728215065.0.0.0',
    'Sec-Fetch-Dest': 'empty',
    'Sec-Fetch-Mode': 'cors',
    'Sec-Fetch-Site': 'same-site',
    # Requests doesn't support trailers
    # 'TE': 'trailers',
}

params = {
    'locale': 'us_en',
    'productsku': 'H073428CK89',
}
website_url = "https://www.hermes.com/us/en/product/lindy-26-bag-H073428CK89/"
session = Session(client_identifier="chrome_120")
while True:
    # session = Session("chrome_120")
    proxy = random.choice(proxypools)
    proxies = {
        "http": f"http://{proxy}",
        "https":f"http://{proxy}",
    }
    session.proxies.update(proxies)

    screen = Screen(
        min_width=1280, max_width=5120, min_height=720, max_height=2880
    )
    forgeheaders = FingerprintGenerator(
        browser=("chrome", "firefox", "safari", "edge"),
        os=("windows", "macos"),
        device="desktop",
        locale=("en-US", "en"),
        screen=screen,
        http_version=2,
        strict=True,
        mock_webrtc=True,
    )
    temps = forgeheaders.generate()
    productheaders = {
        'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
        'accept-language': 'en-US,en;q=0.9,id;q=0.8',
        'cache-control': 'max-age=0',
        'priority': 'u=0, i',
        'sec-ch-device-memory': '8',
        'sec-ch-ua': '"Microsoft Edge";v="129", "Not=A?Brand";v="8", "Chromium";v="129"',
        'sec-ch-ua-arch': '"x86"',
        'sec-ch-ua-full-version-list': '"Microsoft Edge";v="129.0.2792.52", "Not=A?Brand";v="8.0.0.0", "Chromium";v="129.0.6668.59"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-model': '""',
        'sec-ch-ua-platform': '"Windows"',
        'sec-fetch-dest': 'document',
        'sec-fetch-mode': 'navigate',
        'sec-fetch-site': 'same-origin',
        'sec-fetch-user': '?1',
        'upgrade-insecure-requests': '1',
        # 'referer': "",
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129.0.0.0 Safari/537.36'
    }
    
    tempheaders = {
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
        # "Content-type": "application/x-www-form-urlencoded",
        # "Host": "api-js.datadome.co",
        'Cache-Control': 'max-age=0',
        'Priority': 'u=0, i',
        'Accept-Language': 'en-US,en;q=0.9,id;q=0.8',
        # "Origin": website_url,
        # "Referer": website_url,
        "Accept-Encoding": temps.headers.get("Accept-Encoding"),
        # "Accept-Language": temps.headers.get("Accept-Language"),
        "Sec-Ch-Ua": temps.headers.get("sec-ch-ua"),
        "Sec-Ch-Ua-Mobile": temps.headers.get("sec-ch-ua-mobile"),
        "Sec-Ch-Ua-Platform": temps.headers.get("sec-ch-ua-platform"),
        "Sec-Fetch-Dest": "document",
        "Sec-Fetch-Mode": "navigate",
        "Sec-Fetch-Site": "same-origin",
        "User-Agent": temps.headers.get("User-Agent"),
        "Upgrade-Insecure-Requests": temps.headers.get(
            "Upgrade-Insecure-Requests"
        ),
    }
    # breakpoint()


    # headers = productheaders.copy()
    # headers['origin'] = website_url
    # headers['referer'] = website_url

    
    # session.headers.update(headers)
    tempheaders["Host"] = "www.hermes.com"
    tempheaders["Sec-Fetch-Site"] ="cross-site"
    session.headers.update(tempheaders)
    res = session.get(url=website_url)
    ddcookie = "".join(res.headers.get('Set-Cookie')).split('datadome=')[1].split(";")[0]
    cfbmcookie = "".join(res.headers.get('Set-Cookie')).split("__cf_bm=")[1].split(";")[0]
    # breakpoint()
    cookies = {
        "datadome": ddcookie,
        "__cf_bm": cfbmcookie,
    }
    # breakpoint()
    
    tempheaders['Origin'] = website_url
    tempheaders['Referer'] = website_url
    
    
    session.headers.update(tempheaders)
    session.params.update(params)
    session.cookies.update(cookies)

    res = session.get(url='https://bck.hermes.com/product')
    # res = session.get(url=website_url)

    print(res.text)
    if res.status_code == 403 or "geo.captcha-delivery.com" in res.text:
        if 'dd=' in res.text:
            # breakpoint()
            dd = res.text.split('dd=')[1]
            dd = dd.split('</script')[0]
            dd = json.loads(dd.replace("'", '"'))
            cid = "".join(res.headers.get('Set-Cookie')).split('datadome=')[1]
            cid = cid.split(';')[0]
            try:
                geourl = f"https://geo.captcha-delivery.com/captcha/?initialCid={dd['cid']}&hash={dd['hsh']}&cid={cid}&t={dd['t']}&referer={website_url}&s={dd['s']}&e={dd['e']}"
            except:
                continue
        else:
            possible_paths = ["/captcha/", "/interstitial/"]
            for path in possible_paths:
                start_index = res.text.find(f"https://geo.captcha-delivery.com{path}")
                if start_index != -1:
                    end_index = res.text.find('"', start_index)
                    geourl = res.text[start_index:end_index]
    # breakpoint()
    if "t=fe" in geourl:
        break
    # time.sleep(2)        
tcparameter = {
  "clientKey": "30853550dc1cbd712b4e8c06f4e5a796",
  "task": {
    "type": "DataDomeSliderTask",
    "websiteURL": website_url,
    "captchaUrl": "https://geo.captcha-delivery.com/captcha/?initialCid=AHrlqAAAAAMA7Y3iWIrtMzgA_guh1Q==&cid=ueCGiyVDJBeO7g6CpVVBDDuaY9om5F~KKdTiM4SW4duZcWQZW4zuy70WNcBUpAKj2j4BxY8ktszuuJi84SX_rnCkrT2IBCdNsqBxeLFe7qoz83i4aq5bmpmlVdi24V0D&referer=http%3A%2F%2Fbck.hermes.com%2Fproduct%3Flocale%3Dus_en%26productsku%3DH073428CK89&hash=2211F522B61E269B869FA6EAFFB5E1&t=fe&s=8945&e=77299f7f7779dc2e4e8b312f7fbc559c30f0378f4b71451340526e33554f7ec1",
    "userAgent": "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Mobile Safari/537.3",
    "proxyType":"http",
    "proxyAddress":proxy.split('@')[-1].split(":")[0], 
    "proxyPort": proxy.split('@')[-1].split(":")[1], 
    "proxyLogin":proxy.split('@')[0].split(":")[0],
    "proxyPassword":proxy.split('@')[0].split(":")[1]
  }
}

res = requests.post('https://api.2captcha.com/createTask', headers=headers, json=tcparameter)
resp = res.json()
task_id = resp.get('taskId')
data2 = {"clientKey": "30853550dc1cbd712b4e8c06f4e5a796","taskId": task_id}
# print("Try to solve Captcha", flush=True, end="")
cookies = False
while True:
    time.sleep(2)
    res = requests.post('https://api.2captcha.com/getTaskResult', headers=headers, json=data2)
    # breakpoint()
    resp = res.json()
    print(res.text)
    status = resp.get('status', '')
    if status == "ready":
        print("successfully got cookie")
        cookieupdate = resp['solution']['cookie'].split("=")[1].split(";")[0]
        cookies = {
            'datadome':cookieupdate,
            "__cf_bm": cfbmcookie,
        }
        break
    if status == "failed" or resp.get("errorId"):
        print("failed to solve datadome:", res.text)
        break

# breakpoint()
# session = Session(client_identifier="chrome_120")
# session.headers.update(tempheaders[0])
# session.params.update(params)
# session.cookies.update(cookies)
# session.proxies.update(proxies)
session.cookies.clear()
session.cookies.update(cookies)
res = session.get(url=website_url)
# res = requests.get(website_url, headers=headers, cookies=cookies, proxies=proxies)
# productheaders["referer"] = website_url
# productheaders["origin"] = website_url
# print(website_url, '...', flush=True, end="")
# response = requests.get(website_url, proxies=proxies, cookies=cookies, headers=productheaders)

breakpoint()