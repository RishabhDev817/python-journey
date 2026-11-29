from dataclasses import dataclass

# Represents a player with a name and a score
@dataclass
class Player:
    name: str
    score: int

# Inserts a single new player into an already-sorted leaderboard (highest score first)
def add_player_score(leaderboard: list[Player], new_player: Player) -> list[Player]:
    # Add the new player at the end first
    leaderboard.append(new_player)

    # Start comparing from the second-to-last element
    j = len(leaderboard) - 2

    # Shift players with lower scores one position to the right
    while j >= 0 and leaderboard[j].score < new_player.score:
        leaderboard[j + 1] = leaderboard[j]
        j -= 1

    # Place the new player in their ranked spot
    leaderboard[j + 1] = new_player

# Sorts a full list of players in descending order by score using insertion sort
def insertion_sort_batch(players: list[Player]) -> list[Player]:
    for i in range(1, len(players)):
        key = players[i]
        j = i-1
        # Shift smaller scores to the right so higher scores stay at the top
        while j >= 0 and key.score > players[j].score:
            players[j + 1] = players[j]
            j -= 1
        players[j + 1] = key
    return players

if __name__ == "__main__":
    leaderboard = []

    print("Processing Live Stream...")
    live_entries = [
        Player("Alice", 150),
        Player("Bob", 200),
        Player("Charlie", 180),
    ]

    # Add players one by one as scores arrive
    for player in live_entries:
        add_player_score(leaderboard, player)

    # Display final ranked leaderboard
    for rank, player in enumerate(leaderboard, start=1):
        print(f"Rank {rank}: {player.name} with score {player.score}")