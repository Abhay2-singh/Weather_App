from flask import Flask, render_template, request
import requests
from datetime import datetime

app = Flask(__name__)

API_KEY = "6004b80fabed38dfcd56c981752ea2da"  # Replace with your OpenWeatherMap API key
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

@app.route("/", methods=["GET", "POST"])
def index():
    weather_data = None
    error_message = None
    
    if request.method == "POST":
        city = request.form.get("city")
        if city:
            params = {
                "q": city,
                "appid": "6004b80fabed38dfcd56c981752ea2da",
                "units": "metric"  # Celsius
            }
            try:
                response = requests.get(BASE_URL, params=params)
                data = response.json()
                
                if response.status_code == 200:
                    weather_data = {
                        "city": data["name"],
                        "temperature": data["main"]["temp"],
                        "description": data["weather"][0]["description"].capitalize(),
                        "icon": data["weather"][0]["icon"]
                    }
                else:
                    error_message = data.get("message", "City not found")
            except Exception as e:
                error_message = str(e)
        else:
            error_message = "Please enter a city name."

    return render_template(
        "index.html",
        weather=weather_data,
        error=error_message,
        current_year=datetime.now().year
    )

if __name__ == "__main__":
    app.run(debug=True)
