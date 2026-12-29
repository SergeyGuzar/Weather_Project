from PyQt6.QtWidgets import QLabel, QHBoxLayout, QFrame
# from modules.cards import *                                                                                                                                                         
from PIL import Image
from PIL.ImageQt import ImageQt
from PyQt6.QtGui import  QPixmap, QImage
from PyQt6.QtCore import Qt
import os
from PyQt6.QtSvgWidgets import QSvgWidget


class Image_load(QSvgWidget):
    def __init__(self, folder_name: str, img_name: str, parents: QFrame, width: int = None, height: int = None, create_label: bool = True, layout = QHBoxLayout()):
        super().__init__(parents)
        self.folder_name = folder_name
        # self.path = os.path.join(__file__,"..","..", "images",f"{folder_name}",f"{img_name}.svg")
        # self.path = os.path.abspath(self.path)
        # self.image = QSvgWidget(parents)
        # self.change_image(img_name)
        # self.image.load(self.path)
        path = os.path.join(__file__, "..", "..", "images", f"{self.folder_name}", f"{img_name}.svg")
        self.load(os.path.abspath(path))
        self.show()
        self.layout = layout
        if width != None and height != None:
            self.setFixedSize(width, height)




        
    # def change_image(self, img_name):
        # self.deleteLater()
        # self.layout.addWidget(self.image)
        # self.image = Image.open(self.path)
        # self.qt_image = ImageQt(self.image)
        # self.pixmap = QPixmap(QImage(self.qt_image))
        # # if parents != None:
        # # else: 
        # #     self.label_image = QLabel()
        # if create_label == True:
        #     self.label_image = QLabel(parent = parents)
        #     self.label_image.setPixmap(self.pixmap)
        #     self.label_image.show()
