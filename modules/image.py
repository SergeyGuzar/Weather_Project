from PyQt6.QtWidgets import QLabel
# from modules.cards import *                                                                                                                                                         
from PIL import Image
from PIL.ImageQt import ImageQt
from PyQt6.QtGui import  QPixmap, QImage
import os

class Image_load():
    def __init__(self, img_name, parents, width, height):
        self.path = os.path.join(__file__,"..","..", "images",f"{img_name}")
        self.path = os.path.abspath(self.path)
        self.image = Image.open(self.path)
        self.qt_image = ImageQt(self.image)
        self.pixmap = QPixmap(QImage(self.qt_image))
        self.label_image = QLabel(parent = parents)
        self.label_image.setPixmap(self.pixmap)
        self.pixmap.scaled(width, height)   
        self.label_image.show()

