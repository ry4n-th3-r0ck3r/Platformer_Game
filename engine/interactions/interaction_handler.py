from engine.interactions.interaction_detector import InteractionDetector
from engine.entities.collectible import Collectible
from engine.entities.hazard import Hazard


class InteractionHandler:

    @staticmethod
    def handle(player, entities):

        overlapping = InteractionDetector.get_overlapping_entities(
            player,
            entities
        )

        for entity in overlapping:

            if isinstance(entity, Collectible):
                InteractionHandler.handle_collectible(entity)

            elif isinstance(entity, Hazard):
                InteractionHandler.handle_hazard(entity)

    @staticmethod
    def handle_collectible(collectible):
        print(f"Player touching collectible worth {collectible.value}")

    @staticmethod
    def handle_hazard(hazard):
        print(f"Player touching hazard dealing {hazard.damage} damage")