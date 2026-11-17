from PyQt6.QtWidgets import QMainWindow, QFrame, QHBoxLayout, QVBoxLayout
from modules.app import app 
from PyQt6.QtCore import Qt


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.WIDTH_WINDOW = 1024
        self.HEIGHT_WINDOW = 800
        
        
        #Karkade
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
        self.main_frame.setStyleSheet("background-color: #566373")
        
        self.main_layout = QHBoxLayout()
        self.main_frame.setLayout(self.main_layout)
        self.main_layout.addWidget(self.main_frame)

        self.frame_scroll = QFrame(self.main_frame)
        self.frame_scroll.setStyleSheet("background-color: #566373")
        self.frame_scroll.setFixedSize(300 ,self.HEIGHT_WINDOW)
        self.main_layout.addWidget(self.frame_scroll)


        self.frame_orange = QFrame(parent = self.main_frame)
        self.frame_orange.setStyleSheet("background-color: #FAAB9B")
        self.frame_orange.setFixedSize(700, 800)
        self.main_layout.addWidget(self.frame_orange)


        #Karkad3e
        self.orange_layout = QVBoxLayout()
        self.frame_orange.setLayout(self.orange_layout)

        self.frame_setings = QFrame(parent = self.frame_orange )  
        self.frame_setings.setFixedSize(675, 40)
        self.frame_setings.setStyleSheet("background-color: #252526")
        self.orange_layout.addWidget(self.frame_setings)
        
        self.frame_menu_1 = QFrame(parent= self.frame_orange)
        self.frame_menu_1.setFixedSize(675, 300)
        self.frame_menu_1.setStyleSheet("background-color: #252526")
        self.orange_layout.addWidget(self.frame_menu_1)
        
        self.frame_menu_2 = QFrame(parent= self.frame_orange)
        self.frame_menu_2.setFixedSize(675, 350)
        self.frame_menu_2.setStyleSheet("background-color: #252526")
        self.orange_layout.addWidget(self.frame_menu_2)

main_window = MainWindow()