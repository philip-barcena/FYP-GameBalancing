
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
    draws = 0

    for result in results:
        winner = result["winner"]

        if winner == "Draw":
            draws += 1
        elif winner in wins:
            wins[winner] += 1

    total_matches = len(results)

    win_rates = {
        name: wins[name] / total_matches if total_matches > 0 else 0
        for name in wins
    }

    balance_score = calculate_balance_score(
        list(win_rates.values())
    )

    return {
        "total_matches": total_matches,
        "wins": wins,
        "win_rates": win_rates,
        "draws": draws,
        "balance_score": balance_score
    }


