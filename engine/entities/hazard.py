from engine.entities.entity import Entity


class Hazard(Entity):

    def __init__(
        self,
        x,
        y,
        width,
        height,
        color,
        damage=1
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

        # Hazard-specific properties
        self.damage = damage