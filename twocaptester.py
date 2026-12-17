import requests
import time
import random

twocaptcha_key = "30853550dc1cbd712b4e8c06f4e5a796"


proxypools = [
    "u0a8c217b562505b8-zone-custom-region-ae-session-WUdHxX6PG-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
    "u0a8c217b562505b8-zone-custom-region-ae-session-LZ3T2hYnl-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
    "u0a8c217b562505b8-zone-custom-region-ae-session-P6uhFekzo-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
    "u0a8c217b562505b8-zone-custom-region-ae-session-XZU6zkbrT-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
    "u0a8c217b562505b8-zone-custom-region-ae-session-cVkVnLpN3-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
    "u0a8c217b562505b8-zone-custom-region-ae-session-UvXZkaLyR-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
    "u0a8c217b562505b8-zone-custom-region-ae-session-6gUM8UNba-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
    "u0a8c217b562505b8-zone-custom-region-ae-session-i3DlORqaq-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
    "u0a8c217b562505b8-zone-custom-region-ae-session-D7A9dhfRj-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
    "u0a8c217b562505b8-zone-custom-region-ae-session-sZ0Ohqw3E-sessTime-10:u0a8c217b562505b8@43.152.113.55:2333",
]


def twocaptcha(geourl, proxy, url):
    tcparameter = {
    "clientKey": twocaptcha_key,
    "task": {
        "type": "DataDomeSliderTask",
        "websiteURL": url,
        "captchaUrl": geourl,
        "userAgent": "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Mobile Safari/537.3",
        "proxyType":"http",
        "proxyAddress":proxy.split('@')[-1].split(":")[0], 
        "proxyPort": proxy.split('@')[-1].split(":")[1], 
        "proxyLogin":proxy.split('@')[0].split(":")[0],
        "proxyPassword":proxy.split('@')[0].split(":")[1]
    }
    }
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json",
    }

    res = requests.post('https://api.2captcha.com/createTask', headers=headers, json=tcparameter)
    resp = res.json()
    task_id = resp.get('taskId')
    data2 = {"clientKey": twocaptcha_key,"taskId": task_id}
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
            # breakpoint()
            cookieupdate = resp['solution']['cookie'].split("=")[1].split(";")[0]
            cookies = {
                'datadome':cookieupdate,
                # "__cf_bm": cfbmcookie,
            }
            return cookies
        if status == "failed" or resp.get("errorId"):
            print("failed to solve datadome:", res.text)
            return False


captchaurl ="https://geo.captcha-delivery.com/captcha/?initialCid=AHrlqAAAAAMA6PQOl2GPE2QA_FBdeg==&cid=34hr368RuDVazyAvcdfemUx9dkxFEHUPKeNipcn4g6VtrQCa4D6sPA9h2760vFjlheL3OzlFjXkwwibuwbMnhNpqkNI8fDKwsyJ3965pLPGwRDqmSaFpuPlbYOWTQBbI&referer=http%3A%2F%2Fbck.hermes.com%2Fproduct%3Flocale%3Dus_en%26productsku%3DH085956CC89&hash=2211F522B61E269B869FA6EAFFB5E1&t=fe&s=8945&e=f8b9fc1d1a6128919ffc2826a8cd75278f84005ae0f6468eae0e73a1361280a4"

proxy = random.choice(proxypools)

proxies = {
    "http": f"http://{proxy}",
    "https":f"http://{proxy}",
}

cookies = twocaptcha(geourl=captchaurl, proxy=proxy, url="https://www.hermes.com/us/en/product/lindy-ii-mini-bag-H085956CC89/")