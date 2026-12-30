import math

from pyglet.event import EVENT_HANDLE_STATE

import agm
import arcade
import alpina
from hud import HUD
from player import Player
import item_registry
from drop_manager import DropManager

SPEED = 4
SCREEN_WIDTH = 960
SCREEN_HEIGHT = 640
SCREEN_TITLE = "xwlj"


class GridGame(arcade.Window):
    def __init__(self, width, height, title):
        super().__init__(width, height, title, resizable=True, fixed_rate=1 / 20)
        self.cell_size = 32
        self.rows = 10
        self.cols = 10

    def test_map(self):
        # временное созхд карты
        self.grid = [["#"] * self.cols for _ in range(self.rows)]
        self.walls_grid = [["0"] * self.cols for _ in range(self.rows)]

        self.walls_grid[-1] = ["F"] * self.cols
        self.alp.add_layer("ground")
        self.alp.add_layer("walls")
        self.alp.import_layer_from_matrix("ground", self.grid, {"#": ((0, 20, 0), (0, 0, 0))})
        self.alp.import_layer_from_matrix("walls", self.walls_grid, {"F": ((100, 0, 0), (10, 0, 0))})
        self.alp.draw_line((0, 0, 0, 9), "walls", ("$", (255, 100, 100), (0, 0, 0)))
        self.alp.draw_line((9, 0, 9, 9), "walls", ("$", (255, 100, 100), (0, 0, 0)))
        self.alp.draw_line((0, 0, 9, 0), "walls", ("$", (255, 100, 100), (0, 0, 0)))
        self.alp.collide_init()
        self.ground = self.alp.get_lists()["ground"]

        self.walls = self.alp.get_lists()["walls"]
        self.collide = self.alp.get_lists()["collide"]
        self.alp.collide_rebuild("walls")

    # всё будет переписано надеюсь
    def setup(self):
        # системные переменные
        self.agm = agm.AsciiGraphicManager()
        self.keys = set()
        self.alp = alpina.Alpina(self.agm, self.cols, self.rows)

        # регистры
        self.item_reg = item_registry.Item_registry("./items", "./textures")
        self.item_reg.load_itemslib()
        self.drop_list = arcade.SpriteList()
        self.drop_manager = DropManager(self.drop_list)

        # камера
        self.camera = arcade.Camera2D()
        self.camera.zoom = 1.5

        self.test_map()

        # инициализация игрока
        self.players = arcade.SpriteList()
        self.hold = arcade.SpriteList()
        self.player = Player(arcade.Texture(self.agm.draw_char("@", (200, 0, 100), (0, 0, 0, 0))), self.item_reg,
                             self.hold, self.drop_manager, 200,
                             200)
        self.hold.append(self.player.hand_controller)
        self.players.append(self.player)

        # hud
        self.hud = HUD(self.width, self.height, self.player, self.item_reg)
        # физ дивжок
        self.phys = arcade.PhysicsEngineSimple(self.player, self.collide)

    def on_draw(self):
        # используем камеру и рисовать мир
        self.camera.use()
        # временно
        self.clear()
        self.ground.draw()
        self.walls.draw()

        self.players.draw()
        self.hold.draw()
        self.drop_list.draw()

        # huds
        self.hud.draw()

    def on_resize(self, width: float, height: float):
        super().on_resize(width, height)
        self.camera.match_window()
        self.hud.on_resize(width, height)

    def on_update(self, delta_time: float):
        self.player.update(delta_time, self.keys)
        self.phys.update()

        self.camera.position = self.player.position

    def on_fixed_update(self, delta_time: float):
        pass

    def on_key_press(self, key, modifiers):
        self.keys.add(key)

    def on_key_release(self, key, modifiers):
        self.keys.discard(key)

    def on_mouse_press(self, x: int, y: int, button: int, modifiers: int) -> EVENT_HANDLE_STATE:
        # перевод коорд
        x, y = self.camera.unproject((x, y)).x, self.camera.unproject((x, y)).y
        # px = round((x - self.alp.map_x) / self.alp.char_size)
        # py = round((y - self.alp.map_y) / self.alp.char_size)
        #
        # print(px, py)
        # self.alp.remove_tile((px, py), "walls")
        # self.alp.collide_rebuild("walls")

    def on_mouse_motion(self, x: int, y: int, dx: int, dy: int) -> EVENT_HANDLE_STATE:
        x, y = self.camera.unproject((x, y)).x, self.camera.unproject((x, y)).y
        xp, yp = self.player.center_x, self.player.center_y
        dx = x - xp
        dy = y - yp
        angle = math.atan2(dy, dx)
        self.player.set_eye_angle(angle)


def setup_game(width=960, height=640, title="xwlj"):
    game = GridGame(width, height, title)
    game.setup()
    return game


def main():
    setup_game(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
    arcade.run()


if __name__ == "__main__":
    main()
