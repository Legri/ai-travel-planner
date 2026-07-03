import requests

from config import ORS_API_KEY


def get_route(start_lat, start_lng, end_lat, end_lng):

    url = "https://api.openrouteservice.org/v2/directions/driving-car/geojson"

    headers = {
        "Authorization": ORS_API_KEY,
        "Content-Type": "application/json"
    }

    body = {
        "coordinates": [
            [start_lng, start_lat],
            [end_lng, end_lat]
        ]
    }

    response = requests.post(
        url,
        headers=headers,
        json=body,
        timeout=20
    )

    response.raise_for_status()

    return response.json()