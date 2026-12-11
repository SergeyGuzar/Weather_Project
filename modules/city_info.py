from PyQt6.QtWidgets import QFrame, QLabel, QVBoxLayout, QHBoxLayout
from modules.API import APIRequest
# from modules.window import main_window
class CityInfo():
    def __init__(self, main_frame, main_layout, clicked_city):
        self.frame_orange = QFrame(parent = main_frame)
        self.frame_orange.setStyleSheet("background: transparent")
        self.frame_orange.setFixedSize(795, 733)
        main_layout.addWidget(self.frame_orange)

        self.clicked_city = clicked_city
        self.orange_layout = QVBoxLayout()
        self.frame_orange.setLayout(self.orange_layout)
        self.orange_layout.setContentsMargins(0,0,0,0)
        self.orange_layout.setSpacing(10)

        self.frame_setings = QFrame(parent = self.frame_orange )  
        self.frame_setings.setFixedSize(790, 36)
        self.frame_setings.setStyleSheet("background: red")
        self.orange_layout.addWidget(self.frame_setings)
        
        self.frame_all_info = QFrame(parent= self.frame_orange)
        self.frame_all_info.setFixedSize(790, 303)
        self.frame_all_info.setStyleSheet("background: transparent")
        self.orange_layout.addWidget(self.frame_all_info)
        
        self.frame_menu_2 = QFrame(parent= self.frame_orange)
        self.frame_menu_2.setFixedSize(790, 364)
        self.frame_menu_2.setStyleSheet("background: red")
        self.orange_layout.addWidget(self.frame_menu_2)


        self.layout_all_info = QHBoxLayout(self.frame_all_info)
        self.layout_all_info.setContentsMargins(0,0,0,0)
        self.layout_all_info.setSpacing(10)
        

        self.menu_info = QFrame(parent = self.frame_all_info)
        self.menu_info.setFixedSize(390,303)
        self.menu_info.setStyleSheet("background-color:rgba(0, 0, 0, 0.2); border-radius: 15px; margin-right: 10")
        self.layout_all_info.addWidget(self.menu_info)
        
        
        self.menu_data = QFrame(parent = self.frame_all_info)
        self.menu_data.setFixedSize(390,303)
        self.menu_data.setStyleSheet("background-color:rgba(0, 0, 0, 0.2); border-radius: 15px ")
        self.layout_all_info.addWidget(self.menu_data)

        self.info_menu()
        self.data_menu()        
    def info_menu(self):
        self.menu_data_layout = QVBoxLayout()
        self.menu_data.setLayout(self.menu_data_layout)

        self.lable_info = QLabel("➢ Поточна позиція")
        self.lable_info.setStyleSheet("color: white; font-size: 16px; font-weight: 500; font-family: Roboto; font-style: Medium")
        self.menu_data_layout.addWidget(self.lable_info)

        self.request_info_city = APIRequest(self.clicked_city, "weather_info.json")
        
        # self.request = APIRequest()
        

    def data_menu(self):
        self.menu_data_layout = QVBoxLayout()
        self.menu_data.setLayout(self.menu_data_layout)
        # self.request = APIRequest(self.clicked_city,"weather_info.json")
        self.lable_info = QLabel("Сьогодні")
        self.lable_info.setStyleSheet("color: white; font-size: 16px; font-weight: 500; font-family: Roboto; font-style: Medium")