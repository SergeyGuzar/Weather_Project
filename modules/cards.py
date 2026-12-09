from PyQt6.QtWidgets import QFrame, QScrollArea, QLabel, QVBoxLayout, QHBoxLayout, QPushButton
from PyQt6.QtCore import Qt, QEvent, QTimer
from PIL import Image
from PIL.ImageQt import ImageQt
from PyQt6.QtGui import QMouseEvent, QPixmap, QImage
import requests, dotenv, json, os, datetime
from datetime import datetime, timedelta, timezone
class Cards(QFrame):
    def __init__(self, name_city, parent_frame: QFrame, main_layout: QHBoxLayout, scroll, cards_dict: dict):
        super().__init__(parent_frame)


        self.setStyleSheet("background: transparent; border-radius: 6px")
        self.setFixedSize(330, 98)
        main_layout.addWidget(self)
        

        self.layout = QHBoxLayout(self)
        self.layout.setContentsMargins(0, 5, 10, 5)
    
        
        self.left_part = QFrame(self)
        self.left_part.setStyleSheet("background: transparent")
        self.left_part.setFixedSize(160, 88)
        self.layout.addWidget(self.left_part)
        self.left_part_layout = QVBoxLayout(self.left_part)
        self.left_part_layout.setAlignment(Qt.AlignmentFlag.AlignLeft)
        

        self.cards_dict = cards_dict
        self.CITY = name_city
        cards_dict[self.CITY] = self
        self.clicked = False
        self.installEventFilter(self)
        

        self.right_part = QFrame(self)
        self.right_part.setStyleSheet("background: transparent")
        self.right_part.setFixedSize(170, 88)
        self.layout.addWidget(self.right_part)
        
        self.right_part_layout = QVBoxLayout(self.right_part)
        self.right_part_layout.setContentsMargins(0, 0, 10, 0)
        self.right_part_layout.setAlignment(Qt.AlignmentFlag.AlignRight)

        
        self.name_city = name_city


        
        
        self.get_data(self.name_city)
        self.data()

        

        # self.time = datetime.now().strftime("%H:%M")
        self.TIME()
        self.characteristics(city = self.name_city, time = str(self.city_time) ,
                        weather = self.weather, temperature = self.temperature, min_max_temperature = self.min_max_temperature)

        # self.timer = QTimer()
        # self.timer.timeout.connect(self.TIME)
        # self.timer.start(60000)
        # self.text_time.setText(self.city_time)
        
    def TIME (self):
        self.timezone_offset = self._data_["timezone"]
        # 3. Створюємо об'єкт часового поясу міста
        self.city_tz = timezone(timedelta(seconds=self.timezone_offset))
        # 4. Отримуємо поточний час із врахуванням цього поясу
        self.city_time = datetime.now(self.city_tz).strftime("%H:%M")
        
    


    def characteristics(self, city, time, weather, temperature, min_max_temperature):
        text_city = QLabel(text = city, parent = self.left_part)
        text_city.setStyleSheet("font-family: Robot; font-size: 24px; font-weight: 500; color: white")
        self.left_part_layout.addWidget(text_city)
        
        self.text_time = QLabel(text = time, parent = self.left_part )
        self.text_time.setStyleSheet("font-family: Robot; font-size: 12px; color: white; font-weight: 500")
        self.left_part_layout.addWidget(self.text_time)

        text_weather = QLabel(text = weather, parent = self.left_part )
        text_weather.setStyleSheet("font-family: Robot; font-size: 12px; color: white; font-weight: 500")
        self.left_part_layout.addWidget(text_weather)

        text_temperature = QLabel(text = str(temperature), parent = self.right_part )
        text_temperature.setStyleSheet("font-family: Robot; font-size: 44px; color: white; font-weight: 500")
        self.right_part_layout.addWidget(text_temperature)
        text_temperature.setAlignment(Qt.AlignmentFlag.AlignRight)
        
        text_min_max_temperature = QLabel(text = f"Макс.: {min_max_temperature[1]}, Мін.: {min_max_temperature[0]}", parent = self.right_part )
        text_min_max_temperature.setStyleSheet("font-family: Robot; font-size: 12px; color: white; font-weight: 500")
        self.right_part_layout.addWidget(text_min_max_temperature)

    def eventFilter(self, obj, event: QMouseEvent):
        if obj == self:
            if event.type() == QEvent.Type.MouseButtonRelease and event.button() == Qt.MouseButton.LeftButton:
                for card in self.cards_dict.values():
                    card.setStyleSheet("background-color: transparent; border-radius: 6px")
                    card.clicked = False
                self.setStyleSheet("background-color: rgba(0, 0, 0, 40); border-radius: 6px")
                self.clicked = True
            elif event.type() == QEvent.Type.Enter and self.clicked == False:
                self.setStyleSheet("background-color: rgba(0, 0, 0, 40); border-radius: 6px")
            elif event.type() == QEvent.Type.Leave and self.clicked == False:
                self.setStyleSheet("background-color: transparent; border-radius: 6px")
        return super().eventFilter(obj, event)
    
    def get_data(self, city):
        dotenv.load_dotenv()
        API_KEY = os.getenv("API_KEY")
        city = self.name_city
        response = requests.get(f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric&lang=UA")
        response = response.json()
        self.path = os.path.join(__file__,"..","..","static","weather.json")
        self.path = os.path.abspath(self.path)
        with open(self.path, "w") as file:
            json.dump(response, file, indent=4)
    def data(self):
        with open(self.path, "r") as file:
            self._data_ = json.load(file)
            self.weather = self._data_["weather"][0]["description"]
            self.temperature = int(self._data_["main"]["temp"])
            self.min_max_temperature = int(self._data_["main"]["temp_min"]), int(self._data_["main"]["temp_max"])
                # 2. Дістаємо зміщення часового поясу (у секундах)

    # def update_time(self):
    #     self.time = datetime.now().strftime("%H:%M")
    #     self.text_time.setText(self.time)
        
            