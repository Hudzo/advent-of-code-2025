

from math import floor


def rotate_dial(position, instruction):
    direction = instruction[0]
    steps = int(instruction[1:])
    
    num_0 = abs(floor(steps / 100))

    if direction == 'L':
        new_position = (position - steps) % 100
        if new_position > position and new_position != 0 and position != 0:
            num_0 += 1
    elif direction == 'R':
        new_position = (position + steps) % 100
        if new_position < position and new_position != 0 and position != 0:
            num_0 += 1
    else:
        new_position = position

    if new_position == 0:
        num_0 += 1

    return new_position, num_0


def crack_password():
    position = 50  # Starting position
    dial_0 = 0

    with open("Day 1/input.txt", "r") as file:
        for line in file:
            position, num_0 = rotate_dial(position, line)
            dial_0 += num_0 # Count how many times we hit 0
    return dial_0

def crack_password_test():
    position = 50  # Starting position
    dial_0 = 0

    instructions = ["L68", "L30", "R48", "L5", "R60", "L55", "L1", "L99", "R14", "L82"]
    for line in instructions:
        position, num_0 = rotate_dial(position, line)
        dial_0 += num_0 # Count how many times we hit 0
        print(f"dial_0: {dial_0}, position: {position}, instruction: {line}")
    return dial_0

if __name__ == "__main__":
    
    res = crack_password()
    #res = crack_password_test()

    print(f"Number of times dial hits 0: {res}")
