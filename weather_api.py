import requests
# weather api py

# location = "Bucharest"
# url = f"https://weather.visualcrossing.com/VisualCrossingWebServices/rest/services/timeline/{location}?unitGroup=metric&key={API_KEY}&contentType=json"
#
# response = requests.get(url)
# response.raise_for_status()
#
# weather_data = response.json()
#
#
# data = {
#     "temperature": weather_data["currentConditions"]["temp"],
#     "conditions": weather_data["currentConditions"]["conditions"],
#     "humidity" : weather_data["currentConditions"]["humidity"],
#     "wind_speed" : weather_data["currentConditions"]["windspeed"]
# }

# print(data)

class WeatherApi:
    API_KEY = "C4LSXWGTQ76STGNML4EA89YEU"

    def __init__(self,location):
        self.url = f"https://weather.visualcrossing.com/VisualCrossingWebServices/rest/services/timeline/{location}?unitGroup=metric&key={self.API_KEY}&contentType=json"
        self.response = requests.get(self.url)
        self.response.raise_for_status()
        self.weather_data = self.response.json()

        self.data = {
            "location": location,
            "temperature": self.weather_data["currentConditions"]["temp"],
            "conditions": self.weather_data["currentConditions"]["conditions"],
            "humidity": self.weather_data["currentConditions"]["humidity"],
            "wind_speed": self.weather_data["currentConditions"]["windspeed"]
        }


    def get_data(self):
        return self.data







