numbers = [2, 54, 8, 65, 33, 99]

biggest = numbers[0]

for number in numbers:
    if number > biggest:
        biggest = number

print("Biggest number:", biggest)