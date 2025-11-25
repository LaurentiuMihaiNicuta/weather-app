from tkinter import *
from weather_api import WeatherApi
# weather ui py

class WeatherUI:

    def __init__(self):
        self.window = Tk()
        self.window.title("Weather Motor")
        self.window.config(pady=20,padx=20)
        self.window.geometry('350x550')
        self.window.grid_columnconfigure(0, weight=1)

        self.title_label = Label(text="Weather & Air Quality Monitor")
        self.title_label.grid(row=0,column=0,columnspan=2)

        self.city_entry = Entry()
        self.city_entry.insert(0,'Enter a city name',)
        self.city_entry.grid(row=1,column=0,sticky='w')


        self.search_button = Button(text="Search...",command=self.render_weather)
        self.search_button.grid(row=1,column=1)

        self.temperature_label = Label(text="Temperature: No Data")
        self.temperature_label.grid(row=2, column=0,sticky='w')

        self.condition_label = Label(text="Condition: No Data")
        self.condition_label.grid(row=3, column=0, sticky='w')

        self.humidity_label = Label(text="Humidity: No Data")
        self.humidity_label.grid(row=4, column=0, sticky='w')

        self.wind_label = Label(text="Wind: No Data")
        self.wind_label.grid(row=5, column=0, sticky='w')

        self.window.mainloop()




    def render_weather(self):
        weather = WeatherApi(self.city_entry.get())
        data = weather.get_data()
        self.temperature_label.config(text=f'Temperature is : {data["temperature"]}')
        self.condition_label.config(text=f'Conditions is {data["conditions"]}')
        self.humidity_label.config(text=f'Humidity is {data["humidity"]}')
        self.wind_label.config(text=f'Wind speed is {data["wind_speed"]}')


