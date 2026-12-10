class InteractionDetector:

    @staticmethod
    def check_overlap(entity_a, entity_b):
        return entity_a.hitbox.colliderect(entity_b.hitbox)

    @staticmethod
    def get_overlapping_entities(target, entities):

        overlapping = []

        for entity in entities:

            # Prevent an entity from detecting itself
            if entity is target:
                continue

            # Check for overlapping hitboxes
            if InteractionDetector.check_overlap(target, entity):
                overlapping.append(entity)

        return overlapping