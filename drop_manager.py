import arcade


class DropManager:
    def __init__(self, drop_list):
        self.drop_list = drop_list

    def get_list(self):
        return self.drop_list

    def new_drop(self, d_item):
        self.drop_list.append(d_item)

    def del_drop(self, d_item):
        if d_item in self.drop_list:
            self.drop_list.remove(d_item)


class DroppedItem(arcade.Sprite):
    def __init__(self, id, item_reg, quantity, x, y) -> None:
        super().__init__()
        self.cfg = item_reg.get_item(id)
        self.id = id
        self.texture = self.cfg.texture.texture
        self.scale_x = self.cfg.texture.scale_x
        self.scale_y = self.cfg.texture.scale_y
        self.quantity = quantity
        self.center_x = x
        self.center_y = y
