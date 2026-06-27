import sys


def parse_inventory(args: list[str]) -> dict[str, int]:
    inventory = {}
    for arg in args[1:]:
        parts = arg.split(":")
        if (len(parts) != 2):
            print(f"Error - invalid parameter '{arg}'")
            continue
        item_name = parts[0]
        item_size = parts[1]
        if item_name in inventory:
            print(f"Redundant item '{item_name}' - discarding")
            continue
        try:
            inventory[item_name] = int(item_size)
        except ValueError as e:
            print(f"Quantity error for '{item_name}': {e}")
    return inventory


def display_inventory(inventory: dict) -> None:
    print(f"Got inventory: {inventory}")


if __name__ == "__main__":
    inventory = parse_inventory(sys.argv)
    display_inventory(inventory)
    items = list(inventory.keys())
    print(f"Item list: {items}")
    total_items = sum(inventory.values())
    print(f"Total quantity of the {len(inventory)} items: "
          f"{total_items}")
    for item in inventory:
        print(f"Item {item} represents "
              f"{round(inventory[item]/total_items * 100, 1)}%")
    max_item = items[0]
    least_item = items[0]
    for item in items:
        if inventory[item] > inventory[max_item]:
            max_item = item
        if inventory[item] < inventory[least_item]:
            max_item = item
    print(f"Item most abundant: {max_item} with quantity "
          f"{inventory[max_item]}")
    print(f"Item least  abundant: {least_item} with quantity "
          f"{inventory[least_item]}")
    inventory.update({"magic_item": 1})
    print(f"Updated inventory: {inventory}")
