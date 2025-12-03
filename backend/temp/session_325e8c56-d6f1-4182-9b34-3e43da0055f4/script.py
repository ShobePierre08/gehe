import time
import os
import random

# Function to clear screen (cross-platform)
def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

# Tree height
height = 6

# Possible "light" symbols
lights = ['*', 'o', '+', ' ']

def print_tree():
    for i in range(height):
        # Print spaces for centering
        print(' ' * (height - i - 1), end='')
        # Print stars with random lights
        for j in range(2 * i + 1):
            print(random.choice(lights), end='')
        print()
    # Print the trunk
    for i in range(2):
        print(' ' * (height - 1) + '|')

# Blink the tree 20 times
for _ in range(20):
    clear()
    print_tree()
    time.sleep(0.5)
