from PyQt6.QtWidgets import QMainWindow, QFrame, QHBoxLayout, QVBoxLayout
from modules.app import app 
from modules.conteiner import *
from modules.city_info import CityInfo
class MainWindow(QMainWindow):
    def __init__(self,):
        super().__init__()
        self.WIDTH_WINDOW = 1200
        self.HEIGHT_WINDOW = 800
        
        primary_screen = app.primaryScreen()
        screen_size = primary_screen.size()
        width_screen = screen_size.width()
        height_screen =screen_size.height()
        self.setGeometry((width_screen//2)-(self.WIDTH_WINDOW//2),
        (height_screen//2)-(self.HEIGHT_WINDOW//2),
        self.WIDTH_WINDOW,self.HEIGHT_WINDOW)

        self.setWindowTitle("Weather app")
        self.main_frame = QFrame(parent = self)
        self.main_frame.setFixedSize(self.WIDTH_WINDOW, self.HEIGHT_WINDOW)
        

        self.main_frame.setStyleSheet("background: qlineargradient(x1: 0, y1: 1, x2: 1, y2: 0, stop: 0 #87CEFA, stop: 1 #FFDF56)")
        self.main_layout = QHBoxLayout()
        self.main_frame.setLayout(self.main_layout)
        self.main_layout.setContentsMargins(0, 0, 20, 0)
        self.main_layout.setSpacing(20)
        


        
        conteiner = Container(self.main_frame, self, self.main_layout)
        self.city_info = CityInfo(self.main_frame, self.main_layout, conteiner.clicked_city)
        
        # self.frame_orange = QFrame(parent = self.main_frame)
        # self.frame_orange.setStyleSheet("background: orange")
        # self.frame_orange.setFixedSize(795, 733)
        # self.main_layout.addWidget(self.frame_orange)


        # self.orange_layout = QVBoxLayout()
        # self.frame_orange.setLayout(self.orange_layout)

        # self.frame_setings = QFrame(parent = self.frame_orange )  
        # self.frame_setings.setFixedSize(790, 36)
        # self.frame_setings.setStyleSheet("background: red")
        # self.orange_layout.addWidget(self.frame_setings)
        
        # self.frame_menu_1 = QFrame(parent= self.frame_orange)
        # self.frame_menu_1.setFixedSize(790, 303)
        # self.frame_menu_1.setStyleSheet("background: red")
        # self.orange_layout.addWidget(self.frame_menu_1)
        
        # self.frame_menu_2 = QFrame(parent= self.frame_orange)
        # self.frame_menu_2.setFixedSize(790, 364)
        # self.frame_menu_2.setStyleSheet("background: red")
        # self.orange_layout.addWidget(self.frame_menu_2)




main_window = MainWindow()


#FAAB9B - орандж
#566373 - серый
#252526 - черн
#0B0F3B - темно синьий
#E3CE46 - желт