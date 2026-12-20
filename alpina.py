from collections import defaultdict
from functools import lru_cache

from arcade import SpriteList, Sprite, Texture
import agm


# Аналог TileMap, всё что делает это загружает и собирает карту из матриц(сами матрицы будет делать другая подпрограмма)
class Alpina:
    def __init__(self, graphic_manger, map_rows, map_columns):
        self.agm = graphic_manger
        self.char_size = self.agm.get_size()
        self.map_rows = map_rows
        self.map_cols = map_columns
        self.map_x = self.char_size
        self.map_y = self.char_size
        self.sprite_lists = defaultdict(SpriteList)

    @lru_cache
    def create_texture(self, char, color, bg_color):
        return Texture(self.agm.draw_char(char, color, bg_color))

    @lru_cache
    def create_tile(self, texture, x, y):
        return Sprite(texture, center_x=x, center_y=y)

    # palette это dict вида: {"@": ((8, 8, 8), (255, 255, 255))} второе фон первое цвет чара, политра поставляется извне
    def add_layer(self, name, matrix, bg_color=(0, 0, 0), palette=None):
        sprite_list = SpriteList()
        x = self.map_x
        y = self.map_y
        for i in range(self.map_rows):
            for j in range(self.map_cols):
                char = matrix[i][j]
                if char != "0":
                    color = (255, 255, 255)
                    bg_color = bg_color
                    if palette:
                        color = palette[char][0]
                        bg_color = bg_color if not palette[char][1] else palette[char][1]
                    sprite_list.append(
                        self.create_tile(self.create_texture(char, color, bg_color), x, y))
                x += self.char_size
            x = self.map_x
            y += self.char_size

        self.sprite_lists[name] = sprite_list

    def get_lists(self):
        return self.sprite_lists
