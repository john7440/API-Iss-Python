import requests
from datetime import datetime

def get_iss_position()-> dict | None:
    """Fetches the current geographical coordinates and timestamp of the ISS"""
    url_position = "http://api.open-notify.org/iss-now.json"

    try:
        response = requests.get(url_position, timeout=15)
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
    """Main function"""
    position_data = get_iss_position()
    occupants = get_iss_occupants()

    print("---- International Space Station (ISS) Infos ----\n")

    if position_data:
        date_time = datetime.fromtimestamp(position_data["timestamp"]).strftime('%Y-%m-%d at %H:%M:%S')
        print(f"Position on {date_time}:")
        print(f" - Latitude : {position_data['latitude']}")
        print(f" - Longitude: {position_data['longitude']}\n")
    else:
        print("The ISS position is currently unavailable\n")

    if occupants is not None:
        print(f"Occupants aboard ({len(occupants)}):")
        for name in occupants:
            print(f" - {name}")
    else:
        print("The astronaut list is currently unavailable")

if __name__ == '__main__':
    main()


