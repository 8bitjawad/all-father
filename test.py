import requests
r = requests.get("http://api.mediastack.com/v1/news", params={
    "access_key": "34a2bc3c89300233c1ab974c821f13aa",
    "countries": "in",
    "limit": 1
})
print(r.json())
