secret = 7

while True:
    guess = int(input("Guess the number: "))

    if guess == secret:
        print("🎉 You win!")
        break
    elif guess < secret:
        print("Too small!")
    else:
        print("Too big!")

secret = 7

guess = int(input("Guess the number (1-10): "))

if guess == secret:
    print("🎉 You win!")
else:
    print("❌ Wrong! Try again")