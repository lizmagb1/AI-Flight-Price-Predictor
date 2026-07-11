from app.schemas.flight import FlightSearch


def search_flights(search: FlightSearch):
    return {
        "message": "Flight search received successfully!",
        "search": search
    }