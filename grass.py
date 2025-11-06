from pico2d import *

class Grass:
    def __init__(self):
        self.image = load_image('grass.png')

    def update(self):
        pass

    def draw(self):
        self.image.draw(400, 30)
        self.image.draw(1200, 30)
    def getbb(self):
        return 0, 0, 1600, 60  #바운딩 박스 만들기
    def handle_collision(self, group, other):
        pass