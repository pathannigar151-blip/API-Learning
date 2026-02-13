import requests

ENDPOINT = "https://randomuser.me/api/"

response = requests.get(ENDPOINT)

if response.status_code==200:
    data= response.json()
    print((data["results"])[0])
else:
    print("ERROR IS API FAILED!")