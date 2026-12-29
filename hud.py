import arcade


class HUD:
    def __init__(self, width: int, height: int, player):
        arcade.load_font("fonts/PxPlus_IBM_BIOS.ttf")
        self.camera = arcade.Camera2D()

        self.player = player

        # настройки hud
        self.sections = 10
        self.hpbar_offset_x = 20
        self.hpbar_offset_y = 60

        self.health = arcade.Text(
            text="",
            x=self.hpbar_offset_x,
            y=height - self.hpbar_offset_y,
            color=arcade.color.RED_DEVIL,
            font_name="PxPlus IBM BIOS",
            font_size=32,
            bold=True,
        )

        self.ui_sprites = arcade.SpriteList()

    def build_health(self, section):
        hp = self.player.get_health()
        max_hp = self.player.get_max_health()

        attitude = hp / max_hp
        filled = round(section * attitude)
        build_str = "#" * filled + "." * (section - filled)
        return f"[{build_str}]"

    def update_health(self):
        self.health.text = self.build_health(self.sections)

    def on_resize(self, width, height):
        self.camera.match_window()
        self.camera.position = width / 2, height / 2
        self.health.position = self.hpbar_offset_x, height - self.hpbar_offset_y


    def draw(self):
        # Активируем камеру HUD перед отрисовкой
        self.camera.use()

        # Рисуем все элементы интерфейса
        self.update_health()
        self.health.draw()
        self.ui_sprites.draw()
