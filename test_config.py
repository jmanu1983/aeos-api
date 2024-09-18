import requests


def test_config():
    url = "http://localhost:5000/"  # Remplace par l'adresse correcte de ton API
    try:
        response = requests.get(url)
        if response.status_code == 200:
            print("API is up and running.")
        else:
            print(f"Failed to reach API. Status code: {response.status_code}")
    except Exception as e:
        print(f"An error occurred: {e}")


if __name__ == "__main__":
    test_config()
