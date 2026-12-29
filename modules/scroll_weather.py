from PyQt6.QtWidgets import QLabel, QVBoxLayout, QHBoxLayout, QScrollArea, QFrame
from modules.API import APIRequest
from modules.frames import Frame
from PyQt6.QtGui import QFont, QFontMetrics
from modules.image import Image_load
from PyQt6.QtCore import Qt
from datetime import datetime
from PyQt6.QtCore import QTimer
import os, json



class SCrollInfo(QScrollArea):
    def __init__(self, parents: QFrame):
        super().__init__()

        self.menu_scroll = Frame(parent = parents, background = "rgba(0, 0, 0, 0.2)", width = 788, height = 156, borderradius = 10)
        parents.layout.addWidget(self.menu_scroll)

        self.weather_now = Frame(parent = self.menu_scroll, width = 756, height = 40)
        self.menu_scroll.layout.addWidget(self.weather_now)
        
        self.text_weather_now = QLabel(text = "--" , parent = self.weather_now)
        self.text_weather_now.setFixedHeight(19)
        self.text_weather_now.setStyleSheet("font-family: Rodoto; font-weight: 500; font-size: 16px; background-color: transparent; color: white")
        self.weather_now.layout.addWidget(self.text_weather_now)

        self.line = QFrame(self.weather_now)
        self.line.setFixedSize(756,1)
        self.line.setStyleSheet("background-color: rgba(255, 255, 255, 0.2)")
        self.weather_now.layout.addWidget(self.line)
        
        self.scroll_frame = Frame(parent = self.menu_scroll, width= 756,  height=82, layout_class = QHBoxLayout)
        self.menu_scroll.layout.addWidget(self.scroll_frame)
        self.setWidgetResizable(True)
        self.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        # self.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.setFixedHeight(82)
        self.scroll_frame.layout.addWidget(self)


    def update_text(self):
        self.path = os.path.join(__file__,"..","..","static","weather_info.json")
        self.path = os.path.abspath(self.path)
        with open(self.path, "r") as file:
            self._data_ = json.load(file)
            self.type_wether = self._data_["weather"][0]["description"].capitalize()
        self.text_weather_now.setText(f"{self.type_wether} погода до кінця дня")

