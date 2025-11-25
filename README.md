# Weather & Air Quality Monitor 🌦️

This is my first Python project where I worked with real-world APIs and built a simple GUI using **Tkinter**.  
The app allows you to enter a city name and fetch current weather data such as temperature, wind speed, humidity, and overall conditions.

---

## 🚀 Features
- Live weather data fetched using the Visual Crossing API
- Clean and simple user interface
- Input box for city name + search button
- Displays:
  - Temperature
  - Weather conditions
  - Humidity
  - Wind speed

---

## 🧩 Project Structure & How It Works

| File | Role |
|------|------|
| `main.py` | Starts the application and initializes the UI |
| `weather_ui.py` | Builds the GUI and updates information dynamically |
| `weather_api.py` | Connects to the weather API and processes data |

### 🔍 Workflow
1. You launch the app → The GUI opens.
2. You enter a city name → Click **Search**.
3. `WeatherUI.render_weather()` calls the `WeatherApi` class.
4. `WeatherApi` sends a request to the API and returns formatted JSON data.
5. The UI updates labels to display the current weather.

---

## 🛠️ Tech Stack
- Python 3
- Tkinter
- Requests (for API communication)
- Visual Crossing Weather API

---

## 📦 Installation & Usage

```bash
# Clone the project
git clone https://github.com/your-username/weather-app.git

cd weather-app

# Install required dependencies
pip install requests

# Run the app
python main.py
