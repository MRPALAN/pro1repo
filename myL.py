#break & continue (Control Loops Like a Boss 😎)

for i in range(10):
    if i % 2 == 0:
        continue
    print(i)

secret = 3

while True:
    guess = int(input("Guess number: "))

    if guess == 0:
        print("Game stopped ❌")
        break

    if guess == secret:
        print("🎉 You win!")
        break
    else:
        print("Try again!")

for i in range(5):
    if i == 2:
        continue
    print(i)

for i in range(10):
    if i == 5:
        break
    print(i)