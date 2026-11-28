import subprocess
import sys 

game_keys = ["minesweeper"]
game_launch = None
result = None

def start_game(game_key):
    result = subprocess.run([f"uv","run", game_launch])
    return result

def Main():
    while True:
        print("==================================================")
        print("Game: minesweeper")
        print ("Highscore:" "Variable/touple/Array later")
        print("Lauch Command: minesweeper")
        
        game_launch = input("Enter Command Name: ").strip().lower()
        print("==================================================")
        for i in game_keys:
            if game_launch == i:
                start_game(game_launch)
                after_game_command = input("/n", "Menu or Restart")
                if after_game_command == "Menu":
                    Main()
                elif after_game_command == "Restart":
                    start_game(game_launch)
                elif after_game_command == "Leave":
                    sys.exit(result.returncode)
            else:
                print("Wrong Input. Please Check!")

Main()