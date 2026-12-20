from tokenize import group

import arcade
import alpina

SPEED = 4
SCREEN_WIDTH = 960
SCREEN_HEIGHT = 640
SCREEN_TITLE = "Leonardo Game"


class GridGame(arcade.Window):
    def __init__(self, width, height, title):
        super().__init__(width, height, title)
        self.cell_size = 32
        self.rows = 100
        self.cols = 100

    def setup(self):
        self.grid = [["#"] * self.cols for _ in range(self.rows)]
        self.walls_grid = [["0"] * self.cols for _ in range(self.rows)]
        self.walls_grid[0] = ["F"] * self.cols
        self.alp = alpina.Alpina(self.cols, self.rows)
        self.alp.add_layer("ground", self.grid, (0, 0, 0), {"#": ((0, 100, 0), (0, 0, 0))})
        self.alp.add_layer("walls", self.walls_grid, (0, 0, 0), {"F": ((100, 0, 0), (10, 0, 0))})
        self.ground = self.alp.get_lists()["ground"]
        self.walls = self.alp.get_lists()["walls"]
        print(len(self.ground))

    def on_draw(self):
        self.clear()
        self.ground.draw()
        self.walls.draw()

    def on_update(self, delta_time: float):
        ...

    def on_key_press(self, key, modifiers):
        ...

    def on_key_release(self, key, modifiers):
        ...


def setup_game(width=960, height=640, title="Leonardo Game"):
    game = GridGame(width, height, title)
    game.setup()
    return game


def main():
    setup_game(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
    arcade.run()


if __name__ == "__main__":
    main()
