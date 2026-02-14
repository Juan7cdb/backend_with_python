def bag(bag_size, weigth, values, n):
    if n == 0 or bag_size == 0:
        return 0
    
    if weigth[n - 1] > bag_size:
        return bag(bag_size, weigth, values, n - 1)
    
    return max(values[n - 1] + bag(bag_size - weigth[n - 1], weigth, values, n - 1),
               bag(bag_size, weigth, values, n - 1))


if __name__ == "__main__":
    values = [60, 100, 120, 150, 200]
    weigth = [10, 20, 30, 40, 50]
    bag_size = 60
    n = len(values)
    
    solution = bag(bag_size, weigth, values, n)
    print(solution)