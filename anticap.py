# import requests
from anticaptchaofficial.antigatetask import *
import random
from tls_client import Session
import json
import time
from browserforge.fingerprints import Screen, FingerprintGenerator
from urllib.parse import quote_plus, quote
from curl_cffi import requests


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
key = "4699978d51f51dda9ce19bd6baf5a782"
website_url = "https://www.hermes.com/us/en/product/lindy-26-bag-H073428CK89/"
user_agent = "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Mobile Safari/537.3"

def proxytester(proxy):
    # padd=str(proxy).split('@')
    # proxy_address = padd[1].split(':')[0]
    # port = int(padd[1].split(':')[1])
    # login = padd[0].split(":")[0]
    # password = padd[0].split(":")[1]
    print(proxy)
    proxies = {
        'http': f'http://{proxy}',
        'https': f'http://{proxy}',
    }

    #curl -i --connect-timeout 3 --proxy 43.152.113.55:2333 --proxy-user u0a8c217b562505b8-zone-custom-region-sg-session-wILSRO4Ct-sessTime-10:u0a8c217b562505b8 "https://antigate.com/iptest.php/?long_string_for_testing_support_of_long_get_parameters_which_recaptcha_widget_sends_back_to_their_server_via_http_get_request_long_string_for_testing_support_of_long_get_parameters_which_recaptcha_widget_sends_back_to_their_server_via_http_get_request_long_string_for_testing_support_of_long_get_parameters_which_recaptcha_widget_sends_back_to_their_server_via_http_get_request_long_string_for_testing_support_of_long_get_parameters_which_recaptcha_widget_sends_back_to_their_server_via_http_get_request_long_string_for_testing_support_of_long_get_parameters_which_recaptcha_widget_sends_back_to_their_server_via_http_get_request_long_string_for_testing_support_of_long_get_parameters_which_recaptcha_widget_sends_back_to_their_server_via_http_get_request_long_string_for_testing_support_of_long_get_parameters_which_recaptcha_widget_sends_back_to_their_server_via_http_get_request_long_string_for_testing_support_of_long_get_parameters_which_recaptcha_widget_sends_back_to_their_server_via_http_get_request_long_string_for_testing_support_of_long_get_parameters_which_recaptcha_widget_sends_back_to_their_server_via_http_get_request_long_string_for_testing_support_of_long_get_parameters_which_recaptcha_widget_sends_back_to_their_server_via_http_get_request_"
    
    # response = requests.get(
    #     'https://antigate.com/iptest.php/?long_string_for_testing_support_of_long_get_parameters_which_recaptcha_widget_sends_back_to_their_server_via_http_get_request_long_string_for_testing_support_of_long_get_parameters_which_recaptcha_widget_sends_back_to_their_server_via_http_get_request_long_string_for_testing_support_of_long_get_parameters_which_recaptcha_widget_sends_back_to_their_server_via_http_get_request_long_string_for_testing_support_of_long_get_parameters_which_recaptcha_widget_sends_back_to_their_server_via_http_get_request_long_string_for_testing_support_of_long_get_parameters_which_recaptcha_widget_sends_back_to_their_server_via_http_get_request_long_string_for_testing_support_of_long_get_parameters_which_recaptcha_widget_sends_back_to_their_server_via_http_get_request_long_string_for_testing_support_of_long_get_parameters_which_recaptcha_widget_sends_back_to_their_server_via_http_get_request_long_string_for_testing_support_of_long_get_parameters_which_recaptcha_widget_sends_back_to_their_server_via_http_get_request_long_string_for_testing_support_of_long_get_parameters_which_recaptcha_widget_sends_back_to_their_server_via_http_get_request_long_string_for_testing_support_of_long_get_parameters_which_recaptcha_widget_sends_back_to_their_server_via_http_get_request_',
    #     proxies=proxies,
    #     timeout=(3, None),
    # )

    #curl -i --connect-timeout 3 --proxy 43.152.113.55:2333 --proxy-user u0a8c217b562505b8-zone-custom-region-sg-session-wILSRO4Ct-sessTime-10:u0a8c217b562505b8 http://www.google.com/images/nav_logo242.png
    # response = requests.get('http://www.google.com/images/nav_logo242.png', proxies=proxies, timeout=(3, None))
    
    #curl -i --connect-timeout 3 --proxy 43.152.113.55:2333 --proxy-user u0a8c217b562505b8-zone-custom-region-sg-session-wILSRO4Ct-sessTime-10:u0a8c217b562505b8 -H "Origin: https://www.google.com" -H "application/x-www-form-urlencoded;charset=UTF-8" --data v=rr20241009862704 'https://www.google.com/recaptcha/api2/userverify?k=6LfP0CITAAAAAHq9FOgCo7v_fb0-pmmH9VW3ziFs'
    headers = {
        'Origin': 'https://www.google.com',
        # 'application/x-www-form-urlencoded': '',
        # 'Content-Type': 'application/x-www-form-urlencoded',
    }

    params = {
        'k': '6LfP0CITAAAAAHq9FOgCo7v_fb0-pmmH9VW3ziFs',
    }

    data = {
        'v': 'rr20241009701100',
    }

    response = requests.post(
        'https://www.google.com/recaptcha/api2/userverify',
        params=params, default_headers=False,
        headers=headers,
        data=data,
        proxies=proxies,
        impersonate="chrome110"
    )
    
    print(response.status_code)
    
    breakpoint()
    exit()
