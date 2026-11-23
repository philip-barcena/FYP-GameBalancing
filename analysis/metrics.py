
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


def analyse_match_results(results, character_a, character_b):
    """Analyse the results of repeated matches."""

    total_matches = len(results)

    wins_a = sum(
        1 for result in results
        if result["winner"] == character_a
    )

    wins_b = sum(
        1 for result in results
        if result["winner"] == character_b
    )

    draws = sum(
        1 for result in results
        if result["winner"] == "Draw"
    )

    win_rate_a = calculate_win_rate(wins_a, total_matches)
    win_rate_b = calculate_win_rate(wins_b, total_matches)

    return {
        "character_a": character_a,
        "character_b": character_b,
        "total_matches": total_matches,
        "wins_a": wins_a,
        "wins_b": wins_b,
        "draws": draws,
        "win_rate_a": win_rate_a,
        "win_rate_b": win_rate_b,
        "balance_score": calculate_balance_score(
            [win_rate_a, win_rate_b]
        )
    }
