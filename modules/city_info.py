from PyQt6.QtWidgets import QFrame, QLabel, QVBoxLayout, QHBoxLayout
from modules.API import APIRequest
# from modules.window import main_window
from modules.frames import Frame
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
        
        
        self.menu_data = Frame(parent = self.frame_all_info, background = "rgba(0, 0, 0, 0.2)", borderradius = 15 ,width= 390, height= 303)
        self.frame_all_info.layout.addWidget(self.menu_data)

        # self.info_menu()
        # self.data_menu() 

    # def info_menu(self):
        # self.menu_data_layout = QVBoxLayout()
        # self.menu_data.setLayout(self.menu_data_layout)

        # self.lable_info = QLabel("➢ Поточна позиція")
        # self.lable_info.setStyleSheet("color: white; font-size: 16px; font-weight: 500; font-family: Roboto; font-style: Medium")
        # self.menu_data_layout.addWidget(self.lable_info)


        

        

    # def data_menu(self):
        # self.menu_data_layout = QVBoxLayout()
        # self.menu_data.setLayout(self.menu_data_layout)
        # # self.request = APIRequest(self.clicked_city,"weather_info.json")
        # self.lable_info = QLabel("Сьогодні")
        # self.lable_info.setStyleSheet("color: white; font-size: 16px; font-weight: 500; font-family: Roboto; font-style: Medium")