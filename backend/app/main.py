from fastapi import FastAPI
from typing import Optional
from app.schemas.flight import FlightSearch
from app.services.flight_service import search_flights

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Welcome to AI Flight Price Predictor"}

#Check the health of application
@app.get("/health")
def health():
    return {"status": "healthy"}

#Get information about a specific airport
@app.get("/airport/{airport_code}")
def get_airport(airport_code: str):
    return {
        "airport": airport_code
    }

#Get information about a specific search
@app.get("/search/{search_id}")
def get_search(search_id: int):
    return {
        "search_id": search_id
    }

#Get information about a specific airline
@app.get("/airline/{airline_name}")
def get_airline(airline_name: str):
    return {
        "airline": airline_name
    }

#Search for flights based on origin, destination, and departure date
@app.get("/search")
def search_flights(
    origin: str,
    destination: str,
    departure_date: str,
    return_date: Optional[str] = None,
    passengers: int = 1,
    cabin: str = "economy",
    nonstop: bool = False,
    airline: Optional[str] = None,
):
    return {
        "origin": origin,
        "destination": destination,
        "departure_date": departure_date,
        "return_date": return_date,
        "passengers": passengers,
        "cabin": cabin,
        "nonstop": nonstop,
        "airline": airline,
    }

#Create a new flight search
@app.post("/search")
def create_search(search: FlightSearch):
    return search_flights(search)