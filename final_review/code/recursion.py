def count_ears_recursive(num_bunnies):
    if num_bunnies == 1:
        print("1 bunny's ears = 2")
        return 2
    else:
        print(f"{num_bunnies} bunny's ears = {num_bunnies-1} bunny's ears + 2")
        return count_ears_recursive(num_bunnies - 1) + 2


def count_ears_iterative(num_bunnies):
    num_ears = 0

    for _ in range(num_bunnies):
        num_ears += 2

    return num_ears


def count_ears_multiplicative(num_bunnies):
    return num_bunnies * 2


num_bunnies = 4

print(count_ears_recursive(num_bunnies))
print(count_ears_iterative(num_bunnies))
print(count_ears_multiplicative(num_bunnies))
