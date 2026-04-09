fruits = ["apple", "banana", "mango"]
secret = "mango"

while True:
    guess = input("Guess the fruit: ")

    if guess == secret:
        print("🎉 You win!")
        break
    else:
        print("❌ Try again!")

fruits = ["apple", "banana", "mango"]
secret = "mango"

print("Fruits:", fruits)

while True:
    guess = input("Guess the fruit: ")

    if guess == secret:
        print("🎉 Correct!")
        break
    else:
        print("❌ Wrong! Try again")

fruits = ["apple", "banana", "mango"]
secret = "mango"

while True:
    guess = input("Guess the fruit: ")

    if guess == secret:
        print("🎉 You win!")
        break
    elif guess < secret:
        print("Hint: comes later alphabetically 📘")
    else:
        print("Hint: comes earlier alphabetically 📗")