import requests

def show_iss_infos()-> dict | None:
    """Fetches the current geographical coordinates and timestamp of the ISS"""
    url_position = "http://api.open-notify.org/iss-now.json"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()

        return {
            "latitude": data["iss_position"]["latitude"],
            "longitude": data["iss_position"]["longitude"],
            "timestamp": data["timestamp"]
        }
    except requests.exceptions.RequestException as e:
        print("Error: Unable to retrieve the ISS position {e}")
        return None

def get_iss_occupants():
    """Fetches the list of people currently aboard the ISS"""
    astro_url = "http://api.open-notify.org/astros.json"

    astro_response = requests.get(astro_url)

    if astro_response.status_code == 200:
        astro_data = astro_response.json()

        iss_astronauts = [person["name"] for person in astro_data["people"] if person["craft"] == "ISS"]

        print(f"There are currently {len(iss_astronauts)} occupants aboard the ISS:")
        for name in iss_astronauts:
            print(f" - {name}")
    else:
        print("Error: Unable to retrieve the astronaut list")


def main():
    show_iss_infos()
    get_iss_occupants()

if __name__ == '__main__':
    main()


