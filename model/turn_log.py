class TurnLog:
    def __init__(self, creature_name: str, old_position: int, new_position: int, was_attack: bool, damage: int):
        self._name = creature_name
        self._old_position = old_position
        self._new_position = new_position
        self._was_attack = was_attack
        self._damage = damage