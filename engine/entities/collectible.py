from engine.entities.entity import Entity


class Collectible(Entity):

    def __init__(
        self,
        x,
        y,
        width,
        height,
        color,
        value=1
    ):

        # Initialize inherited Entity properties
        super().__init__(
            x,
            y,
            width,
            height,
            color,
            solid=False
        )

        # Collectible-specific properties
        self.value = value
        self.collected = False