def anticaptcha(proxy, url):
    padd=str(proxy).split('@')
    proxy_address = padd[1].split(':')[0]
    port = int(padd[1].split(':')[1])
    login = padd[0].split(":")[0]
    password = padd[0].split(":")[1]
    # solver = antigateTask()
    # solver.set_verbose(1)
    # solver.set_key(key)
    # solver.set_website_url(url)
    # solver.set_proxy_address(proxy_address)
    # solver.set_proxy_port(port)
    # solver.set_proxy_login(login)
    # solver.set_proxy_type("http")
    # solver.set_proxy_password(password)
    # solver.set_template_name("Bypass DataDome")
    # solver.set_variables({

    # })

    # result  = solver.solve_and_return_solution()
    # if result != 0:
    #     cookies, localStorage, fingerprint, url, domain = result["cookies"], result["localStorage"], result["fingerprint"], result["url"], result["domain"]
    #     print("cookies: ", cookies)
    #     print("localStorage: ", localStorage)
    #     print("fingerprint: ", fingerprint)
    #     print("url: "+url)
    #     print("domain: "+domain)
    # else:
    #     print("task finished with error "+solver.error_code)

    taskdict = {
        "clientKey":key,
        "task":
            {
                "type":"AntiGateTask",
                "websiteURL":url,
                "templateName":"Bypass DataDome",
                "variables": {
                    
                },
                "proxyAddress":proxy_address,
                "proxyPort":port,
                "proxyLogin":login,
                "proxyPassword":password,
                "proxyType":"http",
            }
    }

    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json",
        "User-Agent":user_agent,
    }

    res = requests.post('https://api.anti-captcha.com/createTask', headers=headers, json=taskdict)
    resp = res.json()
    task_id = resp.get('taskId')
    data2 = {"clientKey": key,"taskId": task_id}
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
            print("failed to solve datadome:", res.text)
            return False


