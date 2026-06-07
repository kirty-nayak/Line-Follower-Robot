def decide_movement(values):
    if values == [0, 0, 0, 0, 0, 0]:
        return "Stop Robot"

    elif values == [1, 1, 1, 1, 1, 1]:
        return "Junction Detected"

    elif values[2] == 1 and values[3] == 1:
        return "Move Forward"

    elif values[0] == 1 or values[1] == 1:
        return "Turn Left"

    elif values[4] == 1 or values[5] == 1:
        return "Turn Right"

    else:
        return "No Clear Path"