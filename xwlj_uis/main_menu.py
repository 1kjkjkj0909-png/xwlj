import arcade

WIDTH = 800
HEIGHT = 600
TITLE = "xwlj_menu_test"


class XWLJMainMenu(arcade.View):
    def __init__(self):
        super().__init__()
        arcade.load_font("../fonts/PxPlus_IBM_BIOS.ttf")
        self.selected = 1
        self.selecter = None

    def on_show_view(self):
        self.window.background_color = arcade.color.BLACK
        self.build_lines()
        self.select()

    def build_lines(self):
        self.base_y_offset = self.width / 6
        self.base_x, self.base_y = self.width / 2, self.height / 2 + self.base_y_offset

        self.rows = ["play", "tools", "settings", "exit"]
        self.lines = []
        delta_y = 54 * 2
        y_offset = 0
        for row in self.rows:
            self.lines.append(
                arcade.Text(
                    text=row,
                    x=self.base_x,
                    y=self.base_y - y_offset,
                    color=arcade.color.WHITE,
                    font_size=64,
                    anchor_x="center",
                    anchor_y="center",
                    font_name="PxPlus IBM BIOS"
                ))
            y_offset += delta_y

    def on_draw(self):
        self.clear()
        arcade.draw_rect_filled(self.selecter, color=arcade.color.BLUE)
        for line in self.lines:
            line.draw()

    def on_resize(self, width: int, height: int):
        super().on_resize(width, height)
        self.base_x, self.base_y = width / 2, height / 2
        self.base_y_offset = width / 6

        self.build_lines()
        self.select()

    def select(self):
        t = self.lines[self.selected]
        self.selecter = arcade.XYWH(t.x, t.y, t.content_width, t.content_height)

    def update_pos(self):
        for line in self.lines:
            line.x = self.base_x
            line.y = self.base_y + self.base_y_offset

    def on_key_press(self, symbol: int, modifiers: int):
        if symbol == arcade.key.DOWN or symbol == arcade.key.S:
            self.selected = (self.selected + 1) % len(self.rows)
            print(self.selected)
            self.select()
        if symbol == arcade.key.UP or symbol == arcade.key.W:
            self.selected = (self.selected - 1) % len(self.rows)
            print(self.selected)
            self.select()


def main():
    window = arcade.Window(WIDTH, HEIGHT, TITLE, resizable=True)
    start_view = XWLJMainMenu()
    window.show_view(start_view)
    arcade.run()


if __name__ == "__main__":
    main()
