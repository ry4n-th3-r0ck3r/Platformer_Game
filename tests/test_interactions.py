import unittest

from engine.entities.player import Player
from engine.entities.collectible import Collectible
from engine.entities.hazard import Hazard

from engine.interactions.interaction_detector import InteractionDetector
from engine.interactions.interaction_handler import InteractionHandler


class TestInteractions(unittest.TestCase):

    def setUp(self):
        """Create fresh entities before each test."""

        self.player = Player(
            x=100,
            y=100,
            width=32,
            height=48,
            color=(0, 100, 255)
        )

        self.collectible = Collectible(
            x=110,
            y=110,
            width=20,
            height=20,
            color=(255, 255, 0),
            value=10
        )

        self.hazard = Hazard(
            x=110,
            y=110,
            width=20,
            height=20,
            color=(255, 0, 0),
            damage=25
        )

    # --------------------------------
    # Sprint 9A: Overlap Detection
    # --------------------------------

    def test_overlap_detection(self):

        result = InteractionDetector.check_overlap(
            self.player,
            self.collectible
        )

        self.assertTrue(result)

    def test_no_overlap(self):

        self.collectible.x = 500
        self.collectible.y = 500

        result = InteractionDetector.check_overlap(
            self.player,
            self.collectible
        )

        self.assertFalse(result)

    # --------------------------------
    # Sprint 9C: Collectibles
    # --------------------------------

    def test_collectible_awards_score(self):

        entities = [self.collectible]

        InteractionHandler.handle(
            self.player,
            entities
        )

        self.assertEqual(self.player.score, 10)

    def test_collectible_removed(self):

        entities = [self.collectible]

        InteractionHandler.handle(
            self.player,
            entities
        )

        self.assertNotIn(self.collectible, entities)

    def test_collectible_awards_once(self):

        entities = [self.collectible]

        InteractionHandler.handle(
            self.player,
            entities
        )

        InteractionHandler.handle(
            self.player,
            entities
        )

        self.assertEqual(self.player.score, 10)

    # --------------------------------
    # Sprint 9D: Player Health
    # --------------------------------

    def test_player_takes_damage(self):

        self.player.take_damage(25)

        self.assertEqual(self.player.health, 75)

    def test_normal_healing(self):
        self.player.take_damage(50)

        self.player.heal(25)

        self.assertEqual(self.player.health, 75)

    def test_healing_limit(self):
        self.player.take_damage(25)

        self.player.heal(100)

        self.assertEqual(
            self.player.health,
            self.player.max_health
        )

    def test_health_cannot_be_negative(self):

        self.player.take_damage(150)

        self.assertEqual(self.player.health, 0)

    def test_player_death(self):

        self.player.take_damage(150)

        self.assertFalse(self.player.alive)

    # --------------------------------
    # Sprint 9E: Hazard Damage
    # --------------------------------

    def test_hazard_applies_damage(self):

        entities = [self.hazard]

        InteractionHandler.handle(
            self.player,
            entities
        )

        self.assertEqual(self.player.health, 75)

    def test_damage_cooldown_prevents_repeat_damage(self):

        entities = [self.hazard]

        InteractionHandler.handle(
            self.player,
            entities
        )

        InteractionHandler.handle(
            self.player,
            entities
        )

        self.assertEqual(self.player.health, 75)

    def test_damage_after_cooldown(self):

        entities = [self.hazard]

        InteractionHandler.handle(
            self.player,
            entities
        )

        self.player.update_damage_cooldown(1.0)

        InteractionHandler.handle(
            self.player,
            entities
        )

        self.assertEqual(self.player.health, 50)

    # --------------------------------
    # Edge Cases
    # --------------------------------

    def test_invalid_damage(self):

        self.player.take_damage(-25)

        self.assertEqual(self.player.health, 100)

    #def test_invalid_healing(self):

        #self.player.heal(-25)

        #self.assertEqual(self.player.health, 100)

    def test_damage_after_death(self):

        self.player.take_damage(150)

        self.player.update_damage_cooldown(1.0)

        self.player.take_damage(25)

        self.assertEqual(self.player.health, 0)

    def test_health_reset(self):

        self.player.take_damage(150)

        self.player.reset_health()

        self.assertEqual(self.player.health, 100)
        self.assertTrue(self.player.alive)
        self.assertEqual(self.player.damage_timer, 0.0)


if __name__ == "__main__":
    unittest.main()