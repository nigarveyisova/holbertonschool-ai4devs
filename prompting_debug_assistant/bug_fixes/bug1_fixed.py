def get_last_n_items(items, n):
    if n <= 0:
        return []
    start = max(0, len(items) - n)
    return items[start:]

if __name__ == "__main__":
    data = [1, 2, 3, 4, 5]
    assert get_last_n_items(data, 3) == [3, 4, 5]
    assert get_last_n_items(data, 5) == [1, 2, 3, 4, 5]
    print(get_last_n_items(data, 3))
