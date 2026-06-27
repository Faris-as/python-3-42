import random

player_names = [
    "Alice",
    "bob",
    "Charlie",
    "dylan",
    "Emma",
    "Gregory",
    "john",
    "kevin",
    "Liam",
]

if __name__ == "__main__":
    print("=== Game Data Alchemist ===")
    print(f"\nInitial list of players: {player_names}")
    capitalized_list = [name.capitalize() for name in player_names]
    print(f"New list of all names capitalized: {capitalized_list}")
    only_capitalized = [name for name in player_names
                        if name == name.capitalize()]
    print(f"New list of capitalized names only: {only_capitalized}")
    score_dict = {name: random.randint(1, 1000) for name in capitalized_list}
    print(f"\nScore dict: {score_dict}")
    average = round(sum(score_dict.values()) / len(score_dict), 2)
    print(f"Score average is {average}")

    high_scores = {name: score for name, score in score_dict.items()
                   if score > average}
    print(f"High scores: {high_scores}")
