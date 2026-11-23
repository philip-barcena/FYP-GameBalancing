
from game.characters import Character
from game.simulator import simulate_match

from analysis.metrics import analyse_match_results


# Create characters
warrior = Character("Warrior", 120, 20, 10)
assassin = Character("Assassin", 90, 30, 5)


# Store match results
match_results = []

number_of_matches = 1000


# Run simulations
for i in range(number_of_matches):

    result = simulate_match(warrior, assassin)

    match_results.append(result)


# Analyse the results
analysis = analyse_match_results(
    match_results,
    "Warrior",
    "Assassin"
)


# Display results
print("\n--- SIMULATION RESULTS ---")

print("Total matches:", analysis["total_matches"])

print("Warrior wins:", analysis["wins_a"])
print("Assassin wins:", analysis["wins_b"])
print("Draws:", analysis["draws"])

print(f"Warrior win rate: {analysis['win_rate_a']:.2%}")
print(f"Assassin win rate: {analysis['win_rate_b']:.2%}")

print(f"Balance score: {analysis['balance_score']:.4f}")
