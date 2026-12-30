import arcade

from player import Player


class HUD:
    def __init__(self, width: int, height: int, player, item_registry):
        arcade.load_font("fonts/PxPlus_IBM_BIOS.ttf")
        self.camera = arcade.Camera2D()
        self.item_registry = item_registry
        self.player = player
        self.height, self.width = height, width

        # настройки hud hp
        self.sections = 10
        self.hpbar_offset_x = 20
        self.hpbar_offset_y = 60
        # hotbar settings
        self.hotbar_offset_x = 20
        self.hotbar_offset_y = 20
        self.hotbar_step_y = 32

        self.health = arcade.Text(
            text="",
            x=self.hpbar_offset_x,
            y=self.height - self.hpbar_offset_y,
            color=arcade.color.CADMIUM_RED,
            font_name="PxPlus IBM BIOS",
            font_size=32,
            bold=True,
        )
        self.hotbar = []
        y = self.hotbar_offset_y
        for i in range(self.player.count_hotbar_slots()):
            self.txt = arcade.Text(
                text=f"empty",
                x=self.hotbar_offset_x,
                y=y,
                color=arcade.color.FLORAL_WHITE,
                font_name="PxPlus IBM BIOS",
                font_size=16,
            )
            y += self.hotbar_step_y
            self.hotbar.append(self.txt)
        self.hotbar.reverse()
        self.update_hotbar()

        self.ui_sprites = arcade.SpriteList()

    def build_health(self, section):
        hp = self.player.get_health()
        max_hp = self.player.get_max_health()

        attitude = hp / max_hp
        filled = round(section * attitude)
        build_str = "#" * filled + "." * (section - filled)
        return f"[{build_str}]"

    def build_hotbar(self):
        result = []
        for slot in self.player.get_hotbar_slots():

            cfg = self.item_registry.get_item(slot.get_id())
            if cfg is None:
                name = "empty"
            else:
                name = cfg.name
            result.append(name)
        return result

    def update_hotbar(self):
        b = self.build_hotbar()
        for i in range(self.player.count_hotbar_slots()):
            txt = self.hotbar[i]
            name = b[i]
            if i == self.player.get_selected_slot():
                txt.color = arcade.color.GOLDEN_POPPY
            else:
                txt.color = arcade.color.FLORAL_WHITE
            txt.text = f"{i + 1}>{name}"

    def update_health(self):
        self.health.text = self.build_health(self.sections)

    def on_resize(self, width, height):
        self.width, self.height = width, height
        self.camera.match_window()
        self.camera.position = width / 2, height / 2
        self.health.y = self.height - self.hpbar_offset_y

    def draw(self):
        # Активируем камеру HUD перед отрисовкой
        self.camera.use()

        # Рисуем все элементы интерфейса
        self.update_health()
        self.health.draw()
        for i in self.hotbar:
            i.draw()
        self.update_hotbar()
        self.ui_sprites.draw()
