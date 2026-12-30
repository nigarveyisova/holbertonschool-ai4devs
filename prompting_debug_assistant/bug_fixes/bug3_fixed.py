def calculate_average(numbers):
    if not numbers:
        return 0.0
    return sum(numbers) / len(numbers)

if __name__ == "__main__":
    scores = [85, 90, 78]
    assert round(calculate_average(scores), 2) == 84.33
    assert calculate_average([]) == 0.0
    print("Average:", calculate_average(scores))
    print("Empty average:", calculate_average([]))
