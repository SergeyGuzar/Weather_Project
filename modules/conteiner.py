from PyQt6.QtWidgets import QFrame, QScrollArea, QVBoxLayout, QHBoxLayout, QPushButton
from modules.cards import *                                                                                                                                                         
from PyQt6.QtCore import Qt
from modules.image import Image_load
import requests, dotenv, json, os
class Container(QScrollArea):
    def __init__(self, parent_frame: QFrame, object_window, main_layout: QHBoxLayout):
        super().__init__()
        self.frame_scroll = Frame(parent = parent_frame, background = "rgba(0, 0, 0, 0.4)", width = 370, height = 800)  
        main_layout.addWidget(self.frame_scroll)
        



        self.button_on_off = QPushButton(parent = self.frame_scroll)
        self.frame_scroll.layout.addWidget(self.button_on_off,  alignment= Qt.AlignmentFlag.AlignRight)
        self.switch = "light"
        
        self.switch_button = Image_load("another", self.switch, self.button_on_off, 44, 24)
        self.button_on_off.setStyleSheet("background: transparent; border-radius: 2px")
        self.button_on_off.setFixedSize(52,24)
        
        def button_on_of_clicked():
            if self.switch == "light":
                self.switch = "dark"
                self.switch_button_off = Image_load("another", self.switch, self.button_on_off, 44, 24)
            else:
                self.switch = "light"
                self.switch_button = Image_load("another", self.switch, self.button_on_off, 44, 24)
        self.button_on_off.clicked.connect(button_on_of_clicked)
        
        self.setFixedWidth(350)
        self.setWidgetResizable(True)
        self.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        
        self.scroll_content = Frame(self, width = 350)
        self.frame_scroll.layout.addWidget(self)
        self.setStyleSheet("background: transparent")
        


        self.scroll_content.layout.setSpacing(10)
        self.scroll_content.layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        self.setWidget(self.scroll_content)

        
    
        self.city_list = ["Дніпро","Київ", "Львів", "Варшава", "Лондон", "Вашингтон", "Харків", "Чернігів", "Мадрид"]
        self.cards_dict = {}
        

        




    