session = Session(client_identifier="chrome_120")
cookies = False
while True:
    # session = Session("chrome_120")
    proxy = random.choice(proxypools)
    proxytester(proxy=proxy)

    proxies = {
        "http": f"http://{proxy}",
        "https":f"http://{proxy}",
    }
    ip = requests.get('https://api.ipify.org', proxies=proxies).content.decode('utf8')
    print('My public IP address is: {}'.format(ip))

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
        "Sec-Fetch-Site": "none",
        "User-Agent": user_agent,
        "Upgrade-Insecure-Requests": temps.headers.get(
            "Upgrade-Insecure-Requests"
        ),
        "X-Hermes-Locale": "us_en",
    }
    # breakpoint()


    # headers = productheaders.copy()
    # headers['origin'] = website_url
    # headers['referer'] = website_url

    
    # session.headers.update(headers)


    tempheaders["Host"] = "www.hermes.com"
    tempheaders['Origin'] = "https://www.hermes.com"
    tempheaders['Referer'] = "https://www.hermes.com/"
    # tempheaders['TE']="trailers"
    # tempheaders["Connection"] = "keep-alive"

    # tempheaders["Accept"] = "application/json, text/plain, */*"
    tempheaders["Accept-Encoding"] = "gzip, deflate, br, zstd"
    if cookies:
        session.cookies.update(cookies)
    session.headers.update(tempheaders)
    res = session.get(url=website_url)
    if res.status_code == 400 or res.status_code==301:
        print(res.text)
        continue
    
    if res.status_code == 403:
        ddcookie = "".join(res.headers.get('Set-Cookie')).split('datadome=')[1].split(";")[0]
        # breakpoint()
        try:
            cfbmcookie = "".join(res.headers.get('Set-Cookie')).split("__cf_bm=")[1].split(";")[0]
            cookies = {
                "datadome": ddcookie,
                "__cf_bm": cfbmcookie,
            }

        except:
            cookies = {
                "datadome": ddcookie,
            }
        break

# breakpoint()
while True:
    # time.sleep(10)
    # tempheaders["Accept"] = "application/json, text/plain, */*"
    # # breakpoint()
    # tempheaders["Host"] = "bck.hermes.com"

    # tempheaders["Sec-Fetch-Dest"]= "empty"
    # tempheaders["Sec-Fetch-Mode"]= "cors"
    # tempheaders["Sec-Fetch-Site"]= "same-site"
    # tempheaders["Accept-Encoding"]="gzip, deflate, br, zstd"
    # tempheaders["Accept-Language"]="en-US,en;q=0.5"
    # tempheaders["Connection"]="keep-alive"
    # tempheaders["TE"]="trailers"
    session.headers.clear()
    session.cookies.clear()
    session.headers.update(tempheaders)
    session.cookies.update(cookies)
    res = session.get(url=website_url)
    # res = session.get(url="http://bck.hermes.com/product")
    print(res.text)
    # breakpoint()
    if res.status_code == 403 or "geo.captcha-delivery.com" in res.text:
        # breakpoint()
        if 'dd=' in res.text:
            dd = res.text.split('dd=')[1]
            dd = dd.split('</script')[0]
            dd = json.loads(dd.replace("'", '"'))
            cid = "".join(res.headers.get('Set-Cookie')).split('datadome=')[1]
            cid = cid.split(';')[0]
            try:
                qurl = website_url
                qurlno = f"http{qurl[5:]}" #"http://bck.hermes.com/product?locale=us_en&productsku=H073428CK89"
                geourl = f"https://geo.captcha-delivery.com/captcha/?initialCid={dd['cid']}&hash={dd['hsh']}&cid={cid}&t={dd['t']}&referer={quote_plus(qurlno)}&s={dd['s']}&e={dd['e']}"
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
    proxy = random.choice(proxypools)
    proxies = {
        "http": f"http://{proxy}",
        "https":f"http://{proxy}",
    }
    session.proxies.update(proxies)

    ddcookie = "".join(res.headers.get('Set-Cookie')).split('datadome=')[1].split(";")[0]
    # breakpoint()
    try:
        cfbmcookie = "".join(res.headers.get('Set-Cookie')).split("__cf_bm=")[1].split(";")[0]
        cookies = {
            "datadome": ddcookie,
            "__cf_bm": cfbmcookie,
        }

    except:
        cookies = {
            "datadome": ddcookie,
        }
    print(cookies)
# breakpoint()
ip = requests.get('https://api.ipify.org', proxies=proxies).content.decode('utf8')
print('My public IP address is: {}'.format(ip))
cookies = anticaptcha(proxy=proxy, url=website_url)
breakpoint()