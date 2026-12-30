def get_last_n_items(items, n):
    if n <= 0:
        return []
    result = []
    start = len(items) - n + 1
    for i in range(start, len(items)):
        result.append(items[i])
    return result

if __name__ == "__main__":
    data = [10, 20, 30, 40, 50]
    print(get_last_n_items(data, 3))
    print(get_last_n_items(data, 5))
