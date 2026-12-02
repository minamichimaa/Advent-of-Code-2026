from collections import defaultdict


def prettyPrint(array: list[str]):
    for i in array:
        print(i.strip())


def findIds(ids: list[int], mostCommon: bool = True) -> list[int]:
    count = defaultdict(int)
    for id in ids:
        count[id] += 1

    countList = list(count.items())

    sortedCount = sorted(countList, key=lambda x: x[1], reverse=mostCommon)

    total = 1
    for i in sortedCount[:3]:
        total *= i[0]
    return total


def main() -> int:
    ## input
    with open("input.txt", "r") as f:
        textIn = f.readlines()

    ids = [int(x) for x in textIn]

    return findIds(ids, mostCommon=False)


if __name__ == "__main__":
    print(f"The answer is: {main()}")
