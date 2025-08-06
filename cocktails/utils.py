import requests

def api():
    url = "https://www.thecocktaildb.com/api/json/v1/1/search.php?s=margarita"
    response = requests.get(url)
    if response.status_code == 200:
        return response.json()
    else:
        return {"ERROR":"API request failed"}
