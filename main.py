import requests
from datetime import datetime

def show_iss_infos():

    url_position = "http://api.open-notify.org/iss-now.json"

    print("------ International Space Station (ISS) Infos ------")

    position_response = requests.get(url_position)

    if position_response.status_code == 200:
        pos_data = position_response.json()

        latitude = pos_data["iss_position"]["latitude"]
        longitude = pos_data["iss_position"]["longitude"]
        timestamp = pos_data["timestamp"]

        date_time = datetime.fromtimestamp(timestamp).strftime('%Y-%m-%d at %H:%M:%S')

        print(f"ISS Position on {date_time}:")
        print(f" - Latitude  : {latitude}")
        print(f" - Longitude : {longitude}\n")

    else:
        print("Error: Unable to retrieve the ISS position")

def get_iss_occupants():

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


