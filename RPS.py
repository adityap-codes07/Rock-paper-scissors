import random
while True:
    print("1 - ROCK\n2 - PAPER\n3 - SCISSOR")
    ch = int(input("ENTER YOUR CHOICE: "))

    while ch < 1 or ch > 3:
        ch = int(input("Enter a valid choice (1-3): "))

    choices = {1: "ROCK", 2: "PAPER", 3: "SCISSOR"}
    user_choice = choices[ch]

    inp = random.randint(1, 3)
    system_choice = choices[inp]

    print("USER CHOICE:", user_choice)
    print("SYSTEM CHOICE:", system_choice)

    if user_choice == system_choice:
        print("IT'S A TIE!")
    elif (ch == 1 and inp == 3) or (ch == 2 and inp == 1) or (ch == 3 and inp == 2):
        print("USER WINS!")
    else:
        print("SYSTEM WINS!")

    ans = input("WOULD YOU LIKE TO TRY AGAIN (Y/N): ").lower()
    if ans == 'n':
        break

print("THANKS FOR PLAYING!")

