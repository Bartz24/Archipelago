from typing import Any, Mapping, List
from BaseClasses import Tutorial, ItemClassification
from rule_builder.rules import Has
from worlds.AutoWorld import WebWorld, World
from worlds.ebf5.Options import EpicBattleFantasy5Options
from worlds.LauncherComponents import Component, components, Type, launch as launch_component
from .Items import EBF5Item, item_table, filler_items, item_names_to_items, all_items
from .Locations import EBF5Location, location_table
from . import Regions

def launch_client(*args: str):
    from .Client import launch
    launch_component(launch, name="EBF5 client", args=args)

components.append(Component("Epic Battle Fantasy 5 Client", func=launch_client, component_type=Type.CLIENT))

class EpicBattleFantasy5Web(WebWorld):
    theme = "jungle"
    # TODO: Make this more accurate
    tutorials = [Tutorial(
        "Multiworld Setup Guide",
        "A guide to setting up the the EBF5 Randomiser on your computer.",
        "English",
        "setup_en",
        "setup/en",
        ["NitroTears"]
    )]


class EpicBattleFantasy5World(World):
    """
    A turn-based RPG adventure, full of video game references, juvenile dialogue, and anime fanservice... 
    and also strategic combat, monster catching, and tons of treasure hunting!
    """
    game = "Epic Battle Fantasy 5"
    web = EpicBattleFantasy5Web()
    options_dataclass = EpicBattleFantasy5Options
    options: EpicBattleFantasy5Options

    item_name_to_id = item_table
    location_name_to_id = location_table

    unlimited_filler_items = [item for item in filler_items if item_names_to_items[item].max_amount == 0]

    def generate_early(self) -> None:
        pass

    def create_regions(self) -> None:
        Regions.create_regions(self)
        
        # Victory
        self.create_event_location("Defeat the Final Boss", "K8 The Beyond", "Victory")

        pass

    def create_items(self) -> None:
        item_pool: List[EBF5Item] = []

        # Add exact copies of limited items (0 = unlimited)
        # TODO: Filter out starter items
        for item in all_items:
            if item.max_amount > 0:
                for _ in range(item.max_amount):
                    item_pool.append(self.create_item(item.display_name))

        # Fill remaining locations with random filler items
        # TODO: Bartz - For other AP worlds I've worked on, I gave items weights so that some were less common
        filler_count = len(self.multiworld.get_unfilled_locations(self.player)) - len(item_pool)
        for _ in range(filler_count):
            item_pool.append(self.create_item(self.get_filler_item_name()))

        self.multiworld.itempool += item_pool

    def create_item(self, name: str) -> EBF5Item:
        item = item_names_to_items[name]
        return EBF5Item(name, item.classification, item.id, self.player)

    def set_rules(self) -> None:
        Regions.set_rules(self)
        
        # Completion condition.
        self.set_completion_rule(Has("Victory"))
        
        pass

    def get_filler_item_name(self) -> str:
        # Only choose from filler items with unlimited quantity (0 = unlimited)
        return self.multiworld.random.choice(self.unlimited_filler_items)

    def fill_slot_data(self) -> Mapping[str, Any]:
        # TODO: This will be stuff the client needs to send over like starting equipment, character, options, etc
        return {}

    def create_event_location(self, name: str, region_name: str, locked_event_item: str) -> EBF5Location:
        region = self.get_region(region_name)
        location = EBF5Location(self.player, name, None, region)
        # Code=none indicates this location is an event location with a locked item, not an actual item
        location.place_locked_item(EBF5Item(locked_event_item, ItemClassification.progression, None, self.player))
        region.locations.append(location)
        return location
