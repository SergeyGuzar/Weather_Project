from PyQt6.QtWidgets import QFrame, QLabel, QVBoxLayout, QHBoxLayout
from PyQt6.QtCore import Qt, QEvent
from PyQt6.QtGui import QMouseEvent
import datetime
from datetime import datetime, timedelta, timezone
from modules.API import APIRequest
from modules.city_info import CityInfo
from modules.frames import Frame


class Cards(QFrame):
    def __init__(self, name_city, parent_frame: QFrame, main_layout: QHBoxLayout, scroll, cards_dict: dict, main_frame):
        super().__init__(parent_frame)

        self.main_frame = main_frame
        self.main_layout = main_layout
        self.setStyleSheet("background: transparent; border-radius: 6px")
        self.setFixedSize(330, 98)
        main_layout.addWidget(self)
        

        self.layout = QHBoxLayout(self)
        self.layout.setContentsMargins(0, 5, 10, 5)
    
        
        self.left_part = Frame(parent = self, width = 160, height= 88)
        self.layout.addWidget(self.left_part)
        self.left_part.layout.setAlignment(Qt.AlignmentFlag.AlignLeft)
        

        self.cards_dict = cards_dict
        self.CITY = name_city
        cards_dict[self.CITY] = self
        self.clicked = False
        

        self.right_part = Frame(parent = self, width = 170, height= 88)
        self.layout.addWidget(self.right_part)
        self.right_part.layout.setContentsMargins(0, 0, 10, 0)
        self.right_part.layout.setAlignment(Qt.AlignmentFlag.AlignRight)


        
        
        

        
        # self.time = datetime.now().strftime("%H:%M")
        self.request = APIRequest(name_city, "weather.json")
        self.request.data()
        self.TIME()
        self.installEventFilter(self)
        self.characteristics(city = name_city, time = str(self.city_time),
                        weather = self.request.weather, temperature = self.request.temperature, min_max_temperature = self.request.min_max_temperature)

        # self.timer = QTimer()
        # self.timer.timeout.connect(self.TIME)
        # self.timer.start(60000)
        # self.text_time.setText(self.city_time)
        # self.city_info = CityInfo(main_frame, main_layout)

    def TIME (self):
        self.timezone_offset = self.request._data_["timezone"]
        # 3. Створюємо об'єкт часового поясу міста
        self.city_tz = timezone(timedelta(seconds=self.timezone_offset))
        # 4. Отримуємо поточний час із врахуванням цього поясу
        self.city_time = datetime.now(self.city_tz).strftime("%H:%M")
        
    


    def characteristics(self, city, time, weather, temperature, min_max_temperature):
        self.text_city = QLabel(text = city, parent = self.left_part)
        self.text_city.setStyleSheet("font-family: Robot; font-size: 24px; font-weight: 500; color: white")
        self.left_part.layout.addWidget(self.text_city)
    
        
        self.text_time = QLabel(text = time, parent = self.left_part )
        self.text_time.setStyleSheet("font-family: Robot; font-size: 12px; color: white; font-weight: 500")
        self.left_part.layout.addWidget(self.text_time)

        text_weather = QLabel(text = weather, parent = self.left_part )
        text_weather.setStyleSheet("font-family: Robot; font-size: 12px; color: white; font-weight: 500")
        self.left_part.layout.addWidget(text_weather)

        text_temperature = QLabel(text = str(temperature), parent = self.right_part )
        text_temperature.setStyleSheet("font-family: Robot; font-size: 44px; color: white; font-weight: 500")
        self.right_part.layout.addWidget(text_temperature)
        text_temperature.setAlignment(Qt.AlignmentFlag.AlignRight)
        
        text_min_max_temperature = QLabel(text = f"Макс.: {min_max_temperature[1]}, Мін.: {min_max_temperature[0]}", parent = self.right_part )
        text_min_max_temperature.setStyleSheet("font-family: Robot; font-size: 12px; color: white; font-weight: 500")
        self.right_part.layout.addWidget(text_min_max_temperature)

    def create_menu_info(self):
            self.request_info_city = APIRequest(self.CITY, "weather_info.json")
            self.menu_info_top = Frame(parent = CityInfo.menu_info, width = 358, height = 27)
            self.label_position = QLabel(text = "➢ Поточна позиція")
            self.label_position.setFixedSize(152, 19)
            self.label_position.setStyleSheet("color: white; font-weight: 500; font-size: 16px; font: Roboto")
            self.menu_info_top.layout.addWidget(self.label_position)

    def eventFilter(self, obj, event: QMouseEvent):
        if obj == self:
            if event.type() == QEvent.Type.MouseButtonRelease and event.button() == Qt.MouseButton.LeftButton:
                for card in self.cards_dict.values():
                    card.setStyleSheet("background-color: transparent; border-radius: 6px")
                    card.text_city.setText(card.CITY)
                    card.clicked = False
                self.setStyleSheet("background-color: rgba(0, 0, 0, 0.2); border-radius: 6px")
                self.text_city.setText(f"➢ {self.CITY}")
                self.clicked = True
                self.create_menu_info()
                # self.request_info_city = APIRequest(self.CITY, "weather_info.json")
                # CityInfo(self.main_frame, self.main_layout).create_menu_info(self.CITY)
                
            elif event.type() == QEvent.Type.Enter and self.clicked == False:
                self.setStyleSheet("background-color: rgba(0, 0, 0, 0.2); border-radius: 6px")
            elif event.type() == QEvent.Type.Leave and self.clicked == False:
                self.setStyleSheet("background-color: transparent; border-radius: 6px")
        return super().eventFilter(obj, event)
    

            