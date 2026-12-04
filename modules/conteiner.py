from PyQt6.QtWidgets import QFrame, QScrollArea, QLabel, QVBoxLayout, QHBoxLayout, QPushButton
from modules.cards import *                                                                                                                                                         
from PyQt6.QtCore import Qt, QEvent
from PIL import Image
from PIL.ImageQt import ImageQt
from PyQt6.QtGui import QMouseEvent, QPixmap, QImage
import requests, dotenv, json, os, datetime
class Container(QScrollArea):
    def __init__(self, parent_frame: QFrame, object_window, main_layout: QHBoxLayout):
        super().__init__()
        self.frame_scroll = QFrame(parent_frame)  
        self.frame_scroll.setStyleSheet("background-color: rgba(0, 0, 0, 100)")                                                                                                                                                                    
        self.frame_scroll.setFixedSize(370 ,800)
        main_layout.addWidget(self.frame_scroll, alignment= Qt.AlignmentFlag.AlignLeft)


        self.layout_frame_scroll = QVBoxLayout(self.frame_scroll)

        self.button_on_off = QPushButton(parent = self.frame_scroll)
        self.layout_frame_scroll.addWidget(self.button_on_off, alignment= Qt.AlignmentFlag.AlignRight)
        self.switch = "light.png"
        self.load_img(self.switch, self.button_on_off, 44, 24)
        self.button_on_off.setStyleSheet("background: transparent; border-radius: 2px")
        self.button_on_off.setFixedSize(52,24)
        
        def button_on_of_clicked():
            if self.switch == "light.png":
                self.switch = "dark.png"
                self.load_img(self.switch, self.button_on_off, 44, 24)
            else:
                self.switch = "light.png"
                self.load_img(self.switch, self.button_on_off, 44, 24)
        self.button_on_off.clicked.connect(button_on_of_clicked)
        
        self.scroll = QScrollArea(self)
        self.scroll.setFixedSize(350, object_window.HEIGHT_WINDOW)
        self.scroll.setWidgetResizable(True)
        self.scroll.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        
        self.scroll_content = QFrame(self.scroll)
        self.scroll_content.setFixedWidth(350)
        self.layout_frame_scroll.addWidget(self.scroll)
        self.scroll.setStyleSheet("background: transparent ")
        

        self.scroll_content_layout = QVBoxLayout(self.scroll_content)
        self.scroll_content_layout.setSpacing(10)
        self.scroll_content_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        self.scroll.setWidget(self.scroll_content)

        
    
        self.cards_list = []
        self.cards_dict = {}
        first_card = Cards("Дніпро", self.scroll_content, self.scroll_content_layout, self.scroll, self.cards_list, self.cards_dict)
        second_card = Cards("Київ", self.scroll_content, self.scroll_content_layout, self.scroll, self.cards_list, self.cards_dict)
        third_card = Cards("Львів", self.scroll_content, self.scroll_content_layout, self.scroll, self.cards_list, self.cards_dict)
        fourth_card = Cards("Лондон", self.scroll_content, self.scroll_content_layout, self.scroll, self.cards_list, self.cards_dict)
        
    def load_img(self,img_name, parents, width, height):
        self.path = os.path.join(__file__,"..","..", "images",f"{img_name}")
        self.path = os.path.abspath(self.path)
        self.image = Image.open(self.path)
        self.qt_image = ImageQt(self.image)
        self.pixmap = QPixmap(QImage(self.qt_image))
        self.label_image = QLabel(parent = parents)
        self.label_image.setPixmap(self.pixmap)
        self.pixmap.scaled(width, height)   
        self.label_image.show()



    