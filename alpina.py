from collections import defaultdict
from functools import lru_cache

import arcade
from arcade import SpriteList, Sprite, Texture


class Tile(arcade.Sprite):
    def __init__(self, texture, x, y):
        super().__init__(texture, center_x=x, center_y=y)
        self.hp = 100

    def update(self, delta_time: float = 1 / 60, *args, **kwargs) -> None:
        if self.hp <= 0:
            self.remove_from_sprite_lists()


# Аналог TileMap, всё что делает это загружает и собирает карту из матриц(уже НЕТ)(сами матрицы будет делать другая подпрограмма)
class Alpina:
    def __init__(self, graphic_manger, map_rows, map_columns):
        self.agm = graphic_manger
        self.char_size = self.agm.get_size()
        self.map_rows = map_rows
        self.map_cols = map_columns
        self.map_x = 0
        self.map_y = 0
        self.sprite_lists = defaultdict(SpriteList)
        self.grids = {}

    @lru_cache
    def create_texture(self, char, color, bg_color):
        return Texture(self.agm.draw_char(char, color, bg_color))

    def create_tile(self, texture, x, y):
        return Tile(texture, x, y)

    # palette это dict вида: {"@": ((8, 8, 8), (255, 255, 255))} второе фон первое цвет чара, политра поставляется извне
    def import_layer_from_matrix(self, name, matrix, palette):
        sprite_list = SpriteList()
        x = self.map_x
        y = self.map_y
        for i in range(self.map_rows):
            for j in range(self.map_cols):
                char = matrix[i][j]
                if char != "0":
                    color = palette[char][0]
                    bg_color = palette[char][1]
                    tile = self.create_tile(self.create_texture(char, color, bg_color), x, y)
                    sprite_list.append(tile)
                    self.grids[name][(j, i)] = tile
                x += self.char_size
            x = self.map_x
            y += self.char_size

        self.sprite_lists[name] = sprite_list

    def add_layer(self, name):
        self.sprite_lists[name] = SpriteList()
        self.grids[name] = {}

    def collide_init(self):
        self.add_layer("collide")

    def build_init(self):
        self.add_layer("build")

    def build(self, x, y, tile_settings):
        self.spawn_tile((x, y), "build", tile_settings)
        self.collide_rebuild("build")

    # пересобирает коллайд что бы соответсвовать с нужным леером
    def collide_rebuild(self, name):
        for x, y in self.grids[name]:
            if (x, y) not in self.grids["collide"]:
                self.spawn_tile((x, y), "collide", ("#", (255, 255, 255), (0, 0, 0)))
        del_q = []
        for x, y in self.grids["collide"]:
            if (x, y) not in self.grids[name]:
                del_q.append((x, y))
        for x, y in del_q:
            self.remove_tile((x, y), "collide")

    def spawn_tile(self, xy, layer, tile_settings):
        x, y = xy
        px = self.map_x + x * self.char_size
        py = self.map_y + y * self.char_size
        char, color, bg_color = tile_settings
        if (x, y) not in self.grids[layer]:
            tile = self.create_tile(self.create_texture(char, color, bg_color), px, py)
            self.sprite_lists[layer].append(tile)
            self.grids[layer][(x, y)] = tile

    def remove_tile(self, xy, layer):
        if xy not in self.grids[layer]:
            return False
        tile: Sprite = self.grids[layer][xy]
        tile.remove_from_sprite_lists()
        del self.grids[layer][xy]

    def draw_line(self, pos, layer, tile_settings):
        x1, y1, x2, y2 = pos
        for y in range(y1, y2 + 1):
            for x in range(x1, x2 + 1):
                self.spawn_tile((x, y), layer, tile_settings)

    def get_lists(self):
        return self.sprite_lists
