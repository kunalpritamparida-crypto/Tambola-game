import sys
sys.stdout.reconfigure(encoding='utf-8')

print("🎯 Welcome to Tambola Game 🎯")

players = {}
num_players = 5

# Taking player inputs
for i in range(1, num_players + 1):
    name = input(f"\n👤 Enter name of player {i}: ")

    print(f"🎲 {name}, enter 5 numbers between 1 and 20:")

    numbers = []
    while len(numbers) < 5:
        try:
            num = int(input(f"🔢 Enter number {len(numbers) + 1}: "))
            if 1 <= num <= 20:
                if num not in numbers:
                    numbers.append(num)
                else:
                    print("⚠️ Number already chosen. Choose different number.")
            else:
                print("❌ Choose number between 1 and 20.")
        except ValueError:
            print("❌ Enter a valid number.")

    players[name] = numbers

# Your 5 numbers
print("\n🧑 Now enter YOUR 5 numbers:")
your_numbers = []

while len(your_numbers) < 5:
    try:
        num = int(input(f"🔢 Enter number {len(your_numbers) + 1}: "))
        if 1 <= num <= 20:
            if num not in your_numbers:
                your_numbers.append(num)
            else:
                print("⚠️ Number already entered.")
        else:
            print("❌ Choose between 1 and 20.")
    except ValueError:
        print("❌ Enter valid number.")

print("\n📋 Your Numbers:", your_numbers)

# Checking matches
match_counts = {}

for name, numbers in players.items():
    match = len(set(numbers) & set(your_numbers))
    match_counts[name] = match

# Find highest match
max_match = max(match_counts.values())

# Find winners
winners = [name for name, count in match_counts.items() if count == max_match]

print("\n🎉 Results 🎉")
for name, count in match_counts.items():
    print(f"✨ {name} matched {count} number(s)")

print("\n🏆 Winner(s):")
for winner in winners:
    print(f"🥇 {winner}")

print("\n🎮 Game Over! Thanks for playing!")
