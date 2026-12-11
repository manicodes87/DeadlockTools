from collections import defaultdict


def get_hero_items(hero, data):
    """Get unique counter items for one hero."""
    info = data[hero]
    recommended = info.get("highly_recommended", [])
    useful = info.get("generally_useful", [])
    return {
        "highly_recommended": list(dict.fromkeys(recommended)),
        "generally_useful": list(dict.fromkeys(useful)),
    }


def get_shared_items(min_shared, selected_heroes, data):
    """
    Return items recommended against at least min_shared
    distinct selected heroes.

    Matching is case-insensitive.
    """
    item_to_heroes = defaultdict(list)
    item_display_names = {}

    for hero in sorted(selected_heroes):
        items = get_hero_items(hero, data)

        # Combine both categories without counting an item twice.
        all_items = items["highly_recommended"] + items["generally_useful"]

        seen = set()

        for item in all_items:
            key = item.strip().casefold()

            if not key or key in seen:
                continue

            seen.add(key)

            item_to_heroes[key].append(hero)
            item_display_names.setdefault(key, item.strip())

    shared = []

    for key, heroes in item_to_heroes.items():
        if len(heroes) >= min_shared:
            shared.append(
                {
                    "item": item_display_names[key],
                    "count": len(heroes),
                    "heroes": heroes,
                }
            )

    shared.sort(key=lambda entry: (-entry["count"], entry["item"].casefold()))

    return shared
