class Snack:
    def __init__(self, x, y, typeOfSnack, exists=True):
        self.x = x
        self.y = y
        self.type = typeOfSnack  # either 'A' or 'B'
        self.exists = exists

    def get_info(self):
        return self.x, self.y, self.type, self.exists

    def get_state(self):
        """Return the dynamic part of the snack state."""
        return self.exists

    def update_state(self, snacks):
        """Mark this snack as eaten when no lower-priority snack remains."""
        must_eat_before = [s.exists for s in snacks if s.type < self.type]
        self.exists = any(must_eat_before)
