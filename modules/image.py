from PyQt6.QtWidgets import QLabel
# from modules.cards import *                                                                                                                                                         
from PIL import Image
from PIL.ImageQt import ImageQt
from PyQt6.QtGui import  QPixmap, QImage
import os

class Image_load():
    def __init__(self, folder_name, img_name, parents, width, height, create_label = True):
        self.path = os.path.join(__file__,"..","..", "images",f"{folder_name}",f"{img_name}.png")
        self.path = os.path.abspath(self.path)
        self.image = Image.open(self.path)
        self.qt_image = ImageQt(self.image)
        self.pixmap = QPixmap(QImage(self.qt_image))
        # if parents != None:
        # else: 
        #     self.label_image = QLabel()
        self.pixmap = self.pixmap.scaled(width, height)
        if create_label == True:
            self.label_image = QLabel(parent = parents)
            self.label_image.setPixmap(self.pixmap)
            self.label_image.show()
