from functools import lru_cache

from PIL import Image, ImageDraw, ImageFont


# менеджер графики, всё что он делает это даёт картинку нужного ASCII символа нужных размеров и цвета
class AsciiGraphicManager:
    def __init__(self, size=32):
        self.size = size
        self.w, self.h = size, size
        self.font = ImageFont.truetype("fonts/PxPlus_IBM_BIOS.ttf", size=size)
        self.generated_calls = 0

    @lru_cache
    def draw_char(self, sym, color, bg_color):
        img = Image.new("RGBA", (self.w, self.h), color=bg_color)
        draw = ImageDraw.Draw(img)
        draw.text((self.w / 2, self.h / 2), sym, fill=color, font=self.font, anchor="mm")
        self.generated_calls += 1
        return img

    def get_size(self):
        return self.size

    def get_generated(self):
        return self.generated_calls
