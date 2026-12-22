
from PIL import Image
from PIL.ImageQt import ImageQt

import requests, dotenv, json, os
# from datetime import datetime, timedelta, timezone
class APIRequest():
    dotenv.load_dotenv()
    def __init__(self, city , file_name: str):
        API_KEY = os.getenv("API_KEY")
        response = requests.get(f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric&lang=UA")
        response = response.json()
        self.path = os.path.join(__file__,"..","..","static",file_name)
        self.path = os.path.abspath(self.path)
        with open(self.path, "w") as file:
            json.dump(response, file, indent=4)
    def data(self):
        with open(self.path, "r") as file:
            self._data_ = json.load(file)
            self.city = self._data_["name"]
            self.weather = self._data_["weather"][0]["description"]
            self.temperature = int(self._data_["main"]["temp"])
            self.min_max_temperature = int(self._data_["main"]["temp_min"]), int(self._data_["main"]["temp_max"])
            self.icon = str(self._data_["weather"][0]["icon"])
            