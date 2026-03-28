try:
    import requests
except ModuleNotFoundError:
    print("This API task requires the requests library.")
    print("Install it with: pip install requests")
    raise SystemExit(0)

url = "https://dog.ceo/api/breeds/image/random"

try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    data = response.json()
except requests.RequestException as error:
    print(f"Failed to fetch data from the API: {error}")
    raise SystemExit(0)

print("Data from the public API:")
for key, value in data.items():
    print(f"{key}: {value}")
