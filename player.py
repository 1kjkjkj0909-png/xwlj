import math

import arcade
import inventory


class HandItem(arcade.Sprite):
    def __init__(self, cfg):
        super().__init__()
        self.cfg = cfg
        self.scale_x = cfg.texture.scale_x
        self.scale_y = cfg.texture.scale_y
        if self.cfg:
            self.texture = cfg.texture.texture

    def use(self, pxy, xy):
        if "block" in self.cfg.tags:
            pass


class Player(arcade.Sprite):
    def __init__(self, texture, item_reg, holds, x, y):
        super().__init__()
        self.texture = texture
        self.position = x, y
        self.item_registry = item_reg
        self.speed = 300
        self.hold = holds
        self.hit_box_algorithm = arcade.hitbox.algo_bounding_box
        self.inventory = inventory.Inventory(self.item_registry, 9)
        self.inventory.add_items("shotgun", 20, 1)
        self.selected_item: arcade.Sprite = None
        self.selected_item_cfg = None
        self.selected_slot = 2
        self.hold_item(self.selected_slot)
        self.hold_radius = 25
        self.eye_angle = 0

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

        lenght = math.hypot(delta_x, delta_y)

        if lenght > 0:
            delta_x = delta_x / lenght
            delta_y = delta_y / lenght
        delta_x *= self.speed * delta_time
        delta_y *= self.speed * delta_time

        self.change_x, self.change_y = delta_x, delta_y
        self.process_item(self.eye_angle)

        if arcade.key.KEY_1 in keys:
            if self.selected_slot != 1:
                self.hold_item(1)
                print("выбран слот 1")
        if arcade.key.KEY_2 in keys:
            if self.selected_slot != 2:
                self.hold_item(2)

    def hold_item(self, slot):
        self.selected_slot = slot
        cfg = None if slot == -1 else self.inventory.get_cfg_fromslot(slot)

        if self.selected_item:
            self.selected_item.remove_from_sprite_lists()

        if not cfg:
            self.selected_item_cfg = None
            self.selected_item = None
        else:
            self.selected_item_cfg = cfg
            self.selected_item = HandItem(cfg)
            self.hold.append(self.selected_item)

    def process_item(self, angle):
        if self.selected_item:
            self.selected_item.center_x = (self.center_x + self.change_x) + self.hold_radius * math.cos(
                angle)
            self.selected_item.center_y = (self.center_y + self.change_y) + self.hold_radius * math.sin(
                angle)
            self.selected_item.angle = -math.degrees(angle)

    def set_eye_angle(self, angle):
        self.eye_angle = angle

    def use_hold_item(self, x, y):
        self.selected_item.use((self.center_x, self.center_y), (x, y))
