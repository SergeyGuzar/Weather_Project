from PyQt6.QtWidgets import QMainWindow, QFrame, QHBoxLayout, QVBoxLayout
from modules.app import app 
from modules.conteiner import Container
from modules.city_info import CityInfo
from modules.cards import Cards
from modules.frames import Frame

from modules.sizes import *
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        
        primary_screen = app.primaryScreen()
        screen_size = primary_screen.size()
        width_screen = screen_size.width()
        height_screen = screen_size.height()
        self.WIDTH_WINDOW = 1200
        self.HEIGHT_WINDOW = 800
        self.setGeometry((width_screen//2)-(self.WIDTH_WINDOW//2),
        (height_screen//2)-(self.HEIGHT_WINDOW//2),
        self.WIDTH_WINDOW,self.HEIGHT_WINDOW)

        self.setWindowTitle("Weather app")
        self.main_frame = Frame(parent = self, background = "qlineargradient(x1: 0, y1: 1, x2: 1, y2: 0, stop: 0 #87CEFA, stop: 1 #FFDF56)", width = self.WIDTH_WINDOW, height = self.HEIGHT_WINDOW, layout_class = QHBoxLayout)
        self.main_frame.setFixedSize(self.WIDTH_WINDOW, self.HEIGHT_WINDOW)
        self.main_frame.layout.setContentsMargins(0, 0, 20, 0)
        self.main_frame.layout.setSpacing(20)
        



        
        conteiner = Container(self.main_frame, self, self.main_frame.layout)
        city_info = CityInfo(self.main_frame, self.main_frame.layout)
        
        for city in conteiner.city_list:
            self.card = Cards(city, conteiner.scroll_content,
                            conteiner.scroll_content.layout,
                            conteiner,
                            conteiner.cards_dict,
                            self.main_frame,
                            city_info.create_menu_info, 
                            city_info.label_img                            )
        


main_window = MainWindow()


#FAAB9B - орандж
#566373 - серый
#252526 - черн
#0B0F3B - темно синьий
#E3CE46 - желт