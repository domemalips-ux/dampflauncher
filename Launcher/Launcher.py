import subprocess
import sys 

game_keys = ["minesweeper"]
game_launch = None

def Main():
    while True:
        print("==================================================")
        print("Game: minesweeper")
        print ("Highscore:" "Variable/touple/Array later")
        print("Lauch Command: minesweeper")
        
        game_launch = input("Enter Command Name: ").strip().lower()
        print("==================================================")
        while True:   
            for i in game_keys:
                if game_launch == i:
                    result = subprocess.run([f"uv","run", game_launch])
                    print("/n")
                    after_game_command = input("Menu, Restart or Leave ").strip().lower()
                    if after_game_command == "menu":
                        Main()
                    elif after_game_command == "restart":
                        result = subprocess.run([f"uv","run", game_launch])
                    elif after_game_command == "leave":
                        sys.exit(result.returncode)
                else:
                    print("Wrong Input. Please Check!")
            

Main()