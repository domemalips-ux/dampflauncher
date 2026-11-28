import subprocess
import sys 

def Main():
    while True:
        print("==================================================")
        print("Game: minesweeper")
        print ("Highscore:" "Variable/touple/Array later")
        print("Lauch Command: minesweeper")
        game_keys = ["minesweeper"]

        game_launch = input("Enter Command Name: ").strip().lower()
        print("==================================================")
        for i in game_keys:
            if game_launch == i:
                result = subprocess.run([f"uv","run", game_launch])
                sys.exit(result.returncode)
            else:
                print("Wrong Input. Please Check!")

Main()