from pydantic import BaseModel

class FlightSearch(BaseModel):

    origin: str

    destination: str

    departure_date: str

    passengers: int