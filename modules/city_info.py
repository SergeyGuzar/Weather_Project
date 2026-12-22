from PyQt6.QtWidgets import QFrame, QLabel, QVBoxLayout, QHBoxLayout
from modules.API import APIRequest
# from modules.window import main_window
from modules.frames import Frame
# from modules.cards import Cards
from PyQt6.QtGui import QPixmap

from PyQt6.QtCore import Qt
class CityInfo():
    def __init__(self, main_frame, main_layout):

        self.frame_orange = Frame(parent = main_frame, width = 795, height = 733)
        main_layout.addWidget(self.frame_orange)

        self.frame_orange.layout.setContentsMargins(0,0,0,0)
        self.frame_orange.layout.setSpacing(10)

        self.frame_setings = Frame(parent = self.frame_orange, background = "red", width = 790, height = 36 )  
        self.frame_orange.layout.addWidget(self.frame_setings)
        
        self.frame_all_info = Frame(parent= self.frame_orange, width = 790, height = 303, layout_class = QHBoxLayout)
        self.frame_orange.layout.addWidget(self.frame_all_info)
    
        self.frame_menu_2 = Frame(parent= self.frame_orange, background = "red", width = 790, height = 364)
        self.frame_orange.layout.addWidget(self.frame_menu_2)


        self.frame_all_info.layout.setContentsMargins(0,0,0,0)
        self.frame_all_info.layout.setSpacing(10)
        

        
    
        self.menu_info = Frame(parent = self.frame_all_info, background = "rgba(0, 0, 0, 0.2)", borderradius = 10, width = 390, height = 303)
        self.frame_all_info.layout.addWidget(self.menu_info)
        self.menu_info.layout.setSpacing(10)
        self.menu_info.layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.menu_info_top = Frame(parent = self.menu_info, width = 358, height = 27)

        self.menu_data = Frame(parent = self.frame_all_info, background = "rgba(0, 0, 0, 0.2)", borderradius = 15 ,width= 390, height= 303)
        self.frame_all_info.layout.addWidget(self.menu_data)

        self.label_position = QLabel(text = "➢ Поточна позиція", parent = self.menu_info_top)
        self.label_position.setFixedSize(152, 19)
        self.label_position.setStyleSheet("color: white; font-weight: 500; font-size: 16px; font: Roboto; background-color: transparent")

        self.label_city = QLabel(text = "оберіть місто!", parent = self.menu_info)
        self.label_city.setFixedSize(145, 52)
        self.label_city.setStyleSheet("font: Rodoto; font-weight: 500; font-size: 44px; background-color: transparent; color: white")
        self.menu_info.layout.addWidget(self.label_city)
        
        self.img_and_degree_frame = Frame(parent= self.menu_info, width = 197, height = 87, layout_class = QHBoxLayout)
        self.menu_info.layout.addWidget(self.img_and_degree_frame)
        self.img_and_degree_frame.layout.setContentsMargins(0,0,0,0)
        self.img_and_degree_frame.layout.setSpacing(10)
        
        self.label_img = QLabel(self.img_and_degree_frame, text = "-")
        self.label_img.setStyleSheet(" background-color: red")
        self.label_img.setFixedSize(113, 87)
        self.img_and_degree_frame.layout.addWidget(self.label_img)
                
        self.label_temperature = QLabel(self.img_and_degree_frame, text = "-")
        self.label_temperature.setFixedSize(113, 87)
        self.label_temperature.setStyleSheet("color: white; font-weight: 500; font-size: 74px; font: Roboto; background-color: green")
        self.img_and_degree_frame.layout.addWidget(self.label_temperature)

        

        
    def create_menu_info(self, name_city, img, temperature):

        self.label_city.setText(name_city)
        self.label_img.setPixmap(img)
        self.label_temperature.setText(temperature)

        
    def create_menu_data(self):
        ...



        

        

    # def data_menu(self):
        # self.menu_data_layout = QVBoxLayout()
        # self.menu_data.setLayout(self.menu_data_layout)
        # # self.request = APIRequest(self.clicked_city,"weather_info.json")
        # self.lable_info = QLabel("Сьогодні")
        # self.lable_info.setStyleSheet("color: white; font-size: 16px; font-weight: 500; font-family: Roboto; font-style: Medium")