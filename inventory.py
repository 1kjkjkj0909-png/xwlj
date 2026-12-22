from dataclasses import dataclass, field
import item_registry


@dataclass
class Inventory:
    max_slots: int = 4
    slots: list = field(default_factory=list)

    def __post_init__(self):
        self.registry = item_registry.Item_registry("./items")
        self.registry.load_itemslib()
        self.slots = [None] * self.max_slots

    def print_inventory(self):
        print(self.slots)

    def id_to_cfg(self, id):
        return self.registry.get_item(id)

    def how_many_slots(self, id, count):
        cfg = self.id_to_cfg(id)
        return count // cfg.max_stack

    def get_cfg_fromslot(self, slot):
        return self.id_to_cfg(self.slots[slot][0]) if self.slots[slot] else None

    def add_items(self, id, count, slot):
        much = min(self.id_to_cfg(id).max_stack, count)
        self.slots[slot] = (id, min(self.id_to_cfg(id).max_stack, much))
        s = count - much
        if s > 0:
            return s
        return 0

    def remove_items(self, id, count, slot):
        s = self.slots[slot][1] - count
        s = s if s > 0 else 0
        if s:
            self.slots[slot] = (id, s)
        else:
            self.slots[slot] = None

    def clear(self):
        self.slots = [None] * self.max_slots

    def get_slots(self):
        return self.slots
