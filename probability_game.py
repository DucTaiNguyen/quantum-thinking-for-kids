import random

print("\n--- Quantum Probability Game ---")

state = random.choices([0, 1], weights=[0.7, 0.3])[0]

guess = int(input("Guess the state (0 or 1): "))

if guess == state:
    print("Correct!")
else:
    print("Wrong! It was", state)

print("0 has higher probability (70%) than 1 (30%)")
