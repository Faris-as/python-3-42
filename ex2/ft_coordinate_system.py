import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        inp: str = input("Enter new coordinates as floats in format 'x,y,z': ")
        parts: list[str] = inp.split(',')
        i: int = 0
        for part in parts:
            i += 1
        if i != 3:
            print("Invalid syntax")
            continue
        coordinates: list[float] = []
        error: bool = False
        for part in parts:
            try:
                coordinates.append(float(part.strip()))
            except ValueError as e:
                print(f"Error on parameter '{part.strip()}': {e}")
                error = True
                break

        if not error:
            return (coordinates[0], coordinates[1], coordinates[2])


def distance(p1: tuple[float, float, float],
             p2: tuple[float, float, float]) -> float:
    return math.sqrt(
        (p2[0] - p1[0]) ** 2
        + (p2[1] - p1[1]) ** 2
        + (p2[2] - p1[2]) ** 2
        )


if __name__ == "__main__":
    print("=== Game Coordinate System ===")
    print("\nGet a first set of coordinates")
    pos1 = get_player_pos()
    print(f"Got a first tuple: {pos1}")
    print(f"It includes: X={pos1[0]}, Y={pos1[1]}, Z={pos1[2]}")

    origin: tuple[float, float, float] = (0.0, 0.0, 0.0)
    dist_center: float = round(distance(pos1, origin), 4)
    print(f"Distance to center: {dist_center}")

    print("\nGet a second set of coordinates")
    pos2: tuple[float, float, float] = get_player_pos()

    dist: float = round(distance(pos1, pos2), 4)
    print(f"Distance between the 2 sets of coordinates: {dist}")
