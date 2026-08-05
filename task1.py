import random
def open_door(posture, direction, steps):
    if posture == "sitting":
        print("Nexus stands up.")
    if direction == "left" or direction == "right":
        print("Nexus turns towards the door.")
    while steps > 0:
        print("Moving... " + str(steps) + " steps left")
        steps -= 1
posture = random.choice(["sitting", "standing"])
direction = random.choice(["left", "right", "facing"])
steps = random.randint(1, 10)
open_door(posture, direction, steps)
