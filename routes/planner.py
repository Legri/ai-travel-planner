from flask import Blueprint, request, jsonify

from services.geocoder import get_coordinates
from services.routing import get_route

planner = Blueprint("planner", __name__)


@planner.route("/api/plan-trip", methods=["POST"])
def plan_trip():

    data = request.get_json()

    city = data["city"]

    hotel_lat = float(data["hotel_lat"])
    hotel_lng = float(data["hotel_lng"])

    # Отримуємо координати міста
    start = get_coordinates(city)

    if start is None:
        return jsonify({
            "status": "error",
            "message": "Місто не знайдено"
        }), 404

    # Будуємо маршрут
    route = get_route(
        start[0],
        start[1],
        hotel_lat,
        hotel_lng
    )

    # Повертаємо результат
    return jsonify({
        "status": "success",
        "start": {
            "lat": start[0],
            "lng": start[1]
        },
        "hotel": {
            "lat": hotel_lat,
            "lng": hotel_lng
        },
        "route": route
    })