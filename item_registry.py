from os.path import isdir, isfile

import arcade
import yaml
from dataclasses import dataclass, field
import os
import agm


@dataclass
class Item_config:
    id: str
    name: str
    texture: Ascii_texture = None
    color: list = field(default_factory=list)
    max_stack: int = 1
    tags: list[str] = field(default_factory=list)
    tags_configuration: list[str] = field(default_factory=list)


@dataclass
class Ascii_texture:
    texture: arcade.Texture
    scale_x: float = 1
    scale_y: float = 1


class Item_registry:
    def __init__(self, items_lib, textures_lib):
        self.items_lib = items_lib
        self.items = {}
        self.textures_lib = textures_lib
        self.agm = agm.AsciiGraphicManager()

    def read_texture(self, id):
        with open(f"{self.textures_lib}/{id}.texture") as t:
            string = t.readline().strip()
            colors = map(lambda x: tuple(map(int, x.split(","))), t.readline().strip().split('!'))
            bg_colors = map(lambda x: tuple(map(int, x.split(","))), t.readline().strip().split('!'))
            scale_x = float(t.readline().strip())
            scale_y = float(t.readline().strip())
            texture = arcade.Texture(self.agm.draw_string(string, colors, bg_colors))
            return Ascii_texture(texture, scale_x, scale_y)

    def load_itemslib(self):
        for file in os.listdir(self.items_lib):
            jpath = os.path.join(self.items_lib, file)
            if isfile(jpath) and file.endswith(".yaml"):
                with open(jpath, "r", encoding="utf-8") as items_raw:
                    loaded_data = yaml.safe_load(items_raw)
                    items_list = [Item_config(**i) for i in loaded_data["items"]]
                    for item in items_list:
                        item.texture = self.read_texture(item.id)
                    for item in items_list:
                        if item.id not in self.items:
                            self.items[item.id] = item
                            print("loaded", item.id, "ok", item.max_stack)
                    print(self.items)

    def get_item(self, id):
        if id not in self.items:
            return print(id)
        return self.items[id]

    def find_by_tag(self, tag):
        return [item for item in self.items.values() if tag in item.tags]
