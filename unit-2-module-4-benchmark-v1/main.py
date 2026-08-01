#Variable
class WhiteNoise:
    def __init__(self) -> None:
        self.power = "Off"
        self.volume = 0
        self.sound = "Bright White"
    
    def change_power(self) -> None:
        if self.power == "Off":
            self.power = "On"
        else:
            self.power = "Off"
    
    def change_sound(self) -> None:
        if self.sound == "Bright White":
            self.sound = "Deep White"
        elif self.sound == "Deep White":
            self.sound = "Ocean Surf"
        elif self.sound == "Ocean Surf":
            self.sound = "Bright White"
    
    def increase_volume(self) -> None:
        self.volume += 10
        if self.volume >= 100:
            self.volume = 100
    
    def decrease_volume(self) -> None:
        self.volume -= 10
        if self.volume <= 0:
            self.volume = 0
    
    def reset(self) -> None:
        self.power = "Off"
        self.volume = 0
        self.sound = "Bright White"

    def is_valid_command(self, action: str) -> bool:
        if self.power == "Off":
            valid_commands = ["P", "QUIT"]
        else:
            valid_commands = ["P S", "P", "V+", "V-", "S", "QUIT"]
        return action in valid_commands

def logic_power_on(action: str, noise: WhiteNoise) -> str:
    if noise.is_valid_command(action):
        # Resets the device
        if action == "P S":
            noise.reset()
        # Turns off the device
        elif action == "P":
            noise.change_power()
        # Changes the noise sound
        elif action == "S":
            noise.change_sound()
        # Increases the volume
        elif action == "V+":
            noise.increase_volume()
        # Decreases the volume
        elif action == "V-":
            noise.decrease_volume()
        # Quits the program
        else:
            return 'quit'
    else:
        return "Invalid Input."

def logic_power_off(action: str, noise: WhiteNoise) -> str:
    if noise.is_valid_command(action):
        # Turn on the device
        if action == "P":
            noise.change_power()
        # Quits the program
        else:
            return 'quit'
    else:
        return "Invalid Input."


def main() -> None: 
    noise = WhiteNoise()
    while True:
        if noise.power == "Off":
            print(f"Power: {noise.power}")
            action = input("> ").upper()
            msg = logic_power_off(action, noise)
            if msg == 'quit':
                break
            elif msg != None:
                print(msg)
        else:
            print(f"Power: {noise.power}")
            print(f"Volume: {noise.volume}")
            print(f"Noise: {noise.sound}")
            action = input("> ").upper()
            msg = logic_power_on(action, noise)
            if msg == 'quit':
                break
            elif msg != None:
                print(msg)
        
if __name__ == '__main__':
    main()