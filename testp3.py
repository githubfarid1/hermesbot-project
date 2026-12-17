import requests
import random
from tls_client import Session as TlsSession
import time
import json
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

headers1 = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:131.0) Gecko/20100101 Firefox/131.0',
    'Accept': '*/*',
    'Accept-Language': 'en-US,en;q=0.5',
    # 'Accept-Encoding': 'gzip, deflate, br, zstd',
    'Access-Control-Request-Method': 'GET',
    'Access-Control-Request-Headers': 'x-hermes-locale',
    'Referer': 'https://www.hermes.com/',
    'Origin': 'https://www.hermes.com',
    'Connection': 'keep-alive',
    'Sec-Fetch-Dest': 'empty',
    'Sec-Fetch-Mode': 'cors',
    'Sec-Fetch-Site': 'same-site',
    'Priority': 'u=4',
    # Requests doesn't support trailers
    # 'TE': 'trailers',
}
website_url = "https://www.hermes.com/us/en/product/lindy-ii-mini-bag-H085956CKT7/"
def extract_captcha_url(response):
    if response.status_code == 403 or "geo.captcha-delivery.com" in response.text:
        # breakpoint()
        if 'dd=' in response.text:
            dd = response.text.split('dd=')[1]
            dd = dd.split('</script')[0]
            dd = json.loads(dd.replace("'", '"'))
            cid = "".join(response.headers.get('Set-Cookie')).split('datadome=')[1]
            cid = cid.split(';')[0]
            return f"https://geo.captcha-delivery.com/captcha/?initialCid={dd['cid']}&hash={dd['hsh']}&cid={cid}&t={dd['t']}&referer={website_url}&s={dd['s']}&e={dd['e']}"
        else:
            possible_paths = ["/captcha/", "/interstitial/"]
            for path in possible_paths:
                start_index = response.text.find(f"https://geo.captcha-delivery.com{path}")
                if start_index != -1:
                    end_index = response.text.find('"', start_index)
                    return response.text[start_index:end_index]
    return "Not DataDome Captcha / Challenge found"

while True:
    proxy = random.choice(proxypools)
    proxies = {
        "http": f"http://{proxy}",
        "https":f"http://{proxy}",
    }
    session = TlsSession("chrome_120") 
    session.proxies.update(proxies)
    session.headers.update(headers1)
    params = {
        'locale': 'us_en',
        'productsku': 'H085956CKT7',
    }
    session.params.update(params)
    response = session.options('https://bck.hermes.com/product')
    # breakpoint()
    cfbm = "".join(response.headers.get('Set-Cookie')).split("=")[1].split(";")[0]
    # import requests

    cookies = {
        # 'datadome': 'pJ0PrYTtFuFjHT178Z07HBuZWUuBVr2h5qDP6D4Wk2Y~K9Lm3hz1nNFpelN3s5xQ4fd16b99p4FQpt9gO57ij7QYZyqmus~G6HuJ~Y77LIL1tiEEpXLgVxlFBSUs81TZ',
        '__cf_bm': cfbm,
    }
    
    headers2 = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:131.0) Gecko/20100101 Firefox/131.0', #req
        'Accept': 'application/json, text/plain, */*',
        'Accept-Language': 'en-US,en;q=0.5',
        # 'Accept-Encoding': 'gzip, deflate, br, zstd',
        # 'Referer': 'https://www.hermes.com/',
        # 'x-hermes-locale': 'us_en',
        # 'Origin': 'https://www.hermes.com',
        # 'Connection': 'keep-alive',
        # 'Cookie': 'datadome=6xL0_6el2w3XAnYCqrGpx14m~aSQDWKItDrYiS6udj7vAdP8f57bR8Oc8adgLhOJegcTwwhuDeWfKYWxZVS4EUbpmt6AyxZ0jBVLdIyPvKkO8Hwv6aLIpd8tc3HDEYWu; __cf_bm=2ZCR.h00k1mgcpdyORS2ReRMBjJ7BweDLm1U4rUwdQg-1728163161-1.0.1.1-bQ2hM3ysSMrYl0bdmFbGAvf4.98KGNf1dv5Bv7r1zgh7ZXJ5ym7naO1dTI3YmlhHpld7dRKtWMLC2Kn0CMxILQ; _ga_Y862HCHCQ7=GS1.1.1728163172.1.0.1728163172.0.0.0; _ga=GA1.1.802338435.1728163173',
        # 'Sec-Fetch-Dest': 'empty',
        # 'Sec-Fetch-Mode': 'cors',
        # 'Sec-Fetch-Site': 'same-site',
        # Requests doesn't support trailers
        # 'TE': 'trailers',
    }

    params = {
        'locale': 'us_en',
        'productsku': 'H085956CKT7',
    }
    # time.sleep(2)
    headers2['origin'] = 'https://www.hermes.com/'
    headers2['referer'] = 'https://www.hermes.com/'

    session.headers.update(headers2)
    session.cookies.update(cookies)
    session.params.update(params)
    session.proxies.update(proxies)
    breakpoint()
    res = session.get(website_url)
    breakpoint()
    tes = extract_captcha_url(res)
    print(tes)
    # if tes:
    #     break
    if "t=fe" in tes:
        break
breakpoint()
headers = {"Content-Type": "application/json","Accept": "application/json",}
data = {"clientKey": "30853550dc1cbd712b4e8c06f4e5a796", 
        "task": {"type": 
                 "DataDomeSliderTask", 
                 "websiteURL": website_url, 
                 "captchaUrl": tes, 
                 "userAgent": "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Mobile Safari/537.3", 
                 "proxyType":"http", 
                 "proxyAddress":proxy.split('@')[-1].split(":")[0], 
                 "proxyPort": proxy.split('@')[-1].split(":")[1], 
                 "proxyLogin":proxy.split('@')[0].split(":")[0],
                 "proxyPassword":proxy.split('@')[0].split(":")[1]
                 }
        }
res = requests.post('https://api.2captcha.com/createTask', headers=headers, json=data)
resp = res.json()
task_id = resp.get('taskId')
data2 = {"clientKey": "30853550dc1cbd712b4e8c06f4e5a796","taskId": task_id}
while True:
    time.sleep(2)
    res = requests.post('https://api.2captcha.com/getTaskResult', headers=headers, json=data2)
    resp = res.json()
    status = resp.get('status', '')
    if status == "ready":
        cookie = resp['solution']['cookie']
        cookie = cookie.split(';')[0].split('=')[1]
        print("successfully got cookie:", cookie)
        breakpoint()
    if status == "failed" or resp.get("errorId"):
        print("failed to solve datadome:", res.text)
        breakpoint()
    print('solve datadome status:', status)

