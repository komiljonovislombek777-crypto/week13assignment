import requests

def get_satellite_info(satellite_name):
    url = f"http://tle.ivanstanojevic.me/api/tle?search={satellite_name}"

    try:
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()
            if "member" not in data or not data["member"]:
                print("No satellites found.")
                return

            sat = data["member"][0]
            name = sat.get("name", "N/A")

            print("Satellite found:")
            print(f"Name: {name}")

        elif response.status_code == 404:
            print("Error: Satellite not found.")
        else:
            print(f"Server Error: {response.status_code}")

    except requests.exceptions.RequestException:
        print("Error: Could not connect to the internet.")


satellite_name = input("Enter satellite name to search (example STARLINK): ")
get_satellite_info(satellite_name)

