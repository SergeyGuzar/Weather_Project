from PyQt6.QtWidgets import QFrame, QLabel, QVBoxLayout, QHBoxLayout
from modules.API import APIRequest
from modules.frames import Frame
from PyQt6.QtGui import QFont, QFontMetrics
from modules.image import Image_load
from PyQt6.QtCore import Qt
from datetime import datetime
from PyQt6.QtCore import QTimer
from modules.scroll_weather import SCrollInfo





class CityInfo():
    def __init__(self, main_frame, main_layout):

        self.main_info = Frame(parent = main_frame, width = 795, height = 733)
        main_layout.addWidget(self.main_info)

        self.main_info.layout.setContentsMargins(0,0,0,0)
        self.main_info.layout.setSpacing(10)

        self.frame_setings = Frame(parent = self.main_info, background = "transparent", width = 790, height = 36 )  
        self.main_info.layout.addWidget(self.frame_setings)
        
        self.frame_all_info = Frame(parent= self.main_info, width = 790, height = 303, layout_class = QHBoxLayout)
        self.main_info.layout.addWidget(self.frame_all_info)

        # self.type_weather = "--"
        self.temp_all_day = SCrollInfo(parents = self.main_info)

        self.frame_graph = Frame(parent= self.main_info, background = "red", width = 790, height = 180)
        self.main_info.layout.addWidget(self.frame_graph)
        # self.frame_scroll = Frame(parent= self.main_info, background = "red", width = 790, height = 180)
        # self.main_info.layout.addWidget(self.frame_scroll)



        self.frame_all_info.layout.setContentsMargins(0,0,0,0)
        self.frame_all_info.layout.setSpacing(10)
        

        
    
        self.menu_info = Frame(parent = self.frame_all_info, background = "rgba(0, 0, 0, 0.2)", borderradius = 10, width = 390, height = 303)
        self.frame_all_info.layout.addWidget(self.menu_info)
        # self.menu_info.layout.setSpacing(10)
        # self.menu_info.layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.menu_info.layout.setContentsMargins(10,10,10,10)

        self.menu_info_top = Frame(parent = self.menu_info, width = 358, height = 27)
        

        self.label_position = QLabel(text = "➢ Поточна позиція", parent = self.menu_info_top)
        self.label_position.setFixedSize(152, 19)
        self.label_position.setStyleSheet("color: white; font-weight: 500; font-size: 16px; font-family: Roboto; background-color: transparent")
        self.menu_info.layout.addWidget(self.menu_info_top)
        self.menu_info_top.layout.addWidget(self.label_position)

        self.line = QFrame(self.menu_info)
        self.line.setFixedSize(358,1)
        self.line.setStyleSheet("background-color: rgba(255, 255, 255, 0.2)")
        self.menu_info.layout.addWidget(self.line)

        self.label_city = QLabel(text = "--", parent = self.menu_info)
        self.label_city.setFixedHeight(52)
        self.label_city.setStyleSheet("font-family: Rodoto; font-weight: 500; font-size: 44px; background-color: transparent; color: white")
        self.menu_info.layout.addWidget(self.label_city, alignment = Qt.AlignmentFlag.AlignCenter)
        
        
        self.img_and_degree_frame = Frame(parent= self.menu_info, width = 197, height = 87, layout_class = QHBoxLayout)
        self.menu_info.layout.addWidget(self.img_and_degree_frame, alignment = Qt.AlignmentFlag.AlignCenter)
        self.img_and_degree_frame.layout.setContentsMargins(0,0,0,0)


        self.label_img = QLabel(self.img_and_degree_frame, text = "")
        self.label_img.setStyleSheet(" background-color: transparent")
        self.label_img.setFixedSize(76, 76)
        self.label_img_layout = QHBoxLayout()
        self.label_img.setLayout(self.label_img_layout)
        self.label_img_layout.setAlignment(Qt.AlignmentFlag.AlignLeft)
        self.label_img_layout.setContentsMargins(0,0,0,0)

        self.img_and_degree_frame.layout.addWidget(self.label_img)
        self.label_temperature = QLabel(self.img_and_degree_frame, text = "-")
        self.label_temperature.setFixedSize(113, 87)
        self.label_temperature.setStyleSheet("color: white; font-weight: 500; font-size: 74px; font: Roboto; background-color: transparent")
        self.img_and_degree_frame.layout.addWidget(self.label_temperature)

        

        self.weather_type_label = QLabel(text = "--", parent = self.menu_info)
        self.weather_type_label .setStyleSheet("font: Rodoto; font-weight: 500; font-size: 24px; background-color: transparent; color: white")
        self.weather_type_label.setFixedHeight(28)
        self.menu_info.layout.addWidget(self.weather_type_label, alignment = Qt.AlignmentFlag.AlignCenter)
        
        
        self.label_min_max_temperature = QLabel(text = "--", parent = self.menu_info)
        self.label_min_max_temperature.setStyleSheet("font:Roboto; font-weight: 500; font-size: 16px; color: white; background-color: transparent")
        self.label_min_max_temperature.setFixedHeight(19)
        self.menu_info.layout.addWidget(self.label_min_max_temperature, alignment = Qt.AlignmentFlag.AlignCenter)
        
        
        self.degrees = "°"
        
        self.count = 0

        self.days_uk = (
            "Понеділок",
            "Вівторок",
            "Середа",
            "Четвер",
            "П'ятниця",
            "Субота",
            "Неділя"
        )
        self.create_menu_data()
        

        
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_time)
        self.timer.start(1000)
        self.update_time()

       





    def update_time(self):
        now = datetime.now()
        self.current_time = now.strftime("%H:%M:%S")
        self.circle_time.setText(self.current_time)

    
    
    def create_menu_info(self, name_city):
        self.request_info_city = APIRequest(name_city, "weather_info.json")
        self.request_info_city.data()
        if self.count == 0:
            self.picture = Image_load(folder_name = "pac.1",img_name = self.request_info_city.icon, parents = self.label_img, create_label= False )
            self.count = 1
        else:
            self.picture.deleteLater()
            self.picture = Image_load(folder_name = "pac.1",img_name = self.request_info_city.icon, parents = self.label_img, create_label= False )
        self.label_img_layout.addWidget(self.picture)
        self.label_city.setText(name_city)
        self.label_temperature.setText(f"{self.request_info_city.temperature}{self.degrees}")
        self.weather_type_label.setText(self.request_info_city.weather)
        self.temp_all_day.update_text()
        self.label_min_max_temperature.setText(f"Макс.: {self.request_info_city.min_max_temperature[1]}, Мін.: {self.request_info_city.min_max_temperature[0]}")

        

    def create_menu_data(self):
        self.now = datetime.now()
        self.menu_data = Frame(parent = self.frame_all_info, background = "rgba(0, 0, 0, 0.2)", borderradius = 15 ,width= 390, height= 303)
        self.frame_all_info.layout.addWidget(self.menu_data)
        
        self.lable_info = QLabel("Сьогодні")
        self.lable_info.setStyleSheet("color: white; font-size: 16px; font-weight: 500; font-family: Roboto; font-style: Medium; background-color: transparent")
        self.lable_info.setFixedSize(358,27)
        self.menu_data.layout.addWidget(self.lable_info)

        self.line_date = QFrame(self.menu_info)
        self.line_date.setFixedSize(358,1)
        self.line_date.setStyleSheet("background-color: rgba(255, 255, 255, 0.2)")
        self.menu_data.layout.addWidget(self.line_date)


        
        self.weekday = Frame(parent = self.menu_data, width = 358 , height = 44, layout_class = QHBoxLayout)
        self.menu_data.layout.addWidget(self.weekday)
        
        current_day = self.days_uk[self.now.weekday()]
        self.current_day = QLabel(text = str(current_day))
        self.current_day.setStyleSheet("font-family: Roboto; color:white; font-weight: 500; font-style: Medium; font-size: 24px")
        self.current_day.setFixedSize(119, 28)
        
        self.date = QLabel(text = f"{self.now.day}.{self.now.month}.{self.now.year}")
        self.date.setStyleSheet("font-family: Roboto; color:white; font-weight: 500; font-style: Medium; font-size: 24px")
        self.date.setFixedSize(123, 28)
        
        self.weekday.layout.addWidget(self.current_day, alignment = Qt.AlignmentFlag.AlignLeft)
        self.weekday.layout.addWidget(self.date, alignment = Qt.AlignmentFlag.AlignRight)
        
        self.circle = Frame(parent = self.menu_data, background = "rgba(0,0,0,0.1)", borderradius = 75, width = 150, height = 150)
        self.menu_data.layout.addWidget(self.circle, alignment = Qt.AlignmentFlag.AlignCenter)
        self.circle.layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        self.clock = Image_load(folder_name = "another",img_name = "Ticks",parents = self.circle, width= 150, height = 150)
    
        self.circle_time = QLabel(text = "-" ,parent = self.circle)
        self.circle_time.setFixedSize(74,34)
        self.circle_time.setStyleSheet("font-family: Roboto; color:white; font-weight: 500; font-size: 29px; background-color: transparent")
        self.circle.layout.addWidget(self.circle_time)




