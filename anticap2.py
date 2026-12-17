import requests
from anticaptchaofficial.antigatetask import *
import random
from tls_client import Session
import json
import time
from browserforge.fingerprints import Screen, FingerprintGenerator
from urllib.parse import quote_plus, quote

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
website_url = "https://bck.hermes.com/product?locale=us_en&productsku=H073428CK89"
user_agent = "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Mobile Safari/537.3"

def anticaptcha(proxy, url):
    padd=str(proxy).split('@')
    proxy_address = padd[1].split(':')[0]
    port = int(padd[1].split(':')[1])
    login = padd[0].split(":")[0]
    password = padd[0].split(":")[1]
    solver = antigateTask()
    solver.set_verbose(1)
    solver.set_key(key)
    solver.set_website_url(url)
    solver.set_proxy_address(proxy_address)
    solver.set_proxy_port(port)
    solver.set_proxy_login(login)
    solver.set_proxy_type("http")
    solver.set_proxy_password(password)
    solver.set_template_name("Bypass DataDome")
    solver.set_variables({

    })

    result  = solver.solve_and_return_solution()
    if result != 0:
        cookies, localStorage, fingerprint, url, domain = result["cookies"], result["localStorage"], result["fingerprint"], result["url"], result["domain"]
        print("cookies: ", cookies)
        print("localStorage: ", localStorage)
        print("fingerprint: ", fingerprint)
        print("url: "+url)
        print("domain: "+domain)
    else:
        print("task finished with error "+solver.error_code)


session = Session(client_identifier="chrome_120")
cookies = False
proxy = random.choice(proxypools)
proxies = {
    "http": f"http://{proxy}",
    "https":f"http://{proxy}",
}
ip = requests.get('https://api.ipify.org', proxies=proxies).content.decode('utf8')
print('My public IP address is: {}'.format(ip))

ip = requests.get('https://api.ipify.org', proxies=proxies).content.decode('utf8')
print('My public IP address is: {}'.format(ip))
cookies = anticaptcha(proxy=proxy, url=website_url)