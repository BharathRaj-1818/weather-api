from fastapi import FastAPI

app = FastAPI(title="Simple Weather API")

# Fake weather database
weather_data = {
    "hyderabad": {"temperature": 32, "humidity": 45, "condition": "Sunny"},
    "delhi": {"temperature": 28, "humidity": 50, "condition": "Cloudy"},
    "mumbai": {"temperature": 30, "humidity": 70, "condition": "Rainy"},
    "chennai": {"temperature": 33, "humidity": 60, "condition": "Sunny"},
    "kolkata": {"temperature": 29, "humidity": 65, "condition": "Thunderstorms"}
}

@app.get("/")
def home():
    return {"message": "Welcome to Simple Weather API"}

@app.get("/weather/{city}")
def get_weather(city: str):
    city = city.lower()
    if city not in weather_data:
        return {"error": "City not found. Try Hyderabad, Delhi, Mumbai, Chennai, Kolkata."}
    return {
        "city": city.capitalize(),
        "data": weather_data[city]
    }
