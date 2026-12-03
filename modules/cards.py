from PyQt6.QtWidgets import QFrame, QScrollArea, QLabel, QVBoxLayout, QHBoxLayout, QPushButton
from PyQt6.QtCore import Qt, QEvent
from PIL import Image
from PIL.ImageQt import ImageQt
from PyQt6.QtGui import QMouseEvent, QPixmap, QImage
import requests, dotenv, json, os
class Cards(QFrame):
    def __init__(self, parent_frame: QFrame, main_layout: QHBoxLayout, scroll ):
        super().__init__(parent_frame)

        # self.frame_weather = QFrame(parent_frame)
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
        

        self.installEventFilter(self)
        

        self.right_part = QFrame(self)
        self.right_part.setStyleSheet("background: transparent")
        self.right_part.setFixedSize(170, 88)
        self.layout.addWidget(self.right_part)
        
        self.right_part_layout = QVBoxLayout(self.right_part)
        self.right_part_layout.setContentsMargins(0, 0, 10, 0)
        self.right_part_layout.setAlignment(Qt.AlignmentFlag.AlignRight)
        


        self.get_data("Dnipro")
        self.data()
        self.characteristics(city = self.city, time = "15:30",
                        weather = self.weather, temperature = self.temperature, min_max_temperature = self.min_max_temperature)
        

        
    def characteristics(self, city, time, weather, temperature, min_max_temperature):
        
        text_city = QLabel(text = city, parent = self.left_part)
        text_city.setStyleSheet("font-size: 24px; font-weight: 500; color: white")
        self.left_part_layout.addWidget(text_city)
        
        text_time = QLabel(text = time, parent = self.left_part )
        text_time.setStyleSheet("font-size: 12px; color: white; font-weight: 500")
        self.left_part_layout.addWidget(text_time)

        text_weather = QLabel(text = weather, parent = self.left_part )
        text_weather.setStyleSheet("font-size: 12px; color: white; font-weight: 500")
        self.left_part_layout.addWidget(text_weather)

        text_temperature = QLabel(text = str(temperature), parent = self.right_part )
        text_temperature.setStyleSheet("font-size: 44px; color: white; font-weight: 500")
        self.right_part_layout.addWidget(text_temperature)
        text_temperature.setAlignment(Qt.AlignmentFlag.AlignRight)
        
        text_min_max_temperature = QLabel(text = f"min: {min_max_temperature[0]}, max: {min_max_temperature[1]}", parent = self.right_part )
        text_min_max_temperature.setStyleSheet("font-size: 12px; color: white; font-weight: 500")
        self.right_part_layout.addWidget(text_min_max_temperature)

    def eventFilter(self, obj, event: QMouseEvent):
        if obj == self:
            if event.type() == QEvent.Type.Enter:
                self.setStyleSheet("background-color: rgba(0, 0, 0, 40); border-radius: 6px")
            elif event.type() == QEvent.Type.Leave:
                self.setStyleSheet("background-color: transparent; border-radius: 6px")
        return super().eventFilter(obj, event)

    def get_data(self, city):
        dotenv.load_dotenv()
        API_KEY = os.getenv("API_KEY")
        self.city = city
        response = requests.get(f"https://api.openweathermap.org/data/2.5/weather?q={self.city}&appid={API_KEY}&units=metric")
        response = response.json()
        self.path = os.path.join(__file__,"..","..","static","weather.json")
        self.path = os.path.abspath(self.path)
        with open(self.path, "w") as file:
            json.dump(response, file, indent=4)
    def data(self):
        with open(self.path, "r") as file:
            data = json.load(file)
            self.weather = data["weather"][0]["description"]
            self.temperature = int(data["main"]["temp"])
            self.min_max_temperature = int(data["main"]["temp_min"]), int(data["main"]["temp_max"])