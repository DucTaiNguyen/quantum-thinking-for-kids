# 🧾 2. `main.py`

```python
print("=== Quantum Thinking for Kids ===")
print("1. Classical Bit")
print("2. Quantum Guess Game")
print("3. Probability Game")

choice = input("Choose a lesson (1-3): ")

if choice == "1":
    import classical
elif choice == "2":
    import quantum_game
elif choice == "3":
    import probability_game
else:
    print("Invalid choice")
