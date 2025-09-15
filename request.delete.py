import requests

url = 'https://jsonplaceholder.typicode.com/'

response = requests.get(url)
print(response.text)
print(response.status_code)
print("\n")
response =  requests.delete(url)
print(response)
print(response.status_code)
# print(response.json())
