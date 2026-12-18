from controller.character_turn import CharacterTurn
from tests.sample_objects import SampleObjects

class TestCharacterTurn:
    def move_input(self, prompt):
        assert prompt == "Move: "
        return self.input.pop(0)

    # Test move

    def test_move_right(self):
        scenario, _, _ = SampleObjects.create_scenario(None, {"MI": 10, "G1": 1}, 20)
        self.input = ["+1"]
        space = CharacterTurn.move(scenario, self.move_input)
        assert space == 11

    def test_move_left(self):
        scenario, _, _ = SampleObjects.create_scenario(None, {"MI": 10, "G1": 1}, 20)
        self.input = ["-1"]
        space = CharacterTurn.move(scenario, self.move_input)
        assert space == 9

    def test_move_missing_symbols(self):
        scenario, _, _ = SampleObjects.create_scenario(None, None, 20)
        self.input = ["", "0", "8", "+8"] # only last input is valid
        space = CharacterTurn.move(scenario, self.move_input)
        assert space == 9

    def test_move_invalid_numbers(self):
        scenario, _, _ = SampleObjects.create_scenario(None, None, 20)
        self.input = ["-", "+", "+1.1", "+0 1", "+01"] # only last input is valid
        space = CharacterTurn.move(scenario, self.move_input)
        assert space == 2

    def test_move_more_than_char_speed(self):
        scenario, _, _ = SampleObjects.create_scenario(None, {"MI": 10, "G1": 9}, 20)
        self.input = ["-9", "+9", "-8"] # only last input is valid
        space = CharacterTurn.move(scenario, self.move_input)
        assert space == 2

    def test_move_out_of_bounds(self):
        scenario, _, _ = SampleObjects.create_scenario(None, {"MI": 3, "G1": 4})
        self.input = ["-4", "+4", "-3", "+3", "-2"] # only last input is valid
        space = CharacterTurn.move(scenario, self.move_input)
        assert space == 1

    def test_move_collision(self):
        scenario, _, _ = SampleObjects.create_scenario()
        self.input = ["+2", "+3"] # only last input is valid
        space = CharacterTurn.move(scenario, self.move_input)
        assert space == 4

    # Test attack

    def melee_attack_input(self, prompt):
        assert prompt == "Enemy: "
        return self.input.pop(0)

    def test_melee_attack(self):
        scenario1, _, _ = SampleObjects.create_scenario(None, {"MI": 1, "G1": 3}, 20)
        scenario2, _, _ = SampleObjects.create_scenario(None, {"MI": 2, "G1": 3}, 20)

        self.input = ["0", "2", "1"]
        was_unable_to_attack = CharacterTurn.melee_attack(scenario1, self.melee_attack_input)
        assert was_unable_to_attack == "None"

        self.input = ["0", "2", "1"]
        was_unable_to_attack = CharacterTurn.melee_attack(scenario2, self.melee_attack_input)
        assert was_unable_to_attack == scenario2._enemies[0]
