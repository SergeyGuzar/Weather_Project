from modules.app import app 
class Size():
    def __init__(self):
        primary_screen = app.primaryScreen()
        screen_size = primary_screen.size()
        self.width_screen = screen_size.width()
        self.height_screen =screen_size.height()
        self.WIDTH_WINDOW = self.width_screen
        self.HEIGHT_WINDOW = self.height_screen
        # cards_procent_width = 26
        # self.cards_width = self.WIDTH_WINDOW * (cards_procent_width / 100)
