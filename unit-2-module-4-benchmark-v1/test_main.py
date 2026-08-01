import pytest

from main import WhiteNoise, logic_power_on, logic_power_off

@pytest.fixture
def noise():
    return WhiteNoise()

def test_initial_state(noise):
  

    assert noise.power == "Off"
    assert noise.volume == 0
    assert noise.sound == "Bright White"

def test_changing_power(noise):
    noise.change_power()
    assert noise.power == "On"

    noise.change_power()
    assert noise.power == "Off"

def test_changing_sound(noise):
    noise.change_sound()
    assert noise.sound == "Deep White"

    noise.change_sound()
    assert noise.sound == "Ocean Surf"

    noise.change_sound()
    assert noise.sound == "Bright White"

def test_increase_volume(noise):
    noise.increase_volume()
    assert noise.volume == 10

    noise.increase_volume()
    assert noise.volume == 20

def test_increase_volume_max(noise):
    for _ in range(11):
        noise.increase_volume()

    assert noise.volume == 100

def test_decrease_volume(noise):
    noise.increase_volume()
    noise.increase_volume()

    noise.decrease_volume()
    assert noise.volume == 10

def test_decrease_volume_max(noise):
    noise.decrease_volume()

    assert noise.volume == 0


def test_reset(noise):
    noise.change_power()
    noise.change_sound()
    noise.increase_volume()

    noise.reset()

    assert noise.power == "Off"
    assert noise.volume == 0
    assert noise.sound == "Bright White"

def test_successful_valid_command(noise):

    #machine is initially OFF

    assert noise.is_valid_command("P") is True
    assert noise.is_valid_command("QUIT") is True

    # turn machine ON

    noise.change_power()

    assert noise.is_valid_command("P S") is True
    assert noise.is_valid_command("S") is True
    assert noise.is_valid_command("V+") is True
    assert noise.is_valid_command("V-") is True
    assert noise.is_valid_command("P") is True
    assert noise.is_valid_command("QUIT") is True

def test_unsuccessful_valid_command(noise):
    # machine is off

    assert noise.is_valid_command("P S") is False
    assert noise.is_valid_command("V+") is False
    assert noise.is_valid_command("V-") is False
    assert noise.is_valid_command("S") is False

    noise.change_power()

    assert noise.is_valid_command("XYZ") is False
    assert noise.is_valid_command("HELLO") is False

def test_successful_logic_when_power_on(noise):

    noise.change_power()

    #Increase volume 
    result = logic_power_on("V+", noise)
    assert result is None
    assert noise.volume == 10

    #Decrease volume
    result = logic_power_on("V-", noise)
    assert result is None
    assert noise.volume == 0

    #Change sound
    result = logic_power_on("S", noise)
    assert result is None
    assert noise.sound == "Deep White"

    #Turn power OFF
    result = logic_power_on("P", noise)
    assert result is None
    assert noise.power == "Off"

    #Reset Machine
    noise.change_power()
    noise.increase_volume()
    noise.change_sound()

    result = logic_power_on("P S", noise)

    assert result is None
    assert noise.power == "Off"
    assert noise.volume == 0
    assert noise.sound == "Bright White"

def test_unsuccessful_logic_when_power_on(noise):
    noise.change_power()

    result = logic_power_on("XYZ", noise)
    assert result == "Invalid Input."

def test_successful_logic_when_power_off(noise):
    result = logic_power_off("P", noise)

    assert result is None
    assert noise.power == "On"

    result = logic_power_off("QUIT", noise)
    assert result == "quit"

def test_unsuccessful_logic_when_power_off(noise):
    result = logic_power_off("V+", noise)

    assert result == "Invalid Input."

