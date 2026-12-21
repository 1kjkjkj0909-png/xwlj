import arcade


class Player(arcade.Sprite):
    def __init__(self, texture, x, y):
        super().__init__()
        self.texture = texture
        self.position = arcade.Vec2(x, y)
        self.speed = 300
        self.velocity = arcade.Vec2(0, 0)
        self.hit_box_algorithm = arcade.hitbox.algo_bounding_box

    def update(self, delta_time, keys):
        move = {"up": arcade.Vec2(0, 1), "down": arcade.Vec2(0, -1),
                "right": arcade.Vec2(1, 0), "left": arcade.Vec2(-1, 0)}
        vel = self.velocity
        if arcade.key.W in keys:
            vel += move["up"]
        if arcade.key.S in keys:
            vel += move["down"]
        if arcade.key.D in keys:
            vel += move["right"]
        if arcade.key.A in keys:
            vel += move["left"]

        vel = vel.normalize() * self.speed * delta_time
        if vel:
            self.position = (self.position + vel)
