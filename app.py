from flask import Flask, render_template, request
import requests

app = Flask(__name__)

API_KEY = "your_api_key_here"  # Get free API key from openweathermap.org
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

def get_weather(city):
    try:
        params = {
            "q": city,
            "appid": API_KEY,
            "units": "metric"
        }
        response = requests.get(BASE_URL, params=params, timeout=5)

        if response.status_code == 404:
            return None, "City not found! Please check the city name and try again."
        elif response.status_code == 401:
            return None, "Invalid API key. Please check your API key."
        elif response.status_code != 200:
            return None, "Something went wrong. Please try again later."

        data = response.json()

        weather = {
            "city":        data["name"],
            "country":     data["sys"]["country"],
            "temperature": round(data["main"]["temp"]),
            "feels_like":  round(data["main"]["feels_like"]),
            "humidity":    data["main"]["humidity"],
            "wind_speed":  data["wind"]["speed"],
            "description": data["weather"][0]["description"].title(),
            "icon":        data["weather"][0]["icon"],
        }
        return weather, None

    except requests.exceptions.ConnectionError:
        return None, "Network error! Please check your internet connection."
    except requests.exceptions.Timeout:
        return None, "Request timed out. Please try again."
    except Exception as e:
        return None, f"An unexpected error occurred: {str(e)}"


@app.route("/", methods=["GET", "POST"])
def index():
    weather = None
    error = None
    city = ""

    if request.method == "POST":
        city = request.form.get("city", "").strip()

        if not city:
            error = "Please enter a city name!"
        else:
            weather, error = get_weather(city)

    return render_template("index.html", weather=weather, error=error, city=city)


if __name__ == "__main__":
    app.run(debug=True)
