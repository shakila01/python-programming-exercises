def sum_of_digits(number: int) -> int:
    """This function calculates the sum of digits of a given number.
    :param number: an integer number
    :return: sum of digits
    """
    num_str = str(number)
    total = 0

    for ch in num_str:
        if ch.isdigit():
            total += int(ch)

    return total

result = sum_of_digits(987654321)
print(f"Sum of digits: {result}")