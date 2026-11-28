
from game.characters import Character
from game.simulator import simulate_match

from analysis.metrics import analyse_match_results


# Create characters
warrior = Character("Warrior", 120, 20, 10)
assassin = Character("Assassin", 90, 30, 5)
tank = Character("Tank", 160, 12, 20)
support = Character("Support", 130, 15, 12)

characters = [warrior, assassin, tank, support]
# Store match results
match_results = []

number_of_matches = 1000


# Run simulations
for i in range(len(characters)):
    for j in range(i + 1, len(characters)):

        character_a = characters[i]
        character_b = characters[j]

        print(f"Simulating {character_a.name} vs {character_b.name}...")

        for match in range(number_of_matches):
            result = simulate_match(
                character_a,
                character_b,
                seed=match
            )

            match_results.append(result)



# Analyse the results

analysis = analyse_match_results(match_results, characters)


# Display results
print("\n--- SIMULATION RESULTS ---")

print("Total matches:", analysis["total_matches"])

print("\n--- CHARACTER RESULTS ---")

for character, wins in analysis["wins"].items():
    print(f"{character} wins: {wins}")
    print(f"{character} overall win rate: {analysis['win_rates'][character]:.2%}")

print("\nTotal draws:", analysis["draws"])

print("\n--- MATCHUP ANALYSIS ---")

for name, matchup in analysis["matchups"].items():
    print(f"\n{name}")
    print("Matches:", matchup["total_matches"])
    print(f"{matchup['character_a']} wins:", matchup["wins_a"])
    print(f"{matchup['character_b']} wins:", matchup["wins_b"])
    print("Draws:", matchup["draws"])

    if matchup["win_rate_a"] is not None:
        print(
            f"{matchup['character_a']} win rate: "
            f"{matchup['win_rate_a']:.2%}"
        )
        print(
            f"{matchup['character_b']} win rate: "
            f"{matchup['win_rate_b']:.2%}"
        )
    else:
        print("No decisive matches to calculate win rates.")

print("\nOverall balance score:", f"{analysis['balance_score']:.4f}")

