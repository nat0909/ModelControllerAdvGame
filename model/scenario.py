from model.character import Character 
from model.creature import Creature 
from model.enemy import Enemy 

class Scenario:
    def __init__(self, character: Character, enemies: list, starting_positions: dict, num_of_positions: int):
        self._character = character
        self._enemies = enemies
        self._positions = starting_positions;
        self._spaces = num_of_positions
        self._is_over = False # TODO: figure out how to get this to end the scenario, just checking in scenario_controller could result in it ending later than it should
        self._char_won = False

    def damage(self, creature: Creature, dmg: int):
        hp = creature._cur_hp - dmg
        if hp <= 0:
            if isinstance(creature, Enemy):
                self.remove_enemy(creature)
                if len(self._enemies) == 0: # If no enemies remaining, char wins
                    self._char_won = True
                    self._is_over = True
            else: # Creature = character
                self._is_over = True
        else:
            creature.cur_hp(hp)
        
        return dmg, self._is_over

    def set_cur_hp(self, creature: Creature, hp: int):
        creature.cur_hp(hp)

    def remove_enemy(self, enemy: Enemy):
        self._enemies.remove(enemy)
        del self._positions[enemy._abr]

    def update_position(self, abr: str, new_pos: int):
        self._positions[abr] = new_pos