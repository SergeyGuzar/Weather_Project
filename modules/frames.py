from PyQt6.QtWidgets import QMainWindow, QFrame, QHBoxLayout, QVBoxLayout
class Frame(QFrame):
    def __init__(self, parent=None, background: str = "transparent", borderradius: int = None , width: int = None, height: int = None, layout_class = QVBoxLayout, padding: int = None):
        super().__init__(parent)
        if width != None and height != None:
            self.setFixedSize(width, height)
        self.setStyleSheet(f"background-color: {background}; border-radius: {borderradius}px; padding: {padding}px")
        self.layout = layout_class()
        self.setLayout(self.layout)

        
        