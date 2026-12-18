def divide_elements(numbers, divisor):
    if divisor == 0:
        raise ValueError("Делитель не должен быть равен нулю")
    return [x / divisor for x in numbers]