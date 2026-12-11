from PyQt6.QtWidgets import QFrame, QScrollArea, QVBoxLayout, QHBoxLayout, QPushButton
from modules.cards import *                                                                                                                                                         
from PyQt6.QtCore import Qt
from modules.image import Image_load
import requests, dotenv, json, os
class Container(QScrollArea):
    def __init__(self, parent_frame: QFrame, object_window, main_layout: QHBoxLayout):
        super().__init__()
        self.frame_scroll = QFrame(parent_frame)  
        self.frame_scroll.setStyleSheet("background-color: rgba(0, 0, 0, 0.4)")                                                                                                                                                                    
        self.frame_scroll.setFixedSize(370 ,800)
        main_layout.addWidget(self.frame_scroll)
        


        self.layout_frame_scroll = QVBoxLayout(self.frame_scroll)

        self.button_on_off = QPushButton(parent = self.frame_scroll)
        self.layout_frame_scroll.addWidget(self.button_on_off,  alignment= Qt.AlignmentFlag.AlignRight)
        self.switch = "light.png"
        
        self.switch_button = Image_load(self.switch, self.button_on_off, 44, 24)
        self.button_on_off.setStyleSheet("background: transparent; border-radius: 2px")
        self.button_on_off.setFixedSize(52,24)
        
        def button_on_of_clicked():
            if self.switch == "light.png":
                self.switch = "dark.png"
                self.switch_button_off = Image_load(self.switch, self.button_on_off, 44, 24)
            else:
                self.switch = "light.png"
                self.switch_button = Image_load(self.switch, self.button_on_off, 44, 24)
        self.button_on_off.clicked.connect(button_on_of_clicked)
        
        # self.scroll = QScrollArea(self)
        self.setFixedSize(350, object_window.HEIGHT_WINDOW)
        self.setWidgetResizable(True)
        self.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        
        self.scroll_content = QFrame(self)
        self.scroll_content.setFixedWidth(350)
        self.layout_frame_scroll.addWidget(self)
        self.setStyleSheet("background: transparent")
        

        self.scroll_content_layout = QVBoxLayout(self.scroll_content)
        self.scroll_content_layout.setSpacing(10)
        self.scroll_content_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        self.setWidget(self.scroll_content)

        
    

        self.cards_dict = {}
        self.clicked_city = ""
        first_card = Cards("Дніпро", self.scroll_content, self.scroll_content_layout, self, self.cards_dict, self.clicked_city )
        second_card = Cards("Київ", self.scroll_content, self.scroll_content_layout, self, self.cards_dict, self.clicked_city)
        third_card = Cards("Львів", self.scroll_content, self.scroll_content_layout, self, self.cards_dict, self.clicked_city)
        fourth_card = Cards("Лондон", self.scroll_content, self.scroll_content_layout, self, self.cards_dict, self.clicked_city)

        




    