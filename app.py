from flask import Flask, render_template_string, request
import requests

app = Flask(__name__)

# HTML Template (kept inline for simplicity)
TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Weather App</title>
    <style>
        body { font-family: Arial; background: #f8f9fa; text-align: center; margin-top: 50px; }
        form { margin-bottom: 20px; }
        input[type=text] { padding: 8px; width: 200px; }
        input[type=submit] { padding: 8px 15px; background: #007bff; color: white; border: none; cursor: pointer; }
        .result { font-size: 18px; color: #333; margin-top: 20px; }
    </style>
</head>
<body>
    <h2>🌦️ Simple Weather App</h2>
    <form method="POST">
        <input type="text" name="city" placeholder="Enter city name" required>
        <input type="submit" value="Get Weather">
    </form>

    {% if weather %}
        <div class="result">
            <p><strong>City:</strong> {{ weather.city }}</p>
            <p><strong>Temperature:</strong> {{ weather.temp }}°C</p>
            <p><strong>Humidity:</strong> {{ weather.humidity }}%</p>
            <p><strong>Description:</strong> {{ weather.description }}</p>
        </div>
    {% endif %}
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def index():
    weather = None
    if request.method == "POST":
        city = request.form["city"]
        api_key = "5bfc01bd8b3ec1bbfd0c0b8c2fcf4d71"  # Replace with your OpenWeatherMap API key
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
        response = requests.get(url)
        data = response.json()

        if response.status_code == 200:
            weather = {
                "city": data["name"],
                "temp": data["main"]["temp"],
                "humidity": data["main"]["humidity"],
                "description": data["weather"][0]["description"].title(),
            }
        else:
            weather = {"city": city, "temp": "N/A", "humidity": "N/A", "description": "City not found!"}

    return render_template_string(TEMPLATE, weather=weather)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
