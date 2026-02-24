import requests

def fetch_user_data():
    url = "https://jsonplaceholder.typicode.com/users"

    response = requests.get(url)
    data = response.json()

    return [user["username"] for user in data]
