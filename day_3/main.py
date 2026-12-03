def load() -> list[str]:
    with open('input.txt', 'r') as f:
        return f.readlines()


def count_squares(forest: list[str]) -> int:
    counter = 0
    size = len(forest)
    
    for i in range(size):
        for j in range(size):
            if forest[i][j] != '#':
                continue
            
            a = 1
            while i + a < size and j + a < size:
                if forest[i][j] == forest[i + a][j + a] == forest[i + a][j] == forest[i][j + a]:
                    counter += 1
                a += 1
                    
    return counter


def count_rotated_squares(forest: list[str]) -> int:
    rows = len(forest)
    cols = len(forest[0]) if rows else 0
    trees = {(i, j) for i in range(rows) for j in range(cols) if forest[i][j] == '#'}

    counter = 0
    for i in range(rows):
        for j in range(cols):
            max_s = min(rows - 1 - i, cols - 1 - j)
            for s in range(1, max_s + 1):
                for b in range(s):
                    a = s - b
                    if ((i, j + b) in trees and (i + b, j + s) in trees and (i + s, j + a) in trees and (i + a, j) in trees):
                        counter += 1
    return counter



def main():
    forest = load()
    print(count_squares(forest))
    print(count_rotated_squares(forest))
    

if __name__ == '__main__':
    main()