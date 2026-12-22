import math

import arcade
import inventory


class HandItem(arcade.Sprite):
    def __init__(self, cfg):
        super().__init__()
        self.scale = 0.5
        if cfg:
            self.texture = cfg.texture


class Player(arcade.Sprite):
    def __init__(self, texture, x, y):
        super().__init__()
        self.texture = texture
        self.position = x, y
        self.speed = 300
        self.hit_box_algorithm = arcade.hitbox.algo_bounding_box
        self.inventory = inventory.Inventory(9)
        self.inventory.add_items("grow", 20, 1)
        self.selected_item: arcade.Sprite = None
        self.selected_item_cfg = None
        self.selected_slot = 1
        self.hold_item(self.selected_slot)
        self.hold_radius = 20
        self.hold_angle = 0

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
        self.hold_angle += 1
        self.process_item(self.hold_angle)
        self.change_x, self.change_y = delta_x, delta_y

    def hold_item(self, slot):
        cfg = self.inventory.get_cfg_fromslot(slot)
        if slot == -1:
            cfg = None
        if not cfg:
            self.selected_item_cfg = None
        else:
            self.selected_item_cfg = cfg
            self.selected_item = HandItem(cfg)
        self.selected_slot = slot

    def cfg_to_sprite(self, cfg):
        return arcade.Sprite(cfg.texture)

    def process_item(self, angle):
        if self.selected_item:
            self.selected_item.center_x = self.center_x + self.hold_radius * math.cos(math.radians(angle))
            self.selected_item.center_y = self.center_y + self.hold_radius * math.sin(math.radians(angle))
