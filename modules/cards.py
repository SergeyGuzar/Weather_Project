from PyQt6.QtWidgets import QFrame, QLabel, QVBoxLayout, QHBoxLayout
from PyQt6.QtCore import Qt, QEvent
from PyQt6.QtGui import QMouseEvent
import datetime
from datetime import datetime, timedelta, timezone
from modules.API import APIRequest
from modules.city_info import CityInfo
from modules.frames import Frame
from modules.image import Image_load
from PyQt6.QtCore import QTimer

class Cards(QFrame):
    def __init__(self, name_city, parent_frame: QFrame, main_layout: QVBoxLayout, scroll, cards_dict: dict, main_frame, update_label, picture_parent):
        super().__init__(parent_frame)

        self.update_label = update_label
        self.picture_parent = picture_parent
        
        self.main_frame = main_frame
        self.main_layout = main_layout
        self.setStyleSheet("background: transparent; border-radius: 6px; ")
        self.setFixedSize(330, 98)
        main_layout.addWidget(self)
        
        # self.cards_frame = Frame(self.main_frame)
        # self.setStyleSheet("background: transparent; border-radius: 6px")
        # self.setFixedSize(330, 98)

        self.layout = QHBoxLayout(self)
        self.layout.setContentsMargins(0, 5, 10, 5)

        # self.frame = Frame(self, background = "transparent", width = 330, height = 95, layout_class = QHBoxLayout)
        # self.layout.addWidget(self.frame)

        self.line = Frame(self)
        self.line.setFixedSize(330,1)
        self.line.setStyleSheet("background-color: rgba(255, 255, 255, 0.2)")
        main_layout.addWidget(self.line)
        

        # self.layout.setContentsMargins(0, 5, 10, 5)

        
        self.left_part = Frame(parent = self, width = 180, height= 88)
        self.layout.addWidget(self.left_part)
        self.left_part.layout.setAlignment(Qt.AlignmentFlag.AlignLeft)
        

        self.cards_dict = cards_dict
        self.CITY = name_city
        cards_dict[self.CITY] = self
        self.clicked = False
        

        self.right_part = Frame(parent = self,  width = 150, height= 88)
        self.layout.addWidget(self.right_part)
        self.right_part.layout.setContentsMargins(0, 0, 10, 0)
        self.right_part.layout.setAlignment(Qt.AlignmentFlag.AlignRight)


        
        

        self.request = APIRequest(name_city, "weather.json")
        self.request.data()
        self.installEventFilter(self)
        self.TIME()
        self.characteristics(city = name_city, time = str(self.city_time),
                        weather = self.request.weather, temperature = self.request.temperature, min_max_temperature = self.request.min_max_temperature)




        self.timer = QTimer()
        self.timer.timeout.connect(self.update_time)
        self.timer.start(1000)
        self.update_time()

    def update_time(self):
        now = datetime.now(self.city_time_zone)
        self.current_time = now.strftime("%H:%M")
        self.text_time.setText(self.current_time)



    def TIME (self):
        self.timezone_offset = self.request._data_["timezone"]
        # 3. Створюємо об'єкт часового поясу міста
        self.city_time_zone = timezone(timedelta(seconds=self.timezone_offset))
        # 4. Отримуємо поточний час із врахуванням цього поясу
        self.city_time = datetime.now(self.city_time_zone).strftime("%H:%M")
        
    


    def characteristics(self, city, time, weather, temperature, min_max_temperature):
        self.text_city = QLabel(text = city, parent = self.left_part)
        self.text_city.setFixedHeight(28)
        self.text_city.setStyleSheet("font-family: Robot; font-size: 24px; font-weight: 500; color: white")
        self.left_part.layout.addWidget(self.text_city)
    
        
        self.text_time = QLabel(text = time, parent = self.left_part )
        self.text_time.setStyleSheet("font-family: Robot; font-size: 12px; color: white; font-weight: 500")
        self.left_part.layout.addWidget(self.text_time)

        text_weather = QLabel(text = weather, parent = self.left_part )
        text_weather.setStyleSheet("font-family: Robot; font-size: 12px; color: white; font-weight: 500")
        self.left_part.layout.addWidget(text_weather)

        text_temperature = QLabel(text = str(temperature), parent = self.right_part )
        # text_temperature.setFixedHeight(52)
        text_temperature.setStyleSheet("font-family: Robot; font-size: 44px; color: white; font-weight: 500")
        self.right_part.layout.addWidget(text_temperature)
        text_temperature.setAlignment(Qt.AlignmentFlag.AlignRight)
        
        text_min_max_temperature = QLabel(text = f"Макс.: {min_max_temperature[1]}, Мін.: {min_max_temperature[0]}", parent = self.right_part )
        text_min_max_temperature.setStyleSheet("font-family: Robot; font-size: 12px; color: white; font-weight: 500")
        self.right_part.layout.addWidget(text_min_max_temperature)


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
                self.update_label(self.CITY)
                # self.change_city_size(self.CITY)
                
            elif event.type() == QEvent.Type.Enter and self.clicked == False:
                self.setStyleSheet("background-color: rgba(0, 0, 0, 0.2); border-radius: 6px")
            elif event.type() == QEvent.Type.Leave and self.clicked == False:
                self.setStyleSheet("background-color: transparent; border-radius: 6px")
        return super().eventFilter(obj, event)
    

            