import requests

import logging
from datetime import datetime

TIMEOUT = 15
POSITION_URL = "http://api.open-notify.org/iss-now.json"
ASTROS_URL = "http://api.open-notify.org/astros.json"

logger = logging.getLogger(__name__)

def get_iss_position() -> dict | None:
    """Fetches the current geographical coordinates and timestamp of the ISS"""
    try:
        response = requests.get(POSITION_URL, timeout=TIMEOUT)
        response.raise_for_status()
        data = response.json()

        return {
            "latitude": float(data["iss_position"]["latitude"]),
            "longitude": float(data["iss_position"]["longitude"]),
            "timestamp": data["timestamp"],
        }
    except (requests.exceptions.RequestException, KeyError, ValueError) as e:
        logger.exception("Failed to fetch ISS position: %s", e)
        return None

def get_iss_occupants() -> list[str] | None:
    """Fetches the list of people currently aboard the ISS"""
    try:
        response = requests.get(ASTROS_URL, timeout=TIMEOUT)
        response.raise_for_status()
        data = response.json()

        return [
            person["name"]
            for person in data.get("people", [])
            if person.get("craft") == "ISS"
        ]
    except (requests.exceptions.RequestException, KeyError, ValueError) as e:
        logger.exception("Failed to fetch astronaut list: %s", e)
        return None


def show_iss_tracking_info() -> None:
    """Displays the current tracking info of the ISS"""
    position_data = get_iss_position()
    occupants = get_iss_occupants()

    print("---- International Space Station (ISS) Infos ----\n")

    if position_data:
        date_time = datetime.fromtimestamp(position_data["timestamp"]).strftime("%Y-%m-%d at %H:%M:%S")
        print(f"Position on {date_time}:")
        print(f" - Latitude : {position_data['latitude']:.4f}")
        print(f" - Longitude: {position_data['longitude']:.4f}\n")
    else:
        print("The ISS position is currently unavailable\n")

    if occupants is not None:
        print(f"Occupants aboard ({len(occupants)}):")
        for name in occupants:
            print(f" - {name}")
    else:
        print("The astronaut list is currently unavailable")

def main():
    """Main function"""
    logging.basicConfig(level=logging.ERROR, format="%(asctime)s - %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S")

    show_iss_tracking_info()

if __name__ == '__main__':
    main()


