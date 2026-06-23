from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
import os
from pathlib import Path
import requests
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

app = FastAPI(title="Weather App", version="1.0.0")

# OpenWeatherMap API configuration
OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")
OPENWEATHER_BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

# Mount static files
static_dir = Path(__file__).parent / "weather_static"
if static_dir.exists():
    app.mount("/static", StaticFiles(directory=str(static_dir)), name="static")

# Serve index.html at root
@app.get("/")
async def root():
    index_path = Path(__file__).parent / "weather_static" / "index.html"
    if index_path.exists():
        return FileResponse(index_path, media_type="text/html")
    return {"message": "Weather API"}

# Pydantic model for weather requests
class WeatherRequest(BaseModel):
    city: str

# Weather data response model
class WeatherResponse(BaseModel):
    city: str
    country: str
    temperature: float
    feels_like: float
    condition: str
    humidity: int
    wind_speed: float
    icon: str
    icon_code: str

# Weather endpoint
@app.post("/api/weather")
async def get_weather(request: WeatherRequest):
    # Validate input
    if not request.city or not request.city.strip():
        raise HTTPException(status_code=400, detail="City name cannot be empty")
    
    if len(request.city) > 100:
        raise HTTPException(status_code=400, detail="City name too long")
    
    if not OPENWEATHER_API_KEY or OPENWEATHER_API_KEY == "your_api_key_here":
        raise HTTPException(
            status_code=500,
            detail="OpenWeatherMap API key not configured. Please set OPENWEATHER_API_KEY in .env file"
        )
    
    try:
        # Call OpenWeatherMap API
        params = {
            "q": request.city,
            "appid": OPENWEATHER_API_KEY,
            "units": "metric"  # Use Celsius
        }
        
        response = requests.get(OPENWEATHER_BASE_URL, params=params, timeout=10)
        
        if response.status_code == 404:
            raise HTTPException(status_code=404, detail=f"City '{request.city}' not found")
        
        if response.status_code == 401:
            raise HTTPException(status_code=500, detail="Invalid OpenWeatherMap API key")
        
        if response.status_code == 429:
            raise HTTPException(status_code=429, detail="API rate limit exceeded. Try again later")
        
        if response.status_code != 200:
            raise HTTPException(status_code=500, detail="Error fetching weather data from OpenWeatherMap")
        
        data = response.json()
        
        # Extract relevant data
        weather_data = WeatherResponse(
            city=data["name"],
            country=data["sys"]["country"],
            temperature=data["main"]["temp"],
            feels_like=data["main"]["feels_like"],
            condition=data["weather"][0]["main"],
            humidity=data["main"]["humidity"],
            wind_speed=data["wind"]["speed"],
            icon=data["weather"][0]["icon"],
            icon_code=data["weather"][0]["main"]
        )
        
        return weather_data
    
    except requests.exceptions.Timeout:
        raise HTTPException(status_code=504, detail="Request timeout. OpenWeatherMap API is taking too long")
    except requests.exceptions.ConnectionError:
        raise HTTPException(status_code=503, detail="Connection error. Unable to reach OpenWeatherMap API")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Unexpected error: {str(e)}")

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)
