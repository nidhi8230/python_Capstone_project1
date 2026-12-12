import requests

def get_api_data():
    try:
        url = "https://worldtimeapi.org/api/timezone/Asia/Kolkata"

        response = requests.get(url, timeout=10)
        response.raise_for_status()

        data = response.json()

        print("\nCurrent Time Information")
        print("Timezone:", data["timezone"])
        print("Date and Time:", data["datetime"])

    except requests.RequestException:
        print("Unable to connect to API. Check your internet.")

    except (KeyError, ValueError):
        print("Invalid API information received.")
