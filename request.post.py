import requests

payload = {
  "name":"vishnu",
  "age":23
}

response = requests.post("https://httpbin.org/post", data=payload)
print(response.url)
res_json = response.json()
del res_json['origin']
del res_json['url']
print(res_json) 