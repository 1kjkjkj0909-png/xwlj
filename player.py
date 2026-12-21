import math

import arcade


class Player(arcade.Sprite):
    def __init__(self, texture, x, y):
        super().__init__()
        self.texture = texture
        self.position = x, y
        self.speed = 300
        self.hit_box_algorithm = arcade.hitbox.algo_bounding_box

    def update(self, delta_time, keys):
        move = {"up": 1, "down": -1,
                "right": 1, "left": -1}
        delta_x = 0
        delta_y = 0
        if arcade.key.W in keys:
            delta_y += move["up"]
        if arcade.key.S in keys:
            delta_y += move["down"]
        if arcade.key.D in keys:
            delta_x += move["right"]
        if arcade.key.A in keys:
            delta_x += move["left"]

        lenght = math.hypot()

        if lenght > 0:
            delta_x = delta_x / lenght
            delta_y = delta_y / lenght
        delta_x *= self.speed * delta_time
        delta_y *= self.speed * delta_time
        self.change_x, self.change_y = delta_x, delta_y
