from os.path import isdir, isfile
import yaml
from dataclasses import dataclass, field
import os


@dataclass
class Item_config:
    id: str
    name: str
    max_stack: int = 1
    tags: tuple[str] = field(default_factory=tuple)


class Item_registry:
    def __init__(self, items_lib):
        self.items_lib = items_lib
        self.items = {}

    def load_itemslib(self):
        for file in os.listdir(self.items_lib):
            jpath = os.path.join(self.items_lib, file)
            if isfile(jpath) and file.endswith(".yaml"):
                with open(jpath, "r", encoding="utf-8") as items_raw:
                    loaded_data = yaml.safe_load(items_raw)
                    items_list = [Item_config(**i) for i in loaded_data["items"]]
                    for item in items_list:
                        if item.id not in self.items:
                            self.items[item.id] = item
        print(self.items)

    def get_item(self, id):
        if id not in self.items:
            return False
        return self.items[id]

    def find_by_tag(self, tag):
        return [item for item in self.items.values() if tag in item.tags]


a = Item_registry("./items")
a.load_itemslib()
print(a.find_by_tag("weapon"))
