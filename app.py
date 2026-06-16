from flask import Flask, render_template, request
import requests, os

app = Flask(__name__)
API_KEY = os.environ.get("WEATHER_API_KEY")

@app.route("/", methods=["GET", "POST"])
def index():
    weather_data = None
    forecast_data = None
    city = None
    if request.method == "POST":
        city = request.form["city"]

        # Current weather
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
        response = requests.get(url)
        if response.status_code == 200:
            weather_data = response.json()

        # 5-day forecast
        forecast_url = f"http://api.openweathermap.org/data/2.5/forecast?q={city}&appid={API_KEY}&units=metric"
        forecast_response = requests.get(forecast_url)
        if forecast_response.status_code == 200:
            forecast_data = forecast_response.json()

    return render_template("index.html", weather=weather_data, forecast=forecast_data, city=city)

if __name__ == "__main__":
    app.run(debug=True)
