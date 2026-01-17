"""
Racing Game - A fun terminal-based racing simulator

This is a simple racing game where two vehicles race against each other 
in a terminal display. You can customize the racer names and watch them race!

Usage:
    Modify RACER_1_NAME and RACER_2_NAME to set your custom racer names,
    then run the script to start the race.
"""
import os
import random
import time

GREN = "\033[32m"
END = "\033[0m"

# Customize racer names here
RACER_1_NAME = "Nice ka paw"
RACER_2_NAME = "Pastil-10"

def buses(n1, n2, racer1_name, racer2_name):
    output = []
    output.append(115 * "-")
    output.append((n1 * " ") + "_____________  " + ((100 - n1) * " ") + "|")
    output.append((n1 * " ") + "|__|__|__|__|__|___ " + ((97  - n1) * " ") + "|")
    output.append((n1 * " ") + "|" + racer1_name.center(17) + "|)" + ((96  - n1) * " ") + "|")
    output.append((n1 * " ") + "|~~~@~~~~~~~~~@~~~|)" + ((95  - n1) * " ") + "|")
    output.append(115 * "_")
    output.append((n2 * " ") + "_____________  " + ((100 - n2) * " ") + "|")
    output.append((n2 * " ") + "|__|__|__|__|__|___ " + ((97  - n2) * " ") + "|")
    output.append((n2 * " ") + "|" + racer2_name.center(17) + "|)" + ((96  - n2) * " ") + "|")
    output.append((n2 * " ") + "|~~~@~~~~~~~~~@~~~|)" + ((95  - n2) * " ") + "|")
    output.append(115 * "_")
    return "\n".join(output)

a = 0
b = 0
gano = None  # Inicializa 'gano' aquí

os.system("cls" if os.name == "nt" else "clear")
presentacion = f"""
        <<<<<<<<<<< Ready Set Gooooo >>>>>>>>>>
            {RACER_1_NAME} vs {RACER_2_NAME} """
print(presentacion)
time.sleep(3)

while a < 97 and b < 97:
    c = random.randint(1, 2)
    if c == 1:
        a += 1
    if c == 2:
        b += 1
    os.system("cls" if os.name == "nt" else "clear")
    print(buses(a, b, RACER_1_NAME, RACER_2_NAME))
    time.sleep(0.07)

if a >= 97:
    gano = RACER_1_NAME
if b >= 97:
    gano = RACER_2_NAME

print(f"{GREN}The winner is: {gano}{END}")