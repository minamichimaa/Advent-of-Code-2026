from collections import defaultdict
from itertools import combinations


def hasSquare(
    rows: dict[set[tuple[int, int]]], point1: tuple[int, int], point2: tuple[int, int]
):
    r1, c1 = point1
    r2, c2 = point2
    # get difference in points
    diff = abs(c2 - c1)
    # check new points
    newRow = r1 + diff
    newP1 = (newRow, c1)
    newP2 = (newRow, c2)

    if newP1 not in rows[newRow]:
        return False
    if newP2 not in rows[newRow]:
        return False
    return True


def main() -> int:
    ## input
    with open("input.txt", "r") as f:
        textIn = f.readlines()

    map = [x.strip() for x in textIn]
    # get coordinates of each tree
    rows = defaultdict(set)
    for i in range(len(map)):
        for j in range(len(map[0])):
            if map[i][j] == "#":
                rows[i].add((i, j))

    # get all pairs in each row
    pairs = []
    for r in rows:
        if r == len(rows) - 1:
            continue
        pairs.append(list(combinations(rows[r], 2)))

    # verify and count the squares
    squareCount = 0
    for row in pairs:
        for p1, p2 in row:
            if hasSquare(rows, p1, p2):
                squareCount += 1

    return squareCount


if __name__ == "__main__":
    print(f"The answer is: {main()}")
