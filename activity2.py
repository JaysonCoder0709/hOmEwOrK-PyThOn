
user_input = int(input("Enter a number: "))


if user_input.startswith('-'):
    user_input = user_input[1:]


if user_input.isdigit():
    num_digits = len(user_input)
    print(f"The number has {num_digits} digits.")
else:
    print("Invalid input. Please enter a valid integer.")
