def load() -> list[int]:
    with open("input.txt", "r") as f:
        numbers = f.readlines()
        return [int(number) for number in numbers]    


def list_to_dict(numbers: list[int]) -> dict:
    count = {}
    
    for number in numbers:
        if number not in count.keys():
            count[number] = 0
        count[number] += 1 
    
    return count 
    

def get_three_most_common(count: dict) -> tuple[int, int, int]:
    sorted_count = {k: v for k, v in reversed(sorted(count.items(), key = lambda item: item[1]))}

    return [x for x in sorted_count.keys()][:3]


def get_three_least_common(count: dict) -> tuple[int, int, int]:
    sorted_count = {k: v for k, v in sorted(count.items(), key = lambda item: item[1])}

    return [x for x in sorted_count.keys()][:3]


def main():
    numbers = load()
    count = list_to_dict(numbers)
    x, y, z = get_three_most_common(count)
    a, b, c = get_three_least_common(count)
    
    print(x, y, z)
    print(x * y * z)
    
    print(a, b, c)
    print(a * b * c)
    

if __name__ == '__main__':
    main()