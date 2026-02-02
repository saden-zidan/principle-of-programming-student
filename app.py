class App:
    def __init__(self):
        from manager import Manager
        from menus import Menu

        self.manager = Manager()
        self.menu = Menu(self.manager)

    def run(self):
        self.menu.show_main_menu()

    @classmethod
    def start(cls):
        app = cls()
        app.run()