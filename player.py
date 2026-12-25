import math

import arcade
import inventory


class HandController(arcade.Sprite):
    def __init__(self, item_reg):
        super().__init__()
        self.item_reg = item_reg
        self.hold("empty")
        self.name = "empty"

    def hold(self, id):
        if id == "empty":
            empty_texture = arcade.make_soft_square_texture(
                size=32,
                color=(0, 0, 0, 0),
                outer_alpha=0
            )
            self.texture = empty_texture
            self.visible = False
            return
        self.visible = True
        self.id = id
        self.cfg = self.item_reg.get_item(id)
        self.scale_x = self.cfg.texture.scale_x
        self.scale_y = self.cfg.texture.scale_y
        self.texture = self.cfg.texture.texture
        print(id)

    def selected_id(self):
        return self.id

    def selected_cfg(self):
        return self.cfg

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
        print(self.inventory.get_slot(4), "e")
        self.selected_slot = 2
        self.hand_controller = HandController(self.item_registry)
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
        self.hand_controller.hold(self.inventory.get_slot(slot).get_id())

    def process_item(self, angle):
        self.hand_controller.center_x = (self.center_x + self.change_x) + self.hold_radius * math.cos(
            angle)
        self.hand_controller.center_y = (self.center_y + self.change_y) + self.hold_radius * math.sin(
            angle)
        self.hand_controller.angle = -math.degrees(angle)

    def set_eye_angle(self, angle):
        self.eye_angle = angle

    def use_hold_item(self, x, y):
        self.selected_item.use((self.center_x, self.center_y), (x, y))
