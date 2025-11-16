import subprocess
import sys

def main():
    # Chemins vers les scripts
    chemin_gc = "Chrono_GC.py"
    chemin_pc = "Chrono_PC.py"
    
    # Lancer les deux scripts
    subprocess.Popen([sys.executable, chemin_gc])
    subprocess.Popen([sys.executable, chemin_pc])

if __name__ == "__main__":
    main()