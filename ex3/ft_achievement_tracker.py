import random


achievements_list = ['Crafting Genius', 'Strategist', 'World Savior',
                     'Speed Runner', 'Survivor', 'Master Explorer',
                     'Treasure Hunter', 'Unstoppable', 'First Steps',
                     'Collector Supreme', 'Untouchable', 'Sharp Mind',
                     'Boss Slayer']


def gen_player_achievements(achievements_list: list[str]) -> set[str]:
    player_achievements = set()
    no_of_achievements = random.randint(1, len(achievements_list))
    player_achievements.update(random.sample(achievements_list,
                                             no_of_achievements))
    return player_achievements


if __name__ == "__main__":
    print("=== Achievement Tracker System ===")
    player_name = ["Alice", "Bob", "Charlie", "Dylan"]
    player_achievement = {}
    for name in player_name:
        player_achievement[name] = gen_player_achievements(achievements_list)
        print(f"Player {name}: {player_achievement[name]}")
    all_distinct_achievements = set.union(*player_achievement.values())
    print(f"\nAll distinct achievements: {all_distinct_achievements}")
    common_achievements = set.intersection(*player_achievement.values())
    print(f"\nCommon achievements: {common_achievements}")
    print()
    for name in player_name:
        other_player_achievements = set.union(*(player_achievement[player]
                                                for player in player_name if
                                                player != name))
        print(f"Only {name} has: "
              f"{player_achievement[name] - other_player_achievements}")
    print()
    for name in player_name:
        print(f"{name} is missing: "
              f"{all_distinct_achievements - player_achievement[name]}")
