from curl_cffi import requests as curlreq, Curl, CurlOpt
import random
import time
import json
from urllib.parse import quote_plus, quote
from anticaptchaofficial.antigatetask import *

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

twocaptcha_key = "30853550dc1cbd712b4e8c06f4e5a796"
anticap_key = "4699978d51f51dda9ce19bd6baf5a782"
website_url = "https://www.hermes.com/us/en/product/lindy-26-bag-H073428CK89/"
user_agent = "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Mobile Safari/537.3"

def twocaptcha(geourl, proxy, url):
    import requests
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

def anticaptcha(proxy, url):
    import requests
    padd=str(proxy).split('@')
    proxy_address = padd[1].split(':')[0]
    port = int(padd[1].split(':')[1])
    login = padd[0].split(":")[0]
    password = padd[0].split(":")[1]
    # solver = antigateTask()
    # solver.set_verbose(1)
    # solver.prox
    taskdict = {
        "clientKey":anticap_key,
        "task":
            {
                "type":"AntiGateTask",
                "websiteURL":url,
                "templateName":"Bypass DataDome",
                "variables": {
                    
                },
                "proxyAddress":proxy_address,
                "proxyPort":int(port),
                "proxyLogin":login,
                "proxyPassword":password,
                "proxyType":"http",
            }
    }
    # breakpoint()
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json",
        "User-Agent":user_agent,
    }

    res = requests.post('https://api.anti-captcha.com/createTask', headers=headers, json=taskdict)
    resp = res.json()
    task_id = resp.get('taskId')
    data2 = {"clientKey": anticap_key,"taskId": task_id}
    while True:
        time.sleep(2)
        res = requests.post('https://api.anti-captcha.com/getTaskResult', headers=headers, json=data2)
        resp = res.json()
        print(res.text)
        status = resp.get('status', '')
        if status == "ready":
            print("successfully got cookie")
            # breakpoint()
            cookies = resp['solution']['cookie']
            return cookies
        if status == "failed" or resp.get("errorId"):
            print(proxy_address, port, login, password)
            print("failed to solve datadome:", res.text)
            return False


def get_captcha_url(text, url):
        geourl = False
        if 'dd=' in text:
            dd = text.split('dd=')[1]
            dd = dd.split('</script')[0]
            dd = json.loads(dd.replace("'", '"'))
            cid = "".join(res.headers.get('Set-Cookie')).split('datadome=')[1]
            initcid = res.headers.get('X-Datadome-Cid')
            # breakpoint()
            cid = cid.split(';')[0]
            try:
                # qurl = website_url
                qurlno = f"http{url[5:]}" #"http://bck.hermes.com/product?locale=us_en&productsku=H073428CK89"
                # qurlno = "https://www.hermes.com/"
                geourl = f"https://geo.captcha-delivery.com/captcha/?initialCid={initcid}&hash={dd['hsh']}&cid={cid}&t={dd['t']}&referer={quote_plus(qurlno)}&s={dd['s']}&e={dd['e']}"
            except:
                return False
        else:
            possible_paths = ["/captcha/", "/interstitial/"]
            for path in possible_paths:
                start_index = text.find(f"https://geo.captcha-delivery.com{path}")
                if start_index != -1:
                    end_index = text.find('"', start_index)
                    geourl = text[start_index:end_index]
        return geourl

sess = curlreq.Session()
cookies = False

while True:
    # sess.proxies = proxies
    # sess.rebuild_proxies(proxies)
    # sess.timeout = 120
    # sess.impersonate = random.choice(["chrome", "safari", "safari_ios"])
    # sess.impersonate = random.choice(["chrome99","chrome100","chrome101","chrome104","chrome107","chrome110","chrome116","chrome119","chrome120","chrome123","chrome124","chrome99_android","edge99","edge101","safari15_3","safari15_5","safari17_0","safari17_2_ios"])
    # impersonate = random.choice(["chrome99","chrome100","chrome101","chrome104","chrome107","chrome110","chrome116","chrome119","chrome120","chrome123","chrome124","chrome99_android","edge99","edge101","safari15_3","safari15_5","safari17_0","safari17_2_ios"])
    proxy = random.choice(proxypools)
    proxies = {
        "http": f"http://{proxy}",
        "https":f"http://{proxy}",
    }
    sess.proxies.update(proxies)

    impersonate = random.choice(["chrome", "safari", "safari_ios"])
    
    sess.impersonate = impersonate
    # url = "https://bck.hermes.com/product?locale=us_en&productsku=H085956CK55"
    url = "https://www.hermes.com/us/en/product/lindy-ii-mini-bag-H085956CK55/"
    # website_url = "https://www.hermes.com/us/en/product/lindy-ii-mini-bag-H085956CK55/"
    # url = "https://www.hermes.com/"

    try:
        res = sess.get(url)
    except Exception as e:
        print(e)
        continue
    print(res.text)
    # breakpoint()


    # breakpoint()
    if res.status_code == 403 or "geo.captcha-delivery.com" in res.text:
        captcha_url = get_captcha_url(text=res.text, url=url)
        if captcha_url:
            if "t=fe" in captcha_url:
                print(captcha_url)
                # cookies = twocaptcha(geourl=captcha_url, proxy=proxy, url="https://www.hermes.com")
                anticaptcha(proxy=proxy, url=url)
            else:
                print("captcha_url not t=fe")
        else:
            print("captcha_url error")
    elif res.status_code == 404:
        print("product not found")
    elif res.status_code==200:
        print("product found")
    else:
        print("Error")
    rsleep = random.choice(range(5,10))
    time.sleep(rsleep)
