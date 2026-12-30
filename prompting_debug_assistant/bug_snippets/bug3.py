def calculate_average(numbers):
    total = 0
    for num in numbers:
        total += num
    average = total / len(numbers)
    return average

if __name__ == "__main__":
    scores = [85, 90, 78]
    print("Average:", calculate_average(scores))
    print("Empty average:", calculate_average([]))
