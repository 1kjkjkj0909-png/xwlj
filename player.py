import math

import arcade
import inventory
from drop_manager import DroppedItem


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

    def selected_id(self):
        return self.id

    def selected_cfg(self):
        return self.cfg

    def update(self, delta_time, angle) -> None:
        self.angle = -math.degrees(angle)
        if abs(self.angle) > 90:
            if self.scale_x != -abs(self.scale_y):
                self.scale_y = -abs(self.scale_y)
        else:
            if self.scale_y != abs(self.scale_y):
                self.scale_y = abs(self.scale_y)

    def drop_item(self):
        self.hold("empty")

    def use(self, pxy, xy):
        if "block" in self.cfg.tags:
            pass


class Player(arcade.Sprite):
    def __init__(self, texture, item_reg, holds, drop_manager, x, y):
        super().__init__()
        # базовый init спрайта
        self.texture = texture
        self.position = x, y
        self.item_registry = item_reg
        self.hold = holds
        self.drop_manager = drop_manager

        # инит хенд контроллера
        self.hand_controller = HandController(self.item_registry)

        # характеристики
        self.speed = 300
        self.hold_radius = 25
        self.max_health_point = 100
        self.health_point = 100
        self.hotbar_slots = 5

        # замена hitbox алг
        self.hit_box_algorithm = arcade.hitbox.algo_bounding_box

        # инит инвентаря
        self.inventory = inventory.Inventory(self.item_registry, 9)

        # для теста
        self.inventory.add_items("shotgun", 20, 0)
        self.inventory.add_items("grow", 20, 1)

        # взять в руку
        self.selected_slot = 2
        self.hold_item(self.selected_slot)

        # устанавливаемые из вне переменные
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
        self.update_hand_position(self.eye_angle)
        self.hand_controller.update(delta_time, self.eye_angle)

        if arcade.key.KEY_1 in keys:
            if self.selected_slot != 0:
                self.hold_item(0)
        if arcade.key.KEY_2 in keys:
            if self.selected_slot != 1:
                self.hold_item(1)
        if arcade.key.KEY_3 in keys:
            if self.selected_slot != 2:
                self.hold_item(2)
        if arcade.key.KEY_4 in keys:
            if self.selected_slot != 3:
                self.hold_item(3)
        if arcade.key.KEY_5 in keys:
            if self.selected_slot != 4:
                self.hold_item(4)
        if arcade.key.Q in keys:
            self.drop_item()
        if arcade.key.E in keys:
            self.pickup()

    def get_selected_slot(self):
        return self.selected_slot

    def hold_item(self, slot):
        self.selected_slot = slot
        self.hand_controller.hold(self.inventory.get_slot(slot).get_id())

    def update_hand_position(self, angle):
        self.hand_controller.center_x = (self.center_x + self.change_x) + self.hold_radius * math.cos(
            angle)
        self.hand_controller.center_y = (self.center_y + self.change_y) + self.hold_radius * math.sin(
            angle)

    def drop_item(self):
        dropped_id = self.get_selected_slot().get_id()
        if dropped_id != "empty":
            q = self.get_selected_slot().get_quantity()
            di = DroppedItem(dropped_id, self.item_registry, q, self.center_x, self.center_y)
            self.drop_manager.new_drop(di)
            self.hand_controller.drop_item()
            self.get_selected_slot().clear_slot()

    def pickup(self):
        for di in self.collides_with_list(self.drop_manager.get_list()):
            if self.get_selected_slot().get_id() == "empty":
                self.inventory.add_items(di.id, di.quantity, self.selected_slot)
                self.drop_manager.del_drop(di)
                self.hold_item(self.selected_slot)
            else:
                if self.inventory.add_itemsx(di.id, di.quantity):
                    self.drop_manager.del_drop(di)

    def set_eye_angle(self, angle):
        self.eye_angle = angle

    def use_hold_item(self, x, y):
        self.hand_controller.use((self.center_x, self.center_y), (x, y))

    def get_health(self):
        return self.health_point

    def get_max_health(self):
        return self.max_health_point

    def count_hotbar_slots(self):
        return self.hotbar_slots

    def get_hotbar_slots(self):
        return self.inventory.get_slots()[:self.count_hotbar_slots()]

    def dead(self):
        pass

    def damage(self, q):
        pre = self.health_point - q
        if pre < 0:
            self.dead()
        self.health_point = pre
        self.hotbar.update_hp()
