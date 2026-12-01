from PyQt6.QtWidgets import QMainWindow, QFrame, QHBoxLayout, QVBoxLayout
from modules.app import app 
from PyQt6.QtCore import Qt
from modules.conteiner import *

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.WIDTH_WINDOW = 1024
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
        
        # self.background = container.load_img("Min screen.png", self.main_frame, self.WIDTH_WINDOW, self.HEIGHT_WINDOW)
        self.main_frame.setStyleSheet("background: qlineargradient(x1: 0, y1: 0, x2: 1, y2: 1, stop: 0 #FFDF56, stop: 1 #87CEFA)")
        self.main_layout = QHBoxLayout()
        self.main_frame.setLayout(self.main_layout)
        conteiner = Container(self.main_frame, self, self.main_layout)

        
        # self.main_layout.addWidget(self.main_frame)
        # container.characteristics(city = "Dnipro", time = "15:30",
        #         weather = "cold", temperature = "11°", min_max_temperature = "Min.:-5°, Max.:1°")
        
        self.frame_orange = QFrame(parent = self.main_frame)
        self.frame_orange.setStyleSheet("background: transparent")
        self.frame_orange.setFixedSize(700, 800)
        self.main_layout.addWidget(self.frame_orange)


        self.orange_layout = QVBoxLayout()
        self.frame_orange.setLayout(self.orange_layout)

        self.frame_setings = QFrame(parent = self.frame_orange )  
        self.frame_setings.setFixedSize(675, 40)
        self.frame_setings.setStyleSheet("background: transparent")
        self.orange_layout.addWidget(self.frame_setings)
        
        self.frame_menu_1 = QFrame(parent= self.frame_orange)
        self.frame_menu_1.setFixedSize(675, 300)
        self.frame_menu_1.setStyleSheet("background: transparent")
        self.orange_layout.addWidget(self.frame_menu_1)
        
        self.frame_menu_2 = QFrame(parent= self.frame_orange)
        self.frame_menu_2.setFixedSize(675, 350)
        self.frame_menu_2.setStyleSheet("background: transparent")
        self.orange_layout.addWidget(self.frame_menu_2)


main_window = MainWindow()


#FAAB9B - орандж
#566373 - серый
#252526 - черн
#0B0F3B - темно синьий
#E3CE46 - желт