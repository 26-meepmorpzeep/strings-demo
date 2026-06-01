# ============================================
# Program: Personalized Strings Demo
# Author: Al Vincent B. Bisoña
# Topic: Strings (concatenation, slicing, methods, input)
# ============================================

# Strings are sequences of characters.
# This program demonstrates different string operations
# using personalized, real-life examples.

# -------------------------------
# Example 1: Concatenation (Motorcycle model)
# -------------------------------
brand = "Honda"
model = "Click"
full_name = brand + " " + model
print("Example 1: Motorcycle =", full_name)

# -------------------------------
# Example 2: Slicing (Gaming username)
# -------------------------------
username = "ValorantPlayer123"
print("Example 2: First 7 characters =", username[:7])
print("Example 2: Last 3 characters =", username[-3:])

# -------------------------------
# Example 3: String methods (Cooking recipe)
# -------------------------------
recipe = "pancake with egg and milk"
print("Example 3: Uppercase =", recipe.upper())
print("Example 3: Word count =", len(recipe.split()))

# -------------------------------
# Example 4: Looping through string (Basketball team name)
# -------------------------------
team = "Warriors"
print("Example 4: Letters in team name:")
for letter in team:
    print(letter)

# -------------------------------
# Example 5: Input-based string (Music mood)
# -------------------------------
try:
    mood = input("\nExample 5: Enter your music mood (happy/sad/chill): ")
    if mood.lower() == "happy":
        print("Play upbeat Jeff Buckley-style track!")
    elif mood.lower() == "sad":
        print("Play haunting, emotional song.")
    elif mood.lower() == "chill":
        print("Play mellow acoustic vibe.")
    else:
        print("Mood not recognized — default to chill playlist.")
except:
    print("Error: Invalid input.")

# ============================================
# End of Program
# ============================================
