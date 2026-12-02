from math import prod
from collections import Counter


def prettyPrint(array: list[str]):
    for i in array:
        print(i.strip())


def findIds(ids: list[int], mostCommon: bool = True) -> list[int]:
    counts = Counter(ids)
    countList = (
        Counter(ids).most_common()[:3]
        if mostCommon
        else Counter(ids).most_common()[-3:]
    )
    return prod([x[0] for x in countList])


def main() -> int:
    ## input
    with open("input.txt", "r") as f:
        textIn = f.readlines()

    ids = [int(x) for x in textIn]

    return findIds(ids, mostCommon=False)


if __name__ == "__main__":
    print(f"The answer is: {main()}")
