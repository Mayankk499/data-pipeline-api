import requests
import json

def fetch_data():
    url = "https://jsonplaceholder.typicode.com/posts"
    response = requests.get(url)
    data = response.json()

    # Save raw data
    with open("data/raw_data.json", "w") as f:
        json.dump(data, f, indent=4)

    return data