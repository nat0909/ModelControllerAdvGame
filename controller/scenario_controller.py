from controller.character_turn import CharacterTurn
from controller.formatting import Formatting
from model.scenario import Scenario
from model.battle_engine import BattleEngine
from model.turn_log import TurnLog
import time

class ScenarioController:
    @staticmethod
    def run_scenario(scenario: Scenario):
        print(ScenarioController.scenario_start(scenario))
        time.sleep(2)
        while not(scenario._is_over):
            print(Formatting.section_sub_title("Your Turn"))
            log = CharacterTurn.prompt_player(scenario)
            print(Formatting.display_board(scenario))
            time.sleep(2)
            if scenario._is_over: break

            print(Formatting.section_sub_title("Enemy Turns"))
            log = BattleEngine.enemy_turn(scenario)
            
            for turn in log:
                print(ScenarioController.display_turn(turn))
                print(Formatting.display_board(scenario))
                time.sleep(2)

        if scenario._char_won:
            print(ScenarioController.scenario_end_won())
        else:
            print(ScenarioController.scenario_end_died())

    @staticmethod
    def scenario_start(scenario: Scenario) -> str:
        text = Formatting.section_title("SCENARIO START")
        text += "Board:\n"
        text += Formatting.display_board(scenario)
        return text     

    @staticmethod
    def scenario_end_died() -> str:
        return Formatting.section_title("YOU DIED")

    @staticmethod
    def scenario_end_escaped() -> str: # TODO: implement escaping
        return Formatting.section_title("YOU ESCAPED")

    @staticmethod
    def scenario_end_won() -> str:
        return Formatting.section_title("ALL ENEMIES DEAD")
    
    @staticmethod
    def display_turn(turn_log: TurnLog) -> str:
        name = turn_log._name
        old_pos = turn_log._old_position
        new_pos = turn_log._new_position
        was_attack = turn_log._was_attack
        dmg = turn_log._damage

        print_log = f"{name}'s turn: \n"
        if old_pos != new_pos:
            print_log += f"{name} moved to space {new_pos}.\n"
        
        if dmg == -1:
            if was_attack:
                print_log += f"{name} missed an attack against you.\n"
        else:
            print_log += f"{name} dealt {dmg} damage to you.\n"

        return print_log
