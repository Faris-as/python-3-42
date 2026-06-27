import typing
import random

player_list = ["alice", "bob", "dylan", "charlie"]

action_list = [
    "run",
    "move",
    "jump",
    "climb",
    "swim",
    "eat",
    "sleep",
    "grab",
    "use",
    "release",
]


def gen_event() -> typing.Generator[tuple[str, str], None, None]:
    while True:
        name = random.choice(player_list)
        action = random.choice(action_list)
        yield (name, action)


def consume_event(
    events: list[tuple[str, str]],
) -> typing.Generator[tuple[str, str], None, None]:
    while len(events) > 0:
        rin = random.randint(0, len(events) - 1)
        random_event = events[rin]
        events.pop(rin)
        yield random_event


if __name__ == "__main__":
    print("=== Game Data Stream Processor ===")
    stream = gen_event()
    for i in range(1000):
        name, action = next(stream)
        print(f"Event {i}: Player {name} did action {action}")
    event_list = [next(gen_event()) for _ in range(10)]
    print(f"Build list of 10 events: {event_list}")
    for event in consume_event(event_list):
        print(f"Got event from list: {event}")
        print(f"Remains in list: {event_list}")
