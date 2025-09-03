import random

my_dict = {"s": 1, "w": -1, "g": 0}
reverse_dict = {1: "snake", -1: "water", 0: "gun"}

user_input = input("Enter your choice (s for snake, w for water, g for gun): ").lower()

if user_input not in my_dict:
    print("Invalid input! Please enter 's', 'w', or 'g'.")
else:
    user_choice = my_dict[user_input]
    computer_choice = random.choice([-1, 0, 1])

    print(f"You chose: {reverse_dict[user_choice]}")
    print(f"Computer chose: {reverse_dict[computer_choice]}")

    if computer_choice == user_choice:
        print("It's a draw!")
    elif (user_choice == 1 and computer_choice == -1) or \
         (user_choice == -1 and computer_choice == 0) or \
         (user_choice == 0 and computer_choice == 1):
        print("You win!")
    else:
        print("Computer wins!")
