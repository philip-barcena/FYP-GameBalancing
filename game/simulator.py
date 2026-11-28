
import random


def simulate_match(character_a, character_b, seed=None):
    rng = random.Random(seed)
    character_a.reset()
    character_b.reset()

    turns = 0
    max_turns = 100

    while character_a.is_alive() and character_b.is_alive():
        turns += 1

        # Character A attacks
        damage = max(
            1,
            character_a.damage + rng.randint(-3, 3)
            - character_b.defence
        )
        character_b.health -= damage

        if not character_b.is_alive():
            break

        # Character B attacks
        damage = max(
            1,
            character_b.damage + rng.randint(-3, 3)
            - character_a.defence
        )
        character_a.health -= damage

        if turns >= max_turns:
            break

    if character_a.health > character_b.health:
        winner = character_a.name
    elif character_b.health > character_a.health:
        winner = character_b.name
    else:
        winner = "Draw"

    return {
        "winner": winner,
        "turns": turns,
        "character_a": character_a.name,
        "character_b": character_b.name,
        "character_a_health": character_a.health,
        "character_b_health": character_b.health,
        "seed": seed
    }
