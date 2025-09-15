import requests


response = requests.get("https://httpbin.org/get")
res_json = response.json()
print(res_json)
