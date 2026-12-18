from tests.sample_objects import SampleObjects

class TestScenario:
    def test_constructor(self): # TODO: create tests for damage ending the scenario
        scenario, character, enemies = SampleObjects.create_scenario()
        assert scenario._character == character
        assert scenario._enemies == enemies
        assert scenario._positions == {"MI": 1, "G1": 3}
        assert scenario._spaces == 5

    # Test damage

    def test_damage_reduces_hp_without_removing_it(self):
        scenario, _, enemies = SampleObjects.create_scenario()
        enemy = enemies[0]
        scenario.damage(enemy, 4)
        assert enemy._cur_hp == 6
        assert enemy in scenario._enemies

    def test_damage_removes_enemy_when_hp_drops_to_0(self):
        scenario, _, enemies = SampleObjects.create_scenario()
        enemy = enemies[0]
        scenario.damage(enemy, 10)
        assert enemy not in scenario._enemies
        assert "G1" not in scenario._positions

    def test_damage_removes_enemy_when_hp_drops_below_0(self):
        scenario, _, enemies = SampleObjects.create_scenario()
        enemy = enemies[0]
        scenario.damage(enemy, 15)
        assert enemy not in scenario._enemies
        assert "G1" not in scenario._positions

    def test_damage_removes_enemy_but_scenario_continues(self):
        enemy1 = SampleObjects.create_enemy()
        enemy2 = SampleObjects.create_enemy("G2")
        enemies = [enemy1, enemy2]
        
        scenario, _, _ = SampleObjects.create_scenario(enemies)
        scenario.damage(enemy1, 10)
        assert enemy1 not in scenario._enemies
        assert "G1" not in scenario._positions
        assert scenario._is_over is False

    def test_damage_removes_enemy_and_scenario_ends_with_char_winning(self):
        scenario, _, enemies = SampleObjects.create_scenario()
        enemy = enemies[0]
        scenario.damage(enemy, 10)
        assert enemy not in scenario._enemies
        assert "G1" not in scenario._positions
        assert scenario._is_over is True
        assert scenario._char_won is True

    def test_damage_scenario_ends_in_char_losing_when_hp_drops_to_0(self):
        scenario, character, _ = SampleObjects.create_scenario()
        scenario.damage(character, 20)
        assert scenario._is_over is True
        assert scenario._char_won is False

    def test_damage_scenario_ends_in_char_losing_when_hp_drops_below_0(self):
        scenario, character, _ = SampleObjects.create_scenario()
        scenario.damage(character, 22)
        assert scenario._is_over is True
        assert scenario._char_won is False

    # Test other methods

    def test_set_cur_hp(self):
        scenario, _, enemies = SampleObjects.create_scenario()
        enemy = enemies[0]
        scenario.damage(enemy, 4)
        scenario.set_cur_hp(enemy, 9)
        assert enemy._cur_hp == 9

    def test_remove_enemy(self):
        scenario, _, enemies = SampleObjects.create_scenario()
        enemy = enemies[0]
        scenario.remove_enemy(enemy)
        assert enemy not in scenario._enemies
        assert "G1" not in scenario._positions

    def test_update_position(self):
        scenario, _, _ = SampleObjects.create_scenario()
        scenario.update_position("G1", 7)
        assert scenario._positions["G1"] == 7
