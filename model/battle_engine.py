from model.creature import Creature
from model.scenario import Scenario
from model.turn_log import TurnLog
import random

class BattleEngine():
    @staticmethod
    def enemy_turn(scenario: Scenario):
        char_abr = scenario._character._abr
        positions = scenario._positions
        spaces = scenario._spaces
        battle_log = []

        for enemy in scenario._enemies:
            abr = enemy._abr
            old_pos = positions[abr]
            new_pos, attack_type = enemy.perform_turn(positions, char_abr, spaces)
            did_attack = False
            dmg = -1

            scenario.update_position(abr, new_pos)
            did_attack, dmg, scenario_over = BattleEngine.attack(scenario, enemy, attack_type, scenario._character)

            log = TurnLog(enemy._name, old_pos, new_pos, did_attack, dmg)
            battle_log.append(log)
            if scenario_over: break
            
        return battle_log

    @staticmethod
    def attack(scenario: Scenario, attacker: Creature, attack_type: str, target: Creature): # NOTE: not tested yet
        """Return if the attack hit, the damage dealt (-1 if attack missed), and if the scenario is over"""
        target_dex = target._dex
        acc = 0
        base_dmg = 0
        if attack_type == "melee":
            acc = attacker._melee_acc
            base_dmg = attacker._melee_dmg
        elif attack_type == "ranged":
            acc = attacker._ranged_acc
            base_dmg = attacker._ranged_dmg

        if random.randint(0,9) + acc - target_dex > 0: # hit
            dmg_dealt, is_over = scenario.damage(target, base_dmg)
            return True, dmg_dealt, is_over
        else:
            return True, -1, False

    @staticmethod
    def heal(scenario: Scenario, creature: Creature, heal: int):
        max_hp = creature._max_hp
        hp = heal + creature._cur_hp
        if hp >= max_hp:
            hp = max_hp
        scenario.set_cur_hp(creature, hp)
