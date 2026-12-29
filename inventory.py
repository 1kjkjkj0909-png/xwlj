from dataclasses import dataclass, field
import item_registry


@dataclass
class InventorySlot:
    item_id: str = "empty"
    quantity: int = 0

    def get_id(self):
        return self.item_id

    def get_quantity(self):
        return self.quantity

    def set_id(self, id):
        self.item_id = id

    def set_quantity(self, quantity):
        self.quantity = quantity

    def clear_slot(self):
        self.set_id("empty")
        self.set_quantity(0)

    def is_empty(self):
        return self.get_id() == "empty"

    def __str__(self):
        return f"{self.item_id}:{self.quantity}"


@dataclass
class Inventory:
    registry: item_registry.Item_registry
    max_slots: int = 4
    slots: list[InventorySlot] = field(default_factory=list)

    def __post_init__(self):
        for slot in range(self.max_slots):
            self.slots.append(InventorySlot())

    def print_inventory(self):
        print(self.slots)

    def id_to_cfg(self, id):
        return self.registry.get_item(id)

    def get_slot(self, slot) -> InventorySlot:
        return self.slots[slot]

    # выдает предметы по номеру слота
    def add_items(self, id, count, slot):

        inv_slot = self.slots[slot]
        much = 0
        if inv_slot.get_id() == "empty":
            much = min(self.id_to_cfg(id).max_stack, count)
            self.slots[slot].set_id(id)
            self.slots[slot].set_quantity(much)

        elif inv_slot.get_id() != id:
            much = min(self.id_to_cfg(id).max_stack, count + inv_slot.get_quantity())
            self.slots[slot].set_quantity(much)

        s = count - much
        # сколько не влезло
        if s > 0:
            return s
        # всё влезло
        return 0

    # улучшенный add_items который добавляет предметы в первый свободный слот а если таковых нет то возвращает False
    def add_itemsx(self, id, count):
        for i, slot in enumerate(self.slots):
            if slot.is_empty():
                self.add_items(id, count, i)
                return True
        return False

    def remove_items(self, count, slot):
        s = self.slots[slot].get_quantity() - count
        s = s if s > 0 else 0
        inv_slot = self.slots[slot]
        if s:
            inv_slot.set_quantity(s)
        else:
            inv_slot.set_quantity(0)
            inv_slot.set_id("empty")

    def find_slot(self, id):
        i = 0
        for slot in self.slots:
            if slot.get_id() == id:
                return i
            i += 1
        return None

    def clear(self):
        for slot in self.slots:
            slot.set_quantity(0)
            slot.set_id("empty")

    def get_slots(self):
        return self.slots
