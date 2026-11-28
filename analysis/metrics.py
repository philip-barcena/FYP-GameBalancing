
def calculate_win_rate(wins, total_matches):
    if total_matches == 0:
        return 0

    return wins / total_matches


def calculate_win_rate_deviation(win_rate, target=0.5):
    return abs(win_rate - target)


def calculate_balance_score(matchup_win_rates):
    if not matchup_win_rates:
        return 0

    target = 0.5

    total_deviation = sum(
        (win_rate - target) ** 2
        for win_rate in matchup_win_rates
    )

    return total_deviation / len(matchup_win_rates)



def analyse_match_results(results, characters):
    wins = {character.name: 0 for character in characters}
    decisive_matches = {character.name: 0 for character in characters}
    draws = 0
    matchups = {}

    for result in results:
        character_a = result["character_a"]
        character_b = result["character_b"]
        winner = result["winner"]

        matchup_name = f"{character_a} vs {character_b}"

        # Create matchup entry if it doesn't exist
        if matchup_name not in matchups:
            matchups[matchup_name] = {
                "character_a": character_a,
                "character_b": character_b,
                "total_matches": 0,
                "wins_a": 0,
                "wins_b": 0,
                "draws": 0
            }

        matchup = matchups[matchup_name]
        matchup["total_matches"] += 1

        if winner == "Draw":
            draws += 1
            matchup["draws"] += 1

        elif winner == character_a:
            wins[character_a] += 1
            decisive_matches[character_a] += 1
            decisive_matches[character_b] += 1
            matchup["wins_a"] += 1

        elif winner == character_b:
            wins[character_b] += 1
            decisive_matches[character_a] += 1
            decisive_matches[character_b] += 1
            matchup["wins_b"] += 1

    # Calculate individual matchup win rates
    matchup_win_rates = []

    for matchup in matchups.values():
        decisive = matchup["wins_a"] + matchup["wins_b"]

        if decisive > 0:
            matchup["win_rate_a"] = matchup["wins_a"] / decisive
            matchup["win_rate_b"] = matchup["wins_b"] / decisive

            matchup_win_rates.append(matchup["win_rate_a"])
        else:
            matchup["win_rate_a"] = None
            matchup["win_rate_b"] = None

    # Calculate overall character win rates
    win_rates = {
        name: (
            wins[name] / decisive_matches[name]
            if decisive_matches[name] > 0 else 0
        )
        for name in wins
    }

    balance_score = calculate_balance_score(matchup_win_rates)

    return {
        "total_matches": len(results),
        "wins": wins,
        "win_rates": win_rates,
        "draws": draws,
        "matchups": matchups,
        "balance_score": balance_score
    }


