from engine.entities.entity import Entity


class Player(Entity):

    def __init__(self, x, y, width, height, color):
        super().__init__(x, y, width, height, color)

        # Horizontal movement
        self.speed = 200
        self.velocity_x = 0

        # Vertical movement
        self.velocity_y = 0
        self.gravity = 1000
        self.jump_strength = -500

        # Player state
        self.grounded = False

        # Player score (Uses player as default. Can be modified if needed.)
        self.score = 0

        # Health system
        self.max_health = 100
        self.health = self.max_health
        self.alive = True

    def jump(self):
        if self.grounded:
            self.velocity_y = self.jump_strength
            self.grounded = False

    def add_score(self, points):
        self.score += points
        print(f"Score: {self.score}")

    def take_damage(self, amount):

        if not self.alive:
            return

        if amount <= 0:
            return

        self.health = max(0, self.health - amount)

        print(f"Player took {amount} damage!")
        print(f"Health: {self.health}/{self.max_health}")

        if self.health == 0:
            self.alive = False
            print("Player has died!")

    def heal(self, amount):

        if not self.alive:
            return

        if amount <= 0:
            return

        self.health = min(
            self.max_health,
            self.health + amount
        )

        print(f"Player healed by {amount}!")
        print(f"Health: {self.health}/{self.max_health}")

        def reset_health(self):

            self.health = self.max_health
            self.alive = True

            print("Player health restored!")

