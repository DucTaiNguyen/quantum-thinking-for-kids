import random

print("\n--- Quantum Guess Game ---")

print("Before measurement, we don't know the state...")

state = random.choice([0, 1])

guess = int(input("Guess the state (0 or 1): "))

if guess == state:
    print("Correct! You measured the state!")
else:
    print("Wrong! The state was", state)
