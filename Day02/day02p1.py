def main() -> int:
    ## input
    with open("input.txt", "r") as f:
        textIn = f.readlines()

    instructions = textIn[0].strip()
    ## initialize
    positions = {"r": 6, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}  # roygbv
    pos = 6

    ## calculate  the distance moved
    distance = 0
    for instruct in instructions:
        print(instruct, end="")
        ## calculate
        diff = (positions[instruct] - pos) % 6
        if diff == 0:
            diff = 6
        print(diff)

        distance += diff
        pos = positions[instruct]

    return distance


if __name__ == "__main__":
    print(f"The answer is: {main()}")
