import requests

def show_iss_infos()-> dict | None:
    """Fetches the current geographical coordinates and timestamp of the ISS"""
    url_position = "http://api.open-notify.org/iss-now.json"

    try:
        response = requests.get(url_position, timeout=10)
        response.raise_for_status()
        data = response.json()

        return {
            "latitude": data["iss_position"]["latitude"],
            "longitude": data["iss_position"]["longitude"],
            "timestamp": data["timestamp"]
        }
    except requests.exceptions.RequestException as e:
        print(f"Error: Unable to retrieve the ISS position {e}")
        return None

def get_iss_occupants()-> list | None:
    """Fetches the list of people currently aboard the ISS"""
    astro_url = "http://api.open-notify.org/astros.json"

    try:
        response = requests.get(astro_url, timeout=10)
        response.raise_for_status()
        data = response.json()

        return [ person["name"] for person in data.get("people", []) if person.get("craft") == "ISS"]

    except requests.exceptions.RequestException as e:
        print(f"Failed to fetch astronaut list: {e}")
        return None

def main():
    show_iss_infos()
    get_iss_occupants()

if __name__ == '__main__':
    main()


