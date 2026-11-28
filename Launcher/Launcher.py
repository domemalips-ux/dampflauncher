import subprocess
import sys 

result = subprocess.run(["uv", "run", "minesweeper"])
sys.exit(result.returncode)