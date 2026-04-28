# Daily Reflection Decision Tree

def daily_reflection():
    print("Welcome to Daily Reflection System\n")

    mood = input("How was your mood today? (good/okay/bad): ").lower()
    productivity = input("How productive were you? (high/medium/low): ").lower()
    stress = input("Did you feel stressed? (yes/no): ").lower()

    print("\n--- Reflection Result ---\n")

    if mood == "good":
        if productivity == "high":
            print("Great day! You were productive and in a positive mood. Keep it up!")
        elif productivity == "low":
            print("You felt good but were less productive. Try setting small goals.")
        else:
            print("Balanced day. You're doing fine, but there’s room to improve productivity.")

    elif mood == "bad":
        if productivity == "high":
            print("You managed to stay productive despite a bad mood. Watch out for burnout.")
        elif productivity == "low":
            print("It seems like a tough day. Take rest and reset for tomorrow.")
        else:
            print("Low mood detected. Try relaxation or talking to someone.")

    else:  # mood == okay
        if stress == "yes":
            print("Your day was average but stressful. Consider taking breaks.")
        else:
            print("An okay day. Maintain consistency and improve gradually.")

if __name__ == "__main__":
    daily_reflection()