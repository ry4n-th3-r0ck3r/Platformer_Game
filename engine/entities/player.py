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

        # The following uses player as default. They can be modified if needed.
        # Player score
        self.score = 0

        # Health system
        self.max_health = 100
        self.health = self.max_health
        self.alive = True

        # Damage cooldown
        self.damage_cooldown = 1.0
        self.damage_timer = 0.0

    def jump(self):
        if self.grounded:
            self.velocity_y = self.jump_strength
            self.grounded = False

    def add_score(self, points):
        self.score += points
        print(f"Score: {self.score}")

    def take_damage(self, amount):

        # Ignore damage if dead or temporarily invulnerable
        if not self.alive or self.damage_timer > 0:
            return

        # Ignore invalid damage
        if amount <= 0:
            return

        # Apply damage
        self.health = max(0, self.health - amount)

        print(f"Player took {amount} damage!")
        print(f"Health: {self.health}/{self.max_health}")

        # Start damage cooldown
        self.damage_timer = self.damage_cooldown

        # Check for death
        if self.health == 0:
            self.alive = False
            print("Player has died!")

    def reset_health(self):

        self.health = self.max_health
        self.alive = True
        self.damage_timer = 0.0

        print("Player health restored!")

    def heal(self, amount):

        # Cannot heal if dead or amount is invalid
        if not self.alive or amount <= 0:
            return

        # Restore health without exceeding maximum
        self.health = min(
            self.max_health,
            self.health + amount
        )

        print(f"Player healed by {amount}!")
        print(f"Health: {self.health}/{self.max_health}")

    def update_damage_cooldown(self, dt):

        if self.damage_timer > 0:
            self.damage_timer = max(
                0.0,
                self.damage_timer - dt
            )