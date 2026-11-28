from PyQt6.QtWidgets import QFrame, QScrollArea, QLabel, QVBoxLayout, QHBoxLayout, QPushButton
from modules.window import *                                                                                                                                                                                         
from modules.app import app  
from PyQt6.QtCore import Qt
import os
from PIL import Image
from PIL.ImageQt import ImageQt
from PyQt6.QtGui import QPixmap, QImage
class Container():
    def __init__(self, main_window):
        self.frame_scroll = QFrame(main_window.main_frame)  
        self.frame_scroll.setStyleSheet("background-color: #566373")                                                                                                                                                                    
        self.frame_scroll.setFixedSize(300 ,main_window.HEIGHT_WINDOW)
        main_window.main_layout.addWidget(self.frame_scroll)

        self.layout_frame_scroll = QVBoxLayout(self.frame_scroll)

        self.button_on_off = QPushButton(parent = self.frame_scroll)
        self.layout_frame_scroll.addWidget(self.button_on_off, alignment= Qt.AlignmentFlag.AlignRight)
        self.load_img("light.png", self.button_on_off, 44, 24)
        self.button_on_off.setStyleSheet("border-radius: 2px")
        self.button_on_off.setFixedSize(44,24)


        self.scroll = QScrollArea(self.frame_scroll)
        self.scroll.setFixedSize(300, main_window.HEIGHT_WINDOW)
        self.scroll.setWidgetResizable(True)
        self.scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.scroll.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.scroll_content = QFrame(self.scroll)
        self.scroll_content.setFixedWidth(300)
        self.layout_frame_scroll.addWidget(self.scroll)
        

        self.scroll_content_layout = QVBoxLayout(self.scroll_content)
        self.scroll_content_layout.setSpacing(10)
        self.scroll_content_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        self.scroll.setWidget(self.scroll_content)


        

        for i in range(8):
            self.frame_weather = QFrame(self.scroll_content)
            self.frame_weather.setStyleSheet("background-color: #0B0F3B; border-radius: 15px")
            self.frame_weather.setFixedSize(280, 120)
            self.scroll_content_layout.addWidget(self.frame_weather)

            self.frame_weather_layout = QHBoxLayout(self.frame_weather)
        
            
            self.frame_weather_left_part = QFrame(self.frame_weather)
            self.frame_weather_left_part.setStyleSheet("background-color: red")
            self.frame_weather_left_part.setFixedSize(160, 100)
            self.frame_weather_layout.addWidget(self.frame_weather_left_part)
            
            self.frame_weather_left_part_layout = QVBoxLayout(self.frame_weather_left_part)

            self.frame_weather_right_part = QFrame(self.frame_weather)
            self.frame_weather_right_part.setStyleSheet("background-color: red")
            self.frame_weather_right_part.setFixedSize(100, 100)
            self.frame_weather_layout.addWidget(self.frame_weather_right_part)

            self.frame_weather_right_part_layout = QVBoxLayout(self.frame_weather_right_part)
            self.frame_weather_right_part_layout.setAlignment(Qt.AlignmentFlag.AlignRight)

            self.characteristics(city = "Dnipro", time = "15:30",
                            weather = "cold", temperature = "11°", min_max_temperature = "Min.:-5°, Max.:1°")


    def characteristics(self, city, time, weather, temperature, min_max_temperature):
        
        text_city = QLabel(text = city, parent = self.frame_weather_left_part)
        text_city.setStyleSheet("font-size: 20; font-weight: 500; color: white")
        self.frame_weather_left_part_layout.addWidget(text_city)
        
        text_time = QLabel(text = time, parent = self.frame_weather_left_part )
        text_time.setStyleSheet("font-size: 5; color: white; font-weight: 200")
        self.frame_weather_left_part_layout.addWidget(text_time)

        text_weather = QLabel(text = weather, parent = self.frame_weather_left_part )
        text_weather.setStyleSheet("font-size: 10; color: white; font-weight: 250")
        self.frame_weather_left_part_layout.addWidget(text_weather)

        text_temperature = QLabel(text = temperature, parent = self.frame_weather_right_part )
        text_temperature.setStyleSheet("font-size: 20; color: white; font-weight: 500")
        self.frame_weather_right_part_layout.addWidget(text_temperature)

        text_min_max_temperature = QLabel(text = min_max_temperature, parent = self.frame_weather_right_part )
        text_min_max_temperature.setStyleSheet("font-size: 5; color: white; font-weight: 200")
        self.frame_weather_right_part_layout.addWidget(text_min_max_temperature)

    def load_img(self,img_name, parents, width, height):
        self.path = os.path.join(__file__,"..","..", "images",f"{img_name}")
        self.path = os.path.abspath(self.path)
        self.image = Image.open(self.path)
        self.qt_image = ImageQt(self.image)
        self.pixmap = QPixmap(QImage(self.qt_image))
        self.label_image = QLabel(parent = parents)
        self.label_image.setPixmap(self.pixmap)
        self.pixmap.scaled(width, height)