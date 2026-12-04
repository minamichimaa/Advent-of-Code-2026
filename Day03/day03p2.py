from collections import defaultdict
from itertools import combinations


def filterPairs(
    combos: list[tuple[int, int], tuple[int, int]],
) -> list[tuple[int, int], tuple[int, int]]:
    # remove any pairs where the second point is on the same column or to the left of the first
    newPairs = []
    for p1, p2 in combos:
        r1, c1 = p1
        r2, c2 = p2
        cDiff = c2 - c1
        if cDiff <= 0:
            continue
        newPairs.append((p1, p2))
    return newPairs


def hasSquare(
    coords: set[tuple[int, int]], point1: tuple[int, int], point2: tuple[int, int]
):
    r1, c1 = point1
    r2, c2 = point2
    # get difference in points
    rDiff = r2 - r1
    cDiff = c2 - c1
    # check new points
    newP1 = (r1 + cDiff, c1 - rDiff)
    newP2 = (r2 + cDiff, c2 - rDiff)

    if newP1 not in coords:
        return False
    if newP2 not in coords:
        return False
    return True


def main() -> int:
    ## input
    with open("input.txt", "r") as f:
        textIn = f.readlines()

    map = [x.strip() for x in textIn]
    # get coordinates of trees
    treeCoords = set()
    for i in range(len(map)):
        for j in range(len(map[0])):
            if map[i][j] == "#":
                treeCoords.add((i, j))

    # sort then filter pairs
    sortedTreeCoords = sorted(treeCoords, key=lambda x: (x[0], x[1]))
    pairs = list(combinations(sortedTreeCoords, 2))
    filteredPairs = filterPairs(pairs)

    # verify and count squares
    squareCount = 0
    for p1, p2 in filteredPairs:
        if hasSquare(treeCoords, p1, p2):
            squareCount += 1

    return squareCount


if __name__ == "__main__":
    print(f"The answer is: {main()}")
