from collections import Counter


def load() -> str:
    with open('input.txt') as f:
        return f.readline().strip()


def get_distances_dict() -> dict:
    distances = {}
    base = 'roygbv'

    for start in range(len(base)):
        distances[base[start]] = {}
        for end in range(len(base)):
            distances[base[start]][base[(start + end) % 6]] = end if end != 0 else 6

    return distances


def get_travel_distance(program: str, distances: dict) -> int:
    result = 0
    current = 'r'

    for color in program:
        result += distances[current][color]
        current = color

    return result


def rearrange_program(program: str, distances: dict) -> str:
    remaining = Counter(program)
    current = 'r'
    result = []

    while remaining:
        furthest = max(remaining, key=lambda color: distances[current][color])
        result.append(furthest * remaining.pop(furthest))
        current = furthest

    return ''.join(result)


def main():
    program = load()
    distances = get_distances_dict()

    print(get_travel_distance(program, distances))
    print(get_travel_distance(rearrange_program(program, distances), distances))


if __name__ == '__main__':
    main()