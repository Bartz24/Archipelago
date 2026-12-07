from typing import Dict, List, NamedTuple, Optional, Tuple

from BaseClasses import Region
from rule_builder.rules import CanReachRegion, Has, Rule
from worlds.ebf5.Locations import EBF5Location
from worlds.ebf5.static_names import location_names
from worlds.ebf5.static_names import item_names
from worlds.ebf5 import Locations


class EBF5RegionData(NamedTuple):
    locations: List[str]
    region_exits: Optional[List[str]]


MENU_REGION = 'Menu'
START_REGION = "B5 Matt's House"


region_data: Dict[str, EBF5RegionData] = {
    'A0 20 Medals Room': EBF5RegionData(
        [
            location_names.CHEST_GRAND_GALLERY_20_MEDALS_ROOM_BEHIND_LEFT_ENEMY,
            location_names.CHEST_GRAND_GALLERY_20_MEDALS_ROOM_BEHIND_RIGHT_ENEMY,
        ],
        None,
    ),
    'A0 30 Medals Room': EBF5RegionData(
        [
            location_names.CHEST_GRAND_GALLERY_30_MEDALS_ROOM_BEHIND_LEFT_ENEMY,
            location_names.CHEST_GRAND_GALLERY_30_MEDALS_ROOM_BEHIND_RIGHT_ENEMY,
        ],
        None,
    ),
    'A0 90 Medals Room': EBF5RegionData(
        [
            location_names.CHEST_GRAND_GALLERY_90_MEDALS_ROOM_LEFT,
            location_names.CHEST_GRAND_GALLERY_90_MEDALS_ROOM_RIGHT,
        ],
        None,
    ),
    'A0 Grand Gallery': EBF5RegionData(
        [
            location_names.CHEST_GRAND_GALLERY_LEFT_BOTTOM_KEY,
            location_names.CHEST_GRAND_GALLERY_LEFT_HALL,
            location_names.CHEST_GRAND_GALLERY_LEFT_MIDDLE_KEY,
            location_names.CHEST_GRAND_GALLERY_LEFT_TOP_KEY,
        ],
        [
            'A0 20 Medals Room',
            'A0 30 Medals Room',
            'A0 90 Medals Room',
            'A1 Grand Gallery',
            'A1 Grand Gallery E',
            'B0 Grand Gallery',
        ],
    ),
    'A1 Grand Gallery': EBF5RegionData(
        [
            location_names.CHEST_GRAND_GALLERY_LEFT_MAZE_LEFT,
            # Technically a different screen, but reachable from A1
            location_names.CHEST_WILD_TROPICS_MARKET_BEHIND_HIGHER_PATH,
        ],
        [
            'A1 Grand Gallery E',
        ],
    ),
    'A1 Grand Gallery E': EBF5RegionData(
        [
            location_names.CHEST_GRAND_GALLERY_LEFT_MAZE_RIGHT,
        ],
        None,
    ),
    'A2 Hope Harbor': EBF5RegionData(
        [
            location_names.CHEST_WILD_TROPICS_MARKET_BEHIND_DIRT,
            location_names.CHEST_WILD_TROPICS_MARKET_BEHIND_ENEMY,
            location_names.CHEST_WILD_TROPICS_MARKET_BEHIND_FOOD_SHOP,
        ],
        [
            'A3 Wild Tropics',
            'B2 Hope Harbor',
        ],
    ),
    'A3 Wild Tropics': EBF5RegionData(
        [
            location_names.CHEST_WILD_TROPICS_FARM_BLOCK_ENEMY,
            location_names.CHEST_WILD_TROPICS_FARM_BLOCK_PUZZLE,
        ],
        [
            'A2 Hope Harbor',
            'A4 Wild Tropics',
            'B3 Wild Tropics',
        ],
    ),
    'A4 Wild Tropics': EBF5RegionData(
        [],
        [
            'A3 Wild Tropics',
            'A5 Hope Harbor',
            'B4 Wild Tropics',
        ],
    ),
    'A5 Hope Harbor': EBF5RegionData(
        [
            location_names.CHEST_OUTSIDE_JERRYS_HOUSE_PUZZLE,
        ],
        [
            'A4 Wild Tropics',
            "A5 Jerry's House",
            'B5 Hope Harbor',
        ],
    ),
    "A5 Jerry's Cellar": EBF5RegionData(
        [],
        [
            "A5 Jerry's House",
        ],
    ),
    "A5 Jerry's House": EBF5RegionData(
        [],
        [
            "A5 Jerry's Cellar",
        ],
    ),
    'A6 Frozen Valley': EBF5RegionData(
        [
            location_names.CHEST_FROZEN_VALLEY_A6_ABOVE_ICE,
        ],
        [
            'A7 Frozen Valley E',
        ],
    ),
    'A7 Frozen Valley E': EBF5RegionData(
        [
            location_names.CHEST_FROZEN_VALLEY_A7_BOTTOM_RIGHT_HIDDEN,
        ],
        [
            'A6 Frozen Valley',
            'A7 Frozen Valley Water',
            'B7 Frozen Valley',
        ],
    ),
    'A7 Frozen Valley SW': EBF5RegionData(
        [],
        [
            'A7 Frozen Valley Water',
            'A8 Frozen Valley',
        ],
    ),
    'A7 Frozen Valley Water': EBF5RegionData(
        [],
        [
            'A7 Frozen Valley E',
            'A7 Frozen Valley SW',
        ],
    ),
    'A8 Arcade Room': EBF5RegionData(
        [
            location_names.CHEST_FROZEN_VALLEY_SPACE_ARCADE_LEFT,
        ],
        [
            'A8 Hidden Passage',
        ],
    ),
    'A8 Frozen Valley': EBF5RegionData(
        [
            location_names.CHEST_FROZEN_VALLEY_A8_ABOVE_ICE,
        ],
        [
            'A7 Frozen Valley SW',
            'A8 Hidden Passage',
            'A9 Frozen Valley',
            'B8 Frozen Valley',
        ],
    ),
    'A8 Hidden Passage': EBF5RegionData(
        [
            location_names.CHEST_FROZEN_VALLEY_UNDERGROUND_BOTTOM,
        ],
        [
            'A8 Arcade Room',
        ],
    ),
    'A9 Frozen Valley': EBF5RegionData(
        [
            location_names.CHEST_FROZEN_VALLEY_A9_BEHIND_MAMMOTH,
        ],
        [
            'A8 Frozen Valley',
            'B9 Frozen Valley',
        ],
    ),
    'B0 60 Medals Room': EBF5RegionData(
        [
            location_names.CHEST_GRAND_GALLERY_60_MEDALS_ROOM_BEHIND_ENEMY,
            location_names.CHEST_GRAND_GALLERY_60_MEDALS_ROOM_PUZZLE,
        ],
        None,
    ),
    'B0 70 Medals Room': EBF5RegionData(
        [
            location_names.CHEST_GRAND_GALLERY_70_MEDALS_ROOM_BOTTOM,
            location_names.CHEST_GRAND_GALLERY_70_MEDALS_ROOM_TOP,
        ],
        None,
    ),
    'B0 All Medals Room': EBF5RegionData(
        [],
        [
            'B0 Grand Gallery',
        ],
    ),
    'B0 Grand Gallery': EBF5RegionData(
        [],
        [
            'A0 Grand Gallery',
            'B0 60 Medals Room',
            'B0 70 Medals Room',
            'B0 All Medals Room',
            'B1 Grand Gallery',
            'C0 Grand Gallery',
        ],
    ),
    'B1 Grand Gallery': EBF5RegionData(
        [],
        [
            'B0 Grand Gallery',
            'B2 Hope Harbor',
        ],
    ),
    'B2 Glitch Area': EBF5RegionData(
        [
            location_names.CHEST_GLITCH_B2_BEHIND_BAT,
            location_names.CHEST_GLITCH_B2_BEHIND_BOULDER,
        ],
        None,
    ),
    'B2 Hope Harbor': EBF5RegionData(
        [],
        [
            'A2 Hope Harbor',
            'B1 Grand Gallery',
            'B2 Glitch Area',
            'B3 Wild Tropics',
            'C2 Hope Harbor',
        ],
    ),
    'B3 Arcade Room': EBF5RegionData(
        [
            location_names.CHEST_PHOENIX_ARCADE_BOTTOM_LEFT_0,
            location_names.CHEST_PHOENIX_ARCADE_BOTTOM_LEFT_2,
        ],
        [
            'C3 Wild Tropics',
        ],
    ),
    'B3 Deathly Hollows': EBF5RegionData(
        [
            location_names.CHEST_DEATHLY_HOLLOWS_LEFT_ROOM_PUZZLE,
        ],
        [
            'C3 Deathly Hollows',
        ],
    ),
    'B3 Wild Tropics': EBF5RegionData(
        [
            location_names.CHEST_WILD_TROPICS_MIDDLE_AREA_RIGHT_ENTRANCE_CHEST_RIGHT,
            location_names.CHEST_WILD_TROPICS_MIDDLE_AREA_SECRET_BUSH,
        ],
        [
            'A3 Wild Tropics',
            'B2 Hope Harbor',
            'B4 Wild Tropics',
            'C3 Wild Tropics',
        ],
    ),
    'B4 Deathly Hollows': EBF5RegionData(
        [
            location_names.CHEST_DEATHLY_HOLLOWS_TELPERION_REWARD_BOTTOM,
            location_names.CHEST_DEATHLY_HOLLOWS_TELPERION_REWARD_LOWER_LEFT,
            location_names.CHEST_DEATHLY_HOLLOWS_TELPERION_REWARD_TOP,
            location_names.CHEST_DEATHLY_HOLLOWS_TELPERION_ROOM_RIGHT,
        ],
        [
            'C3 Deathly Hollows',
        ],
    ),
    'B4 Wild Tropics': EBF5RegionData(
        [
            location_names.CHEST_WILD_TROPICS_ENTRANCE_TOP_RIGHT,
        ],
        [
            'A4 Wild Tropics',
            'B3 Wild Tropics',
            'B5 Hope Harbor',
            'C4 Hope Harbor',
        ],
    ),
    'B5 Hope Harbor': EBF5RegionData(
        [],
        [
            'A5 Hope Harbor',
            'B4 Wild Tropics',
            'B5 Hope Harbor Water',
            "B5 Matt's House",
            'C5 Hope Harbor',
        ],
    ),
    'B5 Hope Harbor Water': EBF5RegionData(
        [],
        [
            'B5 Hope Harbor',
            'C5 Hope Harbor Water',
        ],
    ),
    "B5 Matt's House": EBF5RegionData(
        [
            location_names.CHEST_MATTS_HOUSE_LEFT_SOCK_DRAWER,
            location_names.CHEST_MATTS_HOUSE_OTHER_ROOM,
            location_names.CHEST_MATTS_HOUSE_RIGHT_SOCK_DRAWER,
        ],
        [
            'B5 Hope Harbor',
        ],
    ),
    'B6 Rainbow River': EBF5RegionData(
        [
            # Technically a different screen, but reachable from B6
            location_names.CHEST_FROZEN_VALLEY_A6_RIGHT,
        ],
        [
            'B5 Hope Harbor Water',
            'B6 Rainbow River Land',
            'C6 Rainbow River',
        ],
    ),
    'B6 Rainbow River Land': EBF5RegionData(
        [],
        [
            'B6 Rainbow River',
            'C6 Rainbow River Land',
        ],
    ),
    'B7 Frozen Valley': EBF5RegionData(
        [
            location_names.CHEST_FROZEN_VALLEY_B7_BELOW_ICE,
            # Technically a different screen, but reachable from B7
            location_names.CHEST_RAINBOW_RIVER_STREAM_1_FROM_VALLEY,
        ],
        [
            'A7 Frozen Valley E',
            'B8 Frozen Valley',
        ],
    ),
    'B8 Frozen Valley': EBF5RegionData(
        [
            location_names.CHEST_FROZEN_VALLEY_B8_BLOCK_PUZZLE,
            location_names.CHEST_FROZEN_VALLEY_B8_TOP,
        ],
        [
            'A8 Frozen Valley',
            'B7 Frozen Valley',
            'B9 Frozen Valley',
            'C8 Frozen Valley',
        ],
    ),
    'B9 Frozen Valley': EBF5RegionData(
        [
            location_names.CHEST_FROZEN_VALLEY_B9_SPIKED_BOOTS,
        ],
        [
            'A9 Frozen Valley',
            'B8 Frozen Valley',
            'B9 Glitch Area',
            'C9 Frozen Valley',
        ],
    ),
    'B9 Glitch Area': EBF5RegionData(
        [
            location_names.CHEST_GLITCH_B9_BEHIND_DRAGON,
            location_names.CHEST_GLITCH_B9_FREE,
        ],
        None,
    ),
    'C0 40 Medals Room': EBF5RegionData(
        [
            location_names.CHEST_GRAND_GALLERY_40_MEDALS_ROOM_BEHIND_LEFT_ENEMY,
            location_names.CHEST_GRAND_GALLERY_40_MEDALS_ROOM_BEHIND_RIGHT_ENEMY,
        ],
        None,
    ),
    'C0 50 Medals Room': EBF5RegionData(
        [
            location_names.CHEST_GRAND_GALLERY_50_MEDALS_ROOM_BEHIND_LEFT_ENEMY,
            location_names.CHEST_GRAND_GALLERY_50_MEDALS_ROOM_BEHIND_RIGHT_ENEMY,
        ],
        None,
    ),
    'C0 80 Medals Room': EBF5RegionData(
        [
            location_names.CHEST_GRAND_GALLERY_80_MEDALS_ROOM,
        ],
        None,
    ),
    'C0 Grand Gallery': EBF5RegionData(
        [
            location_names.CHEST_GRAND_GALLERY_RIGHT_BOTTOM_KEY,
            location_names.CHEST_GRAND_GALLERY_RIGHT_MIDDLE_KEY,
            location_names.CHEST_GRAND_GALLERY_RIGHT_TOP_KEY,
        ],
        [
            'B0 Grand Gallery',
            'C0 40 Medals Room',
            'C0 50 Medals Room',
            'C0 80 Medals Room',
            'C1 Grand Gallery E',
            'C1 Grand Gallery W',
        ],
    ),
    'C1 Grand Gallery E': EBF5RegionData(
        [
            location_names.CHEST_GRAND_GALLERY_RIGHT_MAZE_ANGEL_STATUE_LEFT,
            location_names.CHEST_GRAND_GALLERY_RIGHT_MAZE_ANGEL_STATUE_RIGHT,
        ],
        None,
    ),
    'C1 Grand Gallery W': EBF5RegionData(
        [
            # Technically a different screen, but reachable from C1
            location_names.CHEST_GRAND_GALLERY_ENTRANCE,
            location_names.CHEST_GRAND_GALLERY_RIGHT_MAZE_BEHIND_ENEMY_LEFT,
        ],
        [
            'C2 Hope Harbor',
        ],
    ),
    'C11 The Great Sea': EBF5RegionData(
        [],
        [
            'C12 The Great Sea',
            'D11 The Great Sea',
        ],
    ),
    'C12 The Great Sea': EBF5RegionData(
        [],
        [
            'C11 The Great Sea',
            'D12 The Great Sea',
        ],
    ),
    'C13 Data Bunker': EBF5RegionData(
        [
            location_names.CHEST_DATA_BUNKER_LOWER_EBF1AND2_REWARD,
            location_names.CHEST_DATA_BUNKER_LOWER_EBF3AND4_REWARD,
        ],
        [
            'C14 Data Bunker',
        ],
    ),
    'C14 Data Bunker': EBF5RegionData(
        [
            location_names.CHEST_DATA_BUNKER_MIDDLE_BEES_REWARD_0,
            location_names.CHEST_DATA_BUNKER_MIDDLE_BEES_REWARD_1,
            location_names.CHEST_DATA_BUNKER_MIDDLE_CLAYS_REWARD_0,
            location_names.CHEST_DATA_BUNKER_MIDDLE_CLAYS_REWARD_1,
            location_names.CHEST_DATA_BUNKER_MIDDLE_CRYSTALS_REWARD_0,
            location_names.CHEST_DATA_BUNKER_MIDDLE_CRYSTALS_REWARD_1,
            location_names.CHEST_DATA_BUNKER_MIDDLE_FLOWERS_REWARD_0,
            location_names.CHEST_DATA_BUNKER_MIDDLE_FLOWERS_REWARD_2,
            location_names.CHEST_DATA_BUNKER_MIDDLE_SLIMES_REWARD_0,
            location_names.CHEST_DATA_BUNKER_MIDDLE_SLIMES_REWARD_2,
            location_names.CHEST_DATA_BUNKER_MIDDLE_SLINGERS_REWARD_0,
            location_names.CHEST_DATA_BUNKER_MIDDLE_SLINGERS_REWARD_2,
            location_names.CHEST_DATA_BUNKER_MIDDLE_TREES_REWARD_0,
            location_names.CHEST_DATA_BUNKER_MIDDLE_TREES_REWARD_1,
            location_names.CHEST_DATA_BUNKER_MIDDLE_TURTLES_REWARD_0,
            location_names.CHEST_DATA_BUNKER_MIDDLE_TURTLES_REWARD_2,
        ],
        [
            'C13 Data Bunker',
            'C15 Data Bunker',
        ],
    ),
    'C15 Data Bunker': EBF5RegionData(
        [
            location_names.CHEST_DATA_BUNKER_UPPER_CABINET,
        ],
        [
            'C14 Data Bunker',
        ],
    ),
    'C15 The Great Sea': EBF5RegionData(
        [],
        [
            'C15 Data Bunker',
            'D15 The Great Sea',
        ],
    ),
    'C2 Arcade Room': EBF5RegionData(
        [
            location_names.CHEST_HOPE_HARBOR_ARCADE_BOTTOM_LEFT,
            location_names.CHEST_HOPE_HARBOR_ARCADE_LEFT_0,
            location_names.CHEST_HOPE_HARBOR_ARCADE_LEFT_1,
        ],
        [
            'C2 Hope Harbor',
        ],
    ),
    'C2 Basement': EBF5RegionData(
        [],
        [
            'C2 Equipment Shop Back',
        ],
    ),
    'C2 Deathly Hollows': EBF5RegionData(
        [
            location_names.CHEST_DEATHLY_HOLLOWS_TOP_ROOM_PUZZLE,
        ],
        [
            'C3 Deathly Hollows',
        ],
    ),
    'C2 Equipment Shop': EBF5RegionData(
        [],
        [
            'C2 Hope Harbor',
            'C2 Kitchen',
        ],
    ),
    'C2 Equipment Shop Back': EBF5RegionData(
        [],
        [
            'C2 Basement',
            'C2 Hope Harbor',
        ],
    ),
    'C2 Hope Harbor': EBF5RegionData(
        [
            location_names.CHEST_WILD_TROPICS_OUTSIDE_KITCHEN_HIDDEN,
        ],
        [
            'B2 Hope Harbor',
            'C1 Grand Gallery W',
            'C2 Arcade Room',
            'C2 Equipment Shop',
            'C2 Equipment Shop Back',
            'C2 Kitchen',
            'C3 Wild Tropics',
            'D2 Hope Harbor W',
        ],
    ),
    'C2 Kitchen': EBF5RegionData(
        [],
        [
            'C2 Equipment Shop',
        ],
    ),
    'C3 Deathly Hollows': EBF5RegionData(
        [],
        [
            'B3 Deathly Hollows',
            'B4 Deathly Hollows',
            'C2 Deathly Hollows',
            'C4 Deathly Hollows',
            'D2 Deathly Hollows',
            'D3 Deathly Hollows',
        ],
    ),
    'C3 Dragon Armor Cave': EBF5RegionData(
        [
            location_names.CHEST_DRAGON_ARMOR_CAVE_BEHIND_ENEMY_LEFT,
            location_names.CHEST_DRAGON_ARMOR_CAVE_BEHIND_ENEMY_RIGHT,
            location_names.CHEST_DRAGON_ARMOR_CAVE_CENTER,
        ],
        [
            'C3 Wild Tropics',
        ],
    ),
    "C3 Indy's Cave": EBF5RegionData(
        [
            location_names.CHEST_INDYS_CAVE_BLOCK_PUZZLE_BOTTOM,
            location_names.CHEST_INDYS_CAVE_BLOCK_PUZZLE_TOP,
        ],
        None,
    ),
    'C3 Wild Tropics': EBF5RegionData(
        [],
        [
            'B3 Arcade Room',
            'B3 Wild Tropics',
            'C2 Hope Harbor',
            'C3 Dragon Armor Cave',
            "C3 Indy's Cave",
            'D3 Hope Harbor',
        ],
    ),
    'C4 Deathly Hollows': EBF5RegionData(
        [
            location_names.CHEST_DEATHLY_HOLLOWS_BOTTOM_ROOM_SPIKES,
        ],
        [
            'C3 Deathly Hollows',
        ],
    ),
    'C4 Food Shop': EBF5RegionData(
        [],
        [
            'C4 Food Shop 1st Floor',
        ],
    ),
    'C4 Food Shop 1st Floor': EBF5RegionData(
        [],
        None,
    ),
    'C4 Hope Harbor': EBF5RegionData(
        [],
        [
            'B4 Wild Tropics',
            'C4 Food Shop',
            'C4 Material Shop',
            'C5 Hope Harbor',
        ],
    ),
    'C4 Material Shop': EBF5RegionData(
        [],
        [
            'C4 Hope Harbor',
        ],
    ),
    'C5 Hope Harbor': EBF5RegionData(
        [],
        [
            'B5 Hope Harbor',
            'C4 Hope Harbor',
            'C5 Hope Harbor Water',
        ],
    ),
    'C5 Hope Harbor Water': EBF5RegionData(
        [],
        [
            'B5 Hope Harbor Water',
            'C5 Hope Harbor',
            'D5 Hope Harbor Water',
        ],
    ),
    'C6 Rainbow River': EBF5RegionData(
        [],
        [
            'B6 Rainbow River',
            'C6 Rainbow River Land',
            'D6 Rainbow River',
        ],
    ),
    'C6 Rainbow River Land': EBF5RegionData(
        [
            location_names.CHEST_RAINBOW_RIVER_STREAM_2_ENEMY,
            location_names.CHEST_RAINBOW_RIVER_STREAM_2_SECRET,
        ],
        [
            'B6 Rainbow River Land',
            'C6 Rainbow River',
            'C7 Frozen Valley',
            'C7 Frozen Valley Ice',
        ],
    ),
    'C7 Frozen Valley': EBF5RegionData(
        [],
        [
            'C7 Frozen Valley Ice',
            'C8 Frozen Valley',
        ],
    ),
    'C7 Frozen Valley Ice': EBF5RegionData(
        [
            location_names.CHEST_FROZEN_VALLEY_C7_TOP_LEFT,
        ],
        [
            'C6 Rainbow River Land',
            'C7 Frozen Valley',
        ],
    ),
    'C8 Frozen Valley': EBF5RegionData(
        [
            location_names.CHEST_FROZEN_VALLEY_C8_BOTTOM_LEFT_HIDDEN,
            location_names.CHEST_FROZEN_VALLEY_C8_TENT,
        ],
        [
            'B8 Frozen Valley',
            'C7 Frozen Valley',
            'C9 Frozen Valley',
        ],
    ),
    'C9 Frozen Valley': EBF5RegionData(
        [],
        [
            'B9 Frozen Valley',
            'C8 Frozen Valley',
            'C9 Frozen Valley Water',
        ],
    ),
    'C9 Frozen Valley Water': EBF5RegionData(
        [
            location_names.CHEST_FROZEN_VALLEY_C9_POSEIDON_REWARD_1,
            location_names.CHEST_FROZEN_VALLEY_C9_POSEIDON_REWARD_2,
            location_names.CHEST_FROZEN_VALLEY_C9_POSEIDON_REWARD_3,
            location_names.CHEST_FROZEN_VALLEY_C9_POSEIDON_REWARD_4,
        ],
        [
            'C9 Frozen Valley',
            'D9 Redpine Town Water',
        ],
    ),
    'D0 Crystal Caverns': EBF5RegionData(
        [],
        [
            'D1 Crystal Caverns',
            'E0 Crystal Caverns',
        ],
    ),
    'D0 Forgotten Ruins': EBF5RegionData(
        [
            location_names.CHEST_FORGOTTEN_RUINS_FLOWER_ROOM_CODE_1,
            location_names.CHEST_FORGOTTEN_RUINS_FLOWER_ROOM_CODE_2,
            location_names.CHEST_FORGOTTEN_RUINS_FLOWER_ROOM_CODE_4,
            location_names.CHEST_FORGOTTEN_RUINS_FLOWER_ROOM_TOP_LEFT,
            location_names.CHEST_FORGOTTEN_RUINS_FLOWER_ROOM_WINGED_BOOTS,
        ],
        [
            'D1 Forgotten Ruins NW',
            'E0 Forgotten Ruins W',
        ],
    ),
    'D1 Crystal Caverns': EBF5RegionData(
        [
            location_names.CHEST_CRYSTAL_CAVERNS_VULCAN_REWARD_LOWER_0,
            location_names.CHEST_CRYSTAL_CAVERNS_VULCAN_REWARD_UPPER_0,
            location_names.CHEST_CRYSTAL_CAVERNS_VULCAN_REWARD_UPPER_1,
            location_names.CHEST_CRYSTAL_CAVERNS_VULCAN_ROOM_SECRET_ENTRANCE,
        ],
        [
            'D0 Crystal Caverns',
        ],
    ),
    'D1 Forgotten Ruins': EBF5RegionData(
        [
            location_names.CHEST_FORGOTTEN_RUINS_ENTRANCE_TOP,
        ],
        [
            'D1 Forgotten Ruins NW',
            'D2 Hope Harbor E',
            'E1 Forgotten Ruins S',
        ],
    ),
    'D1 Forgotten Ruins NW': EBF5RegionData(
        [],
        [
            'D0 Forgotten Ruins',
            'D1 Forgotten Ruins',
        ],
    ),
    'D1 Freezeflame Dungeon': EBF5RegionData(
        [
            location_names.CHEST_FREEZEFLAME_DUNGEON_ICE_SLIDE_PUZZLE_ROOM,
        ],
        [
            'D2 Freezeflame Dungeon',
            'E1 Freezeflame Dungeon W',
        ],
    ),
    'D10 The Great Sea': EBF5RegionData(
        [],
        [
            'D11 The Great Sea',
            'D9 Redpine Town Water',
        ],
    ),
    'D11 The Great Sea': EBF5RegionData(
        [],
        [
            'C11 The Great Sea',
            'D10 The Great Sea',
        ],
    ),
    'D12 The Great Sea': EBF5RegionData(
        [],
        [
            'C12 The Great Sea',
            'E12 The Great Sea',
        ],
    ),
    'D13 The Great Sea': EBF5RegionData(
        [],
        [
            'D14 The Great Sea',
            'E13 The Great Sea',
        ],
    ),
    'D14 Arcade Room': EBF5RegionData(
        [
            location_names.CHEST_THE_SEA_ARCADE_HIDDEN,
            location_names.CHEST_THE_SEA_ARCADE_REWARD_0,
            location_names.CHEST_THE_SEA_ARCADE_REWARD_1,
        ],
        [
            'D14 The Great Sea Island',
        ],
    ),
    'D14 The Great Sea': EBF5RegionData(
        [],
        [
            'D13 The Great Sea',
            'D14 The Great Sea Island',
            'D15 The Great Sea',
        ],
    ),
    'D14 The Great Sea Island': EBF5RegionData(
        [],
        [
            'D14 Arcade Room',
            'D14 The Great Sea',
        ],
    ),
    'D15 The Great Sea': EBF5RegionData(
        [],
        [
            'C15 The Great Sea',
            'D14 The Great Sea',
            'D15 The Great Sea Island',
            'E15 The Great Sea',
        ],
    ),
    'D15 The Great Sea Island': EBF5RegionData(
        [],
        [
            'D15 The Great Sea',
        ],
    ),
    'D2 Deathly Hollows': EBF5RegionData(
        [
            location_names.CHEST_DEATHLY_HOLLOWS_ENTRANCE_CENTER_HIDDEN,
        ],
        [
            'C3 Deathly Hollows',
        ],
    ),
    'D2 Deathly Hollows Start': EBF5RegionData(
        [],
        [
            'D2 Deathly Hollows',
            'D2 Hope Harbor E',
        ],
    ),
    'D2 Freezeflame Dungeon': EBF5RegionData(
        [
            location_names.CHEST_FREEZEFLAME_DUNGEON_ICE_BLOCK_PUZZLE_ROOM,
        ],
        [
            'D1 Freezeflame Dungeon',
            'E2 Freezeflame Dungeon',
        ],
    ),
    'D2 Hope Harbor E': EBF5RegionData(
        [
            location_names.CHEST_HOPE_HARBOR_AFTER_LAURELIN_MIDDLE,
            location_names.CHEST_HOPE_HARBOR_AFTER_LAURELIN_RIGHT,
        ],
        [
            'D1 Forgotten Ruins',
            'D2 Deathly Hollows Start',
            'D2 Hope Harbor Water',
            'E2 Mystic Woods W',
        ],
    ),
    'D2 Hope Harbor W': EBF5RegionData(
        [
            location_names.CHEST_HOPE_HARBOR_EAST_COAST_1_ENEMY,
        ],
        [
            'C2 Hope Harbor',
            'D2 Hope Harbor Water',
            'D3 Hope Harbor',
        ],
    ),
    'D2 Hope Harbor Water': EBF5RegionData(
        [],
        [
            'D2 Hope Harbor E',
            'D2 Hope Harbor W',
        ],
    ),
    'D3 Deathly Hollows': EBF5RegionData(
        [
            location_names.CHEST_DEATHLY_HOLLOWS_RIGHT_ROOM_LEFT_CODE,
            location_names.CHEST_DEATHLY_HOLLOWS_RIGHT_ROOM_RIGHT_CODE,
        ],
        [
            'C3 Deathly Hollows',
        ],
    ),
    'D3 Hope Harbor': EBF5RegionData(
        [
            location_names.CHEST_HOPE_HARBOR_EAST_COAST_2_BEHIND_TENT,
            location_names.CHEST_HOPE_HARBOR_EAST_COAST_2_BOTTOM_ENEMY,
            location_names.CHEST_HOPE_HARBOR_EAST_COAST_2_TOP_ENEMY,
        ],
        [
            'C3 Wild Tropics',
            'D2 Hope Harbor W',
            'D4 Hope Harbor',
        ],
    ),
    'D4 Hope Harbor': EBF5RegionData(
        [],
        [
            'C4 Hope Harbor',
            'D3 Hope Harbor',
            'D4 Hope Harbor Water',
            'D5 Hope Harbor',
            "E4 No Man's Land NW",
        ],
    ),
    'D4 Hope Harbor Cave Chest': EBF5RegionData(
        [
            location_names.CHEST_HOPE_HARBOR_EAST_COAST_3_BEHIND_ENEMY,
        ],
        [
            'D4 Ice Cave',
        ],
    ),
    'D4 Hope Harbor Water': EBF5RegionData(
        [],
        [
            'D4 Hope Harbor',
            "E4 No Man's Land Water",
        ],
    ),
    'D4 Ice Cave': EBF5RegionData(
        [
            location_names.CHEST_ICE_CAVE_ROOM_2_BEHIND_ENEMY,
        ],
        [
            'D4 Hope Harbor Cave Chest',
            'D5 Ice Cave',
            'E3 Ice Cave',
        ],
    ),
    'D5 Hope Harbor': EBF5RegionData(
        [
            location_names.CHEST_HOPE_HARBOR_BEHIND_ICE_CAVE,
        ],
        [
            'D4 Hope Harbor',
            'D5 Hope Harbor Cave Entrance',
            'D5 Hope Harbor Water',
        ],
    ),
    'D5 Hope Harbor Cave Entrance': EBF5RegionData(
        [
            location_names.CHEST_HOPE_HARBOR_OUTSIDE_ICE_CAVE_LEFT,
            location_names.CHEST_HOPE_HARBOR_OUTSIDE_ICE_CAVE_MIDDLE,
        ],
        [
            'D5 Hope Harbor',
            'D5 Ice Cave',
        ],
    ),
    'D5 Hope Harbor Water': EBF5RegionData(
        [],
        [
            'C5 Hope Harbor Water',
            'D5 Hope Harbor',
            'D6 Rainbow River',
            "E5 No Man's Land Water",
        ],
    ),
    'D5 Ice Cave': EBF5RegionData(
        [],
        [
            'D4 Ice Cave',
            'D5 Hope Harbor Cave Entrance',
        ],
    ),
    'D6 Rainbow River': EBF5RegionData(
        [],
        [
            'C6 Rainbow River',
            'D5 Hope Harbor Water',
            'D6 Rainbow River S',
            'E6 Rainbow River',
        ],
    ),
    'D6 Rainbow River S': EBF5RegionData(
        [
            location_names.CHEST_RAINBOW_RIVER_STREAM_3,
        ],
        [
            'D6 Rainbow River',
            'D7 Redpine Town',
        ],
    ),
    'D7 Food Shop': EBF5RegionData(
        [],
        None,
    ),
    'D7 Redpine Town': EBF5RegionData(
        [],
        [
            'C7 Frozen Valley Ice',
            'D6 Rainbow River S',
            'D7 Food Shop',
            'D7 Steroid Shop',
            'D8 Redpine Town',
            'E7 Redpine Town',
        ],
    ),
    'D7 Steroid Shop': EBF5RegionData(
        [],
        [
            'D7 Redpine Town',
        ],
    ),
    'D7 The Void': EBF5RegionData(
        [
            location_names.CHEST_THE_VOID_REWARD_LEFT,
            location_names.CHEST_THE_VOID_REWARD_RIGHT,
            location_names.CHEST_THE_VOID_ROCKS_RIGHT,
        ],
        [
            'D8 The Void',
        ],
    ),
    'D8 Equipment Shop': EBF5RegionData(
        [
            location_names.CHEST_REDPINE_EQUIP_SHOP_BEHIND_LEFT_COUNTER,
            location_names.CHEST_REDPINE_EQUIP_SHOP_BEHIND_RIGHT_COUNTER,
        ],
        [
            'D8 Redpine Town',
        ],
    ),
    'D8 Redpine Town': EBF5RegionData(
        [],
        [
            'D7 Redpine Town',
            'D8 Equipment Shop',
            'D8 The Void',
            'D9 Redpine Town',
            'E8 Redpine Town',
        ],
    ),
    'D8 The Void': EBF5RegionData(
        [],
        [
            'D7 The Void',
        ],
    ),
    'D9 Redpine Town': EBF5RegionData(
        [],
        [
            'D8 Redpine Town',
            'D9 Redpine Town Water',
            'E9 Redpine Town',
        ],
    ),
    'D9 Redpine Town Water': EBF5RegionData(
        [],
        [
            'C9 Frozen Valley Water',
            'D10 The Great Sea',
            'D9 Redpine Town',
        ],
    ),
    'E0 Crystal Caverns': EBF5RegionData(
        [
            location_names.CHEST_CRYSTAL_CAVERNS_LEFT_2_BOTTOM_HIDDEN,
            location_names.CHEST_CRYSTAL_CAVERNS_LEFT_2_PUZZLE_REWARD_LEFT,
        ],
        [
            'D0 Crystal Caverns',
            'E9 Crystal Caverns',
        ],
    ),
    'E0 Forgotten Ruins E': EBF5RegionData(
        [
            location_names.CHEST_FORGOTTEN_RUINS_TEMPLE_ENTRANCE_TOP_HIDDEN,
        ],
        [
            'E0 Forgotten Temple',
            'E1 Forgotten Ruins NE',
        ],
    ),
    'E0 Forgotten Ruins W': EBF5RegionData(
        [
            location_names.CHEST_FORGOTTEN_RUINS_TEMPLE_ENTRANCE_TOP_LEFT,
        ],
        [
            'D0 Forgotten Ruins',
            'E1 Forgotten Ruins NW',
        ],
    ),
    'E0 Forgotten Temple': EBF5RegionData(
        [
            location_names.CHEST_FORGOTTEN_RUINS_TEMPLE_BOTTOM_LEFT_LOCKED,
            location_names.CHEST_FORGOTTEN_RUINS_TEMPLE_BOTTOM_RIGHT_LOCKED,
            location_names.CHEST_FORGOTTEN_RUINS_TEMPLE_TOP_LEFT_LOCKED,
            location_names.CHEST_FORGOTTEN_RUINS_TEMPLE_TOP_RIGHT_LOCKED,
        ],
        [
            'E0 Forgotten Ruins E',
            'E1 Secret World',
        ],
    ),
    'E0 Freezeflame Dungeon': EBF5RegionData(
        [
            location_names.CHEST_FREEZEFLAME_DUNGEON_BOSS_ROOM_FIRE_BOTTOM,
            location_names.CHEST_FREEZEFLAME_DUNGEON_BOSS_ROOM_FIRE_MIDDLE,
            location_names.CHEST_FREEZEFLAME_DUNGEON_BOSS_ROOM_FIRE_TOP,
            location_names.CHEST_FREEZEFLAME_DUNGEON_BOSS_ROOM_ICE_TOP,
        ],
        [
            'E1 Freezeflame Dungeon',
        ],
    ),
    'E0 Secret World': EBF5RegionData(
        [
            location_names.CHEST_AFTER_SNOWFLAKE_LEFT,
            location_names.CHEST_AFTER_SNOWFLAKE_RIGHT,
        ],
        [
            'E1 Secret World',
        ],
    ),
    'E1 Forgotten Ruins NE': EBF5RegionData(
        [],
        [
            'E0 Forgotten Ruins E',
            'E1 Forgotten Ruins NW',
        ],
    ),
    'E1 Forgotten Ruins NW': EBF5RegionData(
        [],
        [
            'D1 Forgotten Ruins',
            'E0 Forgotten Ruins W',
            'E1 Forgotten Ruins NE',
        ],
    ),
    'E1 Forgotten Ruins S': EBF5RegionData(
        [],
        [
            'D1 Forgotten Ruins',
        ],
    ),
    'E1 Freezeflame Dungeon': EBF5RegionData(
        [],
        [
            'E0 Freezeflame Dungeon',
            'E2 Freezeflame Dungeon',
        ],
    ),
    'E1 Freezeflame Dungeon E': EBF5RegionData(
        [],
        [
            'F1 Freezeflame Dungeon',
        ],
    ),
    'E1 Freezeflame Dungeon W': EBF5RegionData(
        [],
        [
            'D1 Freezeflame Dungeon',
        ],
    ),
    'E1 Secret World': EBF5RegionData(
        [],
        [
            'E0 Forgotten Temple',
            'E0 Secret World',
        ],
    ),
    'E11 The Great Sea': EBF5RegionData(
        [
            location_names.CHEST_THE_SEA_SECRET_ROOM_WAIT,
        ],
        [
            'E12 The Great Sea',
        ],
    ),
    'E12 The Great Sea': EBF5RegionData(
        [],
        [
            'D12 The Great Sea',
            'E11 The Great Sea',
            'E13 The Great Sea',
        ],
    ),
    'E13 The Great Sea': EBF5RegionData(
        [],
        [
            'D13 The Great Sea',
            'E12 The Great Sea',
        ],
    ),
    'E14 Battle Arena': EBF5RegionData(
        [
            location_names.CHEST_BATTLE_ARENA_ANNA_REWARD,
            location_names.CHEST_BATTLE_ARENA_LANCE_REWARD,
            location_names.CHEST_BATTLE_ARENA_MATT_REWARD,
            location_names.CHEST_BATTLE_ARENA_NATALIE_REWARD,
            location_names.CHEST_BATTLE_ARENA_NOLEGS_REWARD,
        ],
        [
            'E15 Battle Arena',
        ],
    ),
    'E15 Battle Arena': EBF5RegionData(
        [
            location_names.CHEST_BATTLE_ARENA_ENTRANCE_LEFT_REWARD,
            location_names.CHEST_BATTLE_ARENA_ENTRANCE_RIGHT_REWARD,
        ],
        [
            'E14 Battle Arena',
        ],
    ),
    'E15 The Great Sea': EBF5RegionData(
        [],
        [
            'D15 The Great Sea',
            'E15 Battle Arena',
        ],
    ),
    'E2 Freezeflame Dungeon': EBF5RegionData(
        [
            location_names.CHEST_FREEZEFLAME_DUNGEON_BEHIND_ENEMY_LEFT,
            location_names.CHEST_FREEZEFLAME_DUNGEON_BEHIND_ENEMY_RIGHT,
        ],
        [
            'D2 Freezeflame Dungeon',
            'E1 Freezeflame Dungeon',
            'E3 Ice Cave',
            'F2 Freezeflame Dungeon',
        ],
    ),
    'E2 Mystic Woods E': EBF5RegionData(
        [],
        [
            'E2 Mystic Woods W',
            'F2 Mystic Woods',
        ],
    ),
    'E2 Mystic Woods W': EBF5RegionData(
        [
            location_names.CHEST_MYSTIC_WOODS_E2_ABOVE_LAURELIN,
        ],
        [
            'D2 Hope Harbor E',
            'E2 Mystic Woods E',
        ],
    ),
    'E3 Ice Cave': EBF5RegionData(
        [
            location_names.CHEST_ICE_CAVE_ROOM_3_BEHIND_ENEMY,
        ],
        [
            'D4 Ice Cave',
            'E2 Freezeflame Dungeon',
            "E3 No Man's Land",
        ],
    ),
    'E3 Iron Fortress': EBF5RegionData(
        [
            location_names.CHEST_IRON_FORTRESS_SUB_ENTRANCE,
            location_names.CHEST_IRON_FORTRESS_SUB_ENTRANCE_MAGNET,
        ],
        [
            "E3 No Man's Land",
        ],
    ),
    'E3 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'E4 Mineshaft Maze',
            'F3 Mineshaft Maze',
            'M3 Mineshaft Maze',
        ],
    ),
    "E3 No Man's Land": EBF5RegionData(
        [],
        [
            'E3 Ice Cave',
            "E4 No Man's Land",
        ],
    ),
    "E3 No Man's Land SW": EBF5RegionData(
        [
            location_names.CHEST_NO_MANS_LAND_HARBOR_SECRET,
        ],
        [
            "E4 No Man's Land NW",
        ],
    ),
    'E4 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'E3 Mineshaft Maze',
        ],
    ),
    "E4 No Man's Land": EBF5RegionData(
        [
            location_names.CHEST_NO_MANS_LAND_HARBOR_BEHIND_ENEMY,
        ],
        [
            "E3 No Man's Land",
            "E4 No Man's Land NW",
            "E4 No Man's Land Water",
            "E5 No Man's Land",
        ],
    ),
    "E4 No Man's Land NW": EBF5RegionData(
        [],
        [
            'D4 Hope Harbor',
            "E3 No Man's Land SW",
        ],
    ),
    "E4 No Man's Land Water": EBF5RegionData(
        [],
        [
            'D4 Hope Harbor Water',
            "E4 No Man's Land",
            "E5 No Man's Land Water",
        ],
    ),
    'E5 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'F5 Mineshaft Maze',
        ],
    ),
    "E5 No Man's Land": EBF5RegionData(
        [
            location_names.CHEST_NO_MANS_LAND_SOUTH_WEST_BEHIND_ENEMY,
        ],
        [
            "E4 No Man's Land",
            "E5 No Man's Land Water",
            "F5 No Man's Land",
        ],
    ),
    "E5 No Man's Land Water": EBF5RegionData(
        [],
        [
            'D5 Hope Harbor Water',
            "E4 No Man's Land Water",
            "E5 No Man's Land",
            'E6 Rainbow River',
        ],
    ),
    'E6 Rainbow River': EBF5RegionData(
        [],
        [
            'D6 Rainbow River',
            "E5 No Man's Land Water",
            'F6 Rainbow River',
        ],
    ),
    'E6 Rainbow River S': EBF5RegionData(
        [],
        [
            'E6 Rainbow River',
            'E7 Redpine Town',
        ],
    ),
    'E7 Basement': EBF5RegionData(
        [],
        [
            'E7 Mausoleum',
        ],
    ),
    'E7 Mausoleum': EBF5RegionData(
        [
            location_names.CHEST_REDPINE_MAUSOLEUM_BOTTOM_LEFT,
        ],
        [
            'E7 Basement',
            'E7 Redpine Town',
        ],
    ),
    'E7 Redpine Town': EBF5RegionData(
        [],
        [
            'D7 Redpine Town',
            'E6 Rainbow River S',
            'E7 Mausoleum',
            'E8 Redpine Town',
            'F7 Redpine Town',
        ],
    ),
    'E8 Redpine Town': EBF5RegionData(
        [
            location_names.CHEST_REDPINE_LOWER_GRAVEYARD_TOP_RIGHT,
        ],
        [
            'D8 Redpine Town',
            'E7 Redpine Town',
            'E9 Redpine Town',
            'F8 Redpine Town',
        ],
    ),
    'E9 Crystal Caverns': EBF5RegionData(
        [
            location_names.CHEST_CRYSTAL_CAVERNS_LEFT_1_PUZZLE_REWARD_RIGHT,
        ],
        [
            'E0 Crystal Caverns',
            'F9 Crystal Caverns',
        ],
    ),
    'E9 Redpine Town': EBF5RegionData(
        [
            location_names.CHEST_REDPINE_ROKUS_HOUSE_BOTTOM_RIGHT,
        ],
        [
            'D9 Redpine Town',
            'E8 Redpine Town',
            'F9 Redpine Town',
        ],
    ),
    'F0 Inside The Tree': EBF5RegionData(
        [
            location_names.CHEST_MYSTIC_WOODS_LEFT_TREE_UPPER_HIDDEN_LEFT,
            location_names.CHEST_MYSTIC_WOODS_LEFT_TREE_UPPER_HIDDEN_RIGHT,
        ],
        [
            'F0 Mystic Woods W',
            'F1 Inside The Tree',
        ],
    ),
    'F0 Mystic Woods': EBF5RegionData(
        [
            location_names.CHEST_MYSTIC_WOODS_F0_TOP_RIGHT_HIDDEN,
        ],
        [
            'F0 Mystic Woods W',
            'G0 Mystic Woods',
        ],
    ),
    'F0 Mystic Woods W': EBF5RegionData(
        [
            location_names.CHEST_MYSTIC_WOODS_F0_STEPLADDER,
        ],
        [
            'F0 Inside The Tree',
            'F0 Mystic Woods',
        ],
    ),
    'F1 Arcade Room': EBF5RegionData(
        [
            location_names.CHEST_MYSTIC_WOODS_ARCADE_REWARD_CHEST,
        ],
        [
            'F1 Mystic Woods',
        ],
    ),
    'F1 Freezeflame Dungeon': EBF5RegionData(
        [
            location_names.CHEST_FREEZEFLAME_DUNGEON_FIRE_COMBAT_ROOM_LAST,
        ],
        [
            'E1 Freezeflame Dungeon E',
            'F2 Freezeflame Dungeon',
        ],
    ),
    'F1 Hidden Passage': EBF5RegionData(
        [],
        None,
    ),
    'F1 Inside The Tree': EBF5RegionData(
        [
            location_names.CHEST_MYSTIC_WOODS_LEFT_TREE_LOWER_SPIKES,
        ],
        [
            'F0 Inside The Tree',
            'F1 Mystic Woods',
        ],
    ),
    'F1 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'F2 Mineshaft Maze',
        ],
    ),
    'F1 Mystic Woods': EBF5RegionData(
        [
            location_names.CHEST_MYSTIC_WOODS_F1_PUZZLE_RIGHT,
            location_names.CHEST_MYSTIC_WOODS_F1_SECRET_CODE,
        ],
        [
            'F1 Arcade Room',
            'F1 Hidden Passage',
            'F1 Inside The Tree',
            'F2 Mystic Woods',
            'G1 Mystic Woods',
        ],
    ),
    'F2 Freezeflame Dungeon': EBF5RegionData(
        [
            location_names.CHEST_FREEZEFLAME_DUNGEON_FIRE_BLOCK_PUZZLE_ROOM,
        ],
        [
            'E2 Freezeflame Dungeon',
            'F1 Freezeflame Dungeon',
        ],
    ),
    'F2 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'F1 Mineshaft Maze',
            'F3 Mineshaft Maze',
        ],
    ),
    'F2 Mystic Woods': EBF5RegionData(
        [
            location_names.CHEST_MYSTIC_WOODS_F2_TOP_RIGHT,
        ],
        [
            'E2 Mystic Woods E',
            'F1 Mystic Woods',
            'G2 Mystic Woods',
        ],
    ),
    'F3 Iron Fortress': EBF5RegionData(
        [
            location_names.CHEST_IRON_FORTRESS_SUB_EXIT_BEHIND_ENEMY,
            location_names.CHEST_IRON_FORTRESS_SUB_EXIT_LADDER,
            location_names.CHEST_IRON_FORTRESS_SUB_EXIT_LEO_TOILET,
        ],
        [
            'E3 Iron Fortress',
            'F4 Iron Fortress',
            'G3 Iron Fortress',
        ],
    ),
    'F3 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'E3 Mineshaft Maze',
            'F2 Mineshaft Maze',
            'F4 Mineshaft Maze',
            'G3 Mineshaft Maze',
        ],
    ),
    'F4 Iron Fortress': EBF5RegionData(
        [
            location_names.CHEST_IRON_FORTRESS_STORAGE_ROOM_BOTTOM_LEFT,
            location_names.CHEST_IRON_FORTRESS_STORAGE_ROOM_PAINTING,
            location_names.CHEST_IRON_FORTRESS_STORAGE_ROOM_PUZZLE,
        ],
        [
            'F3 Iron Fortress',
            'G4 Iron Fortress',
        ],
    ),
    'F4 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'F3 Mineshaft Maze',
            'F5 Mineshaft Maze',
            'G4 Mineshaft Maze',
        ],
    ),
    'F5 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'E5 Mineshaft Maze',
            'F4 Mineshaft Maze',
            'F6 Mineshaft Maze',
        ],
    ),
    "F5 No Man's Land": EBF5RegionData(
        [],
        [
            "E5 No Man's Land",
            'F6 Rainbow River NE',
            "G5 No Man's Land",
        ],
    ),
    'F6 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'F5 Mineshaft Maze',
            'G6 Mineshaft Maze',
        ],
    ),
    'F6 Rainbow River': EBF5RegionData(
        [
            location_names.CHEST_RAINBOW_RIVER_STREAM_5_BOTTOM,
            location_names.CHEST_RAINBOW_RIVER_STREAM_5_RIGHT,
        ],
        [
            'E6 Rainbow River',
            'G6 Rainbow River',
        ],
    ),
    'F6 Rainbow River NE': EBF5RegionData(
        [],
        [
            "F5 No Man's Land",
            'G6 Rainbow River NW',
        ],
    ),
    'F7 Material Shop': EBF5RegionData(
        [],
        [
            'F7 Redpine Town',
        ],
    ),
    'F7 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'F8 Mineshaft Maze',
        ],
    ),
    'F7 Redpine Town': EBF5RegionData(
        [
            location_names.CHEST_REDPINE_OUTSIDE_MATERIAL_SHOP_TOP_RIGHT_HIDDEN,
        ],
        [
            'E7 Redpine Town',
            'F7 Material Shop',
            'F7 Stable',
            'F8 Redpine Town',
        ],
    ),
    'F7 Stable': EBF5RegionData(
        [
            location_names.CHEST_REDPINE_STABLE_BLOCK_PUZZLE,
        ],
        None,
    ),
    'F8 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'F7 Mineshaft Maze',
            'G8 Mineshaft Maze',
        ],
    ),
    'F8 Redpine Town': EBF5RegionData(
        [],
        [
            'E8 Redpine Town',
            'F7 Redpine Town',
            'F9 Redpine Town',
            'G8 The Rapture',
        ],
    ),
    'F9 Arcade Room': EBF5RegionData(
        [
            location_names.CHEST_REDPINE_ARCADE_LEFT,
            location_names.CHEST_REDPINE_ARCADE_RIGHT,
        ],
        [
            'F9 Redpine Town',
        ],
    ),
    'F9 Crystal Caverns': EBF5RegionData(
        [
            location_names.CHEST_CRYSTAL_CAVERNS_CENTER_TOP_MIDDLE,
        ],
        [
            'E9 Crystal Caverns',
            'F9 Redpine Town',
            'G9 Crystal Caverns',
        ],
    ),
    'F9 Redpine Town': EBF5RegionData(
        [],
        [
            'E9 Redpine Town',
            'F8 Redpine Town',
            'F9 Arcade Room',
            'F9 Crystal Caverns',
        ],
    ),
    'F9 Redpine Town E': EBF5RegionData(
        [],
        [
            'F9 Redpine Town',
            'G9 The Rapture',
        ],
    ),
    'G0 Mystic Woods': EBF5RegionData(
        [
            location_names.CHEST_MYSTIC_WOODS_G0_LEFT,
            location_names.CHEST_MYSTIC_WOODS_G0_TOP_HIDDEN,
        ],
        [
            'F0 Mystic Woods',
            'H0 Mystic Woods',
        ],
    ),
    'G1 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'G2 Mineshaft Maze',
        ],
    ),
    'G1 Mystic Woods': EBF5RegionData(
        [
            location_names.CHEST_MYSTIC_WOODS_G1_TOP_HIDDEN,
        ],
        [
            'F1 Mystic Woods',
            'G2 Mystic Woods',
            'H1 Mystic Woods',
        ],
    ),
    'G2 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'G1 Mineshaft Maze',
            'G3 Mineshaft Maze',
            'H2 Mineshaft Maze',
        ],
    ),
    'G2 Mystic Woods': EBF5RegionData(
        [
            location_names.CHEST_MYSTIC_WOODS_G2_SLIME,
        ],
        [
            'F2 Mystic Woods',
            'G1 Mystic Woods',
            'H2 Mystic Woods',
        ],
    ),
    'G3 Iron Fortress': EBF5RegionData(
        [
            location_names.CHEST_IRON_FORTRESS_MIDBOSS_ROOM_BEHIND_ENEMY,
            location_names.CHEST_IRON_FORTRESS_MIDBOSS_ROOM_BEHIND_LANCE,
        ],
        [
            'F3 Iron Fortress',
            'G4 Iron Fortress',
            'H3 Iron Fortress',
        ],
    ),
    'G3 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'F3 Mineshaft Maze',
            'G2 Mineshaft Maze',
            'G4 Mineshaft Maze',
            'H3 Mineshaft Maze',
        ],
    ),
    'G4 Iron Fortress': EBF5RegionData(
        [
            location_names.CHEST_IRON_FORTRESS_MONOLITH,
            location_names.CHEST_IRON_FORTRESS_MONOLITH_ROOM_BEHIND_BOTTOM_ENEMY,
            location_names.CHEST_IRON_FORTRESS_MONOLITH_ROOM_BEHIND_TOP_ENEMY,
        ],
        [
            'F4 Iron Fortress',
            'G3 Iron Fortress',
            'H4 Iron Fortress',
        ],
    ),
    'G4 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'F4 Mineshaft Maze',
            'G3 Mineshaft Maze',
            'G5 Mineshaft Maze',
        ],
    ),
    'G5 Glitch Area': EBF5RegionData(
        [
            location_names.CHEST_GLITCH_G5_BEHIND_CAT,
        ],
        None,
    ),
    'G5 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'G4 Mineshaft Maze',
            'H5 Mineshaft Maze',
        ],
    ),
    "G5 No Man's Land": EBF5RegionData(
        [
            location_names.CHEST_NO_MANS_LAND_SOUTH_ROOM_2_BEHIND_ENEMY,
        ],
        [
            "F5 No Man's Land",
            'G5 Glitch Area',
            'G6 Rainbow River NE',
            'G6 Rainbow River NW',
            "H5 No Man's Land",
        ],
    ),
    'G6 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'F6 Mineshaft Maze',
            'G7 Mineshaft Maze',
            'H6 Mineshaft Maze',
        ],
    ),
    'G6 Rainbow River': EBF5RegionData(
        [],
        [
            'F6 Rainbow River',
            'H6 Rainbow River Water',
        ],
    ),
    'G6 Rainbow River NE': EBF5RegionData(
        [],
        [
            "G5 No Man's Land",
            'G6 Rainbow River',
            'G6 Rainbow River NW',
            'H6 Rainbow River N',
        ],
    ),
    'G6 Rainbow River NW': EBF5RegionData(
        [
            location_names.CHEST_RAINBOW_RIVER_STREAM_6,
        ],
        [
            'F6 Rainbow River NE',
            "G5 No Man's Land",
        ],
    ),
    'G6 Rainbow River S': EBF5RegionData(
        [],
        [
            'G7 The Rapture',
            'H6 Rainbow River S',
        ],
    ),
    'G7 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'G6 Mineshaft Maze',
            'G8 Mineshaft Maze',
        ],
    ),
    'G7 The Rapture': EBF5RegionData(
        [],
        [
            'F7 Redpine Town',
            'G6 Rainbow River S',
            'G8 The Rapture',
            'H7 The Rapture',
        ],
    ),
    'G8 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'F8 Mineshaft Maze',
            'G7 Mineshaft Maze',
            'G9 Mineshaft Maze',
            'H8 Mineshaft Maze',
        ],
    ),
    'G8 The Rapture': EBF5RegionData(
        [],
        [
            'F8 Redpine Town',
            'G7 The Rapture',
            'G9 The Rapture',
            'H8 The Rapture',
        ],
    ),
    'G8 The Rapture E Crystal': EBF5RegionData(
        [],
        [
            'G8 The Rapture SE Crystal',
        ],
    ),
    'G8 The Rapture SE': EBF5RegionData(
        [
            # Technically a different screen, but reachable from G8
            location_names.CHEST_RAPTURE_G7_BIG_HAMMER,
        ],
        [
            'G8 The Rapture E Crystal',
            'G9 The Rapture',
        ],
    ),
    'G8 The Rapture SE Crystal': EBF5RegionData(
        [],
        [
            'G9 The Rapture',
        ],
    ),
    'G9 Crystal Caverns': EBF5RegionData(
        [
            location_names.CHEST_CRYSTAL_CAVERNS_RIGHT_1_TOP_MIDDLE_RIGHT,
        ],
        [
            'F9 Crystal Caverns',
            'H9 Crystal Caverns',
        ],
    ),
    'G9 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'G8 Mineshaft Maze',
        ],
    ),
    'G9 The Rapture': EBF5RegionData(
        [
            location_names.CHEST_RAPTURE_G9_CLOUD_CHEST,
            location_names.CHEST_RAPTURE_G9_LEVER_CHEST,
        ],
        [
            'F9 Redpine Town E',
            'G8 The Rapture',
            'G8 The Rapture SE',
            'G8 The Rapture SE Crystal',
            'H9 The Rapture',
        ],
    ),
    'H0 Material Shop': EBF5RegionData(
        [
            location_names.CHEST_MYSTIC_WOODS_SHOP_BED,
        ],
        [
            'H0 Mystic Woods',
            'H1 Inside The Tree',
        ],
    ),
    'H0 Mystic Woods': EBF5RegionData(
        [],
        [
            'G0 Mystic Woods',
            'H0 Material Shop',
            'I0 Mystic Woods',
        ],
    ),
    'H1 Inside The Tree': EBF5RegionData(
        [],
        [
            'H0 Material Shop',
            'H1 Mystic Woods',
        ],
    ),
    'H1 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'H2 Mineshaft Maze',
        ],
    ),
    'H1 Mystic Woods': EBF5RegionData(
        [
            location_names.CHEST_MYSTIC_WOODS_H1_PUZZLE,
        ],
        [
            'H1 Inside The Tree',
            'H2 Mystic Woods',
            'I1 Mystic Woods',
        ],
    ),
    'H2 Glitch Area': EBF5RegionData(
        [
            location_names.CHEST_GLITCH_H2_BEHIND_BUSH,
        ],
        None,
    ),
    'H2 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'G2 Mineshaft Maze',
            'H1 Mineshaft Maze',
            'H3 Mineshaft Maze',
            'I2 Mineshaft Maze',
        ],
    ),
    'H2 Mystic Woods': EBF5RegionData(
        [
            location_names.CHEST_MYSTIC_WOODS_H2_SQUID,
        ],
        [
            'G2 Mystic Woods',
            'H1 Mystic Woods',
            'H2 Glitch Area',
            'I2 Mystic Woods',
        ],
    ),
    'H3 Iron Fortress': EBF5RegionData(
        [
            location_names.CHEST_IRON_FORTRESS_NATALIE_ROOM,
        ],
        [
            'G3 Iron Fortress',
        ],
    ),
    'H3 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'G3 Mineshaft Maze',
            'H2 Mineshaft Maze',
            'H4 Mineshaft Maze',
        ],
    ),
    'H4 Iron Fortress': EBF5RegionData(
        [],
        [
            'H3 Iron Fortress',
            "H5 No Man's Land",
            'I4 Iron Fortress',
        ],
    ),
    'H4 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'H3 Mineshaft Maze',
            'H5 Mineshaft Maze',
        ],
    ),
    'H5 Arcade Room': EBF5RegionData(
        [
            location_names.CHEST_NO_MANS_LAND_ARCADE_ROOM_0,
            location_names.CHEST_NO_MANS_LAND_ARCADE_ROOM_2,
        ],
        [
            "H5 No Man's Land",
        ],
    ),
    'H5 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'G5 Mineshaft Maze',
            'H4 Mineshaft Maze',
            'I5 Mineshaft Maze',
        ],
    ),
    "H5 No Man's Land": EBF5RegionData(
        [],
        [
            "G5 No Man's Land",
            'H4 Iron Fortress',
            'H5 Arcade Room',
            'H6 Rainbow River N',
            "I5 No Man's Land",
        ],
    ),
    'H6 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'G6 Mineshaft Maze',
            'H7 Mineshaft Maze',
        ],
    ),
    'H6 Rainbow River N': EBF5RegionData(
        [],
        [
            'G6 Rainbow River NE',
            "H5 No Man's Land",
            'H6 Rainbow River Water',
        ],
    ),
    'H6 Rainbow River S': EBF5RegionData(
        [],
        [
            'I6 Rainbow River Teleporter',
        ],
    ),
    'H6 Rainbow River Water': EBF5RegionData(
        [],
        [
            'G6 Rainbow River',
            'H6 Rainbow River N',
            'I6 Rainbow River',
        ],
    ),
    'H7 Mineshaft Maze': EBF5RegionData(
        [
            location_names.CHEST_MINESHAFT_MAZE_EARTHS_WHISPER,
        ],
        [
            'H6 Mineshaft Maze',
        ],
    ),
    'H7 The Rapture': EBF5RegionData(
        [
            location_names.CHEST_RAPTURE_H7_CENTER_CHEST,
        ],
        [
            'G7 The Rapture',
            'H9 The Rapture',
        ],
    ),
    'H8 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'G8 Mineshaft Maze',
            'H9 Mineshaft Maze',
        ],
    ),
    'H8 The Rapture': EBF5RegionData(
        [
            location_names.CHEST_RAPTURE_H8_BOTTOM_LEFT,
            location_names.CHEST_RAPTURE_H8_TOP_SECRET,
        ],
        [
            'G8 The Rapture',
            'I8 The Rapture',
        ],
    ),
    'H9 Crystal Caverns': EBF5RegionData(
        [
            location_names.CHEST_CRYSTAL_CAVERNS_RIGHT_2_TOP_MIDDLE,
        ],
        [
            'G9 Crystal Caverns',
            'I9 Crystal Caverns',
        ],
    ),
    'H9 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'H8 Mineshaft Maze',
            'I9 Mineshaft Maze',
        ],
    ),
    'H9 The Rapture': EBF5RegionData(
        [
            location_names.CHEST_RAPTURE_H9_CLOUD_CHEST,
            # Technically a different screen, but reachable from H9
            location_names.CHEST_RAPTURE_I9_BEHIND_BLUE_CREEP,
        ],
        [
            'G9 The Rapture',
        ],
    ),
    'I0 Mystic Woods': EBF5RegionData(
        [],
        [
            'H0 Mystic Woods',
            'I1 Inside The Tree',
            'J0 Mystic Woods',
        ],
    ),
    'I1 Inside The Tree': EBF5RegionData(
        [],
        [
            'I0 Mystic Woods',
            'I1 Mystic Woods',
        ],
    ),
    'I1 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'I2 Mineshaft Maze',
        ],
    ),
    'I1 Mystic Woods': EBF5RegionData(
        [
            location_names.CHEST_MYSTIC_WOODS_I1_TOP_HIDDEN,
            location_names.CHEST_MYSTIC_WOODS_I1_TOP_LEFT_2,
        ],
        [
            'I1 Inside The Tree',
            'I2 Mystic Woods',
            'J1 Greenwood Village',
        ],
    ),
    'I2 Library': EBF5RegionData(
        [
            location_names.CHEST_LIBRARY_LEFT_ROOM_BEHIND_WISE_MIRROR,
            location_names.CHEST_LIBRARY_LEFT_ROOM_PAPER_STACK,
        ],
        [
            'J2 Library',
        ],
    ),
    'I2 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'H2 Mineshaft Maze',
            'I1 Mineshaft Maze',
            'I3 Mineshaft Maze',
            'J2 Mineshaft Maze',
        ],
    ),
    'I2 Mystic Woods': EBF5RegionData(
        [
            location_names.CHEST_MYSTIC_WOODS_I2_TOP_RIGHT,
        ],
        [
            'H2 Mystic Woods',
            'I1 Mystic Woods',
            'J2 Greenwood Village',
        ],
    ),
    'I3 Iron Fortress': EBF5RegionData(
        [
            location_names.CHEST_IRON_FORTRESS_UPPER_ARROW_ROOM,
        ],
        [
            'I4 Iron Fortress',
        ],
    ),
    'I3 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'I2 Mineshaft Maze',
            'I4 Mineshaft Maze',
            'J3 Mineshaft Maze',
        ],
    ),
    'I4 Iron Fortress': EBF5RegionData(
        [
            location_names.CHEST_IRON_FORTRESS_LOWER_ARROW_ROOM_ABDUL_CELL,
            location_names.CHEST_IRON_FORTRESS_LOWER_ARROW_ROOM_SECRET_STORAGE_LEFT,
            location_names.CHEST_IRON_FORTRESS_LOWER_ARROW_ROOM_SECRET_STORAGE_RIGHT,
        ],
        [
            'H4 Iron Fortress',
            'I3 Iron Fortress',
        ],
    ),
    'I4 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'I3 Mineshaft Maze',
            'I5 Mineshaft Maze',
        ],
    ),
    'I5 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'H5 Mineshaft Maze',
            'I4 Mineshaft Maze',
            "I5 No Man's Land",
            'I6 Mineshaft Maze',
            'J5 Mineshaft Maze',
        ],
    ),
    "I5 No Man's Land": EBF5RegionData(
        [
            location_names.CHEST_NO_MANS_LAND_EXIT_FORTRESS_LEFT,
            location_names.CHEST_NO_MANS_LAND_EXIT_FORTRESS_MIDDLE,
            location_names.CHEST_NO_MANS_LAND_EXIT_FORTRESS_RIGHT,
        ],
        [
            "H5 No Man's Land",
            'I5 Mineshaft Maze',
            'J5 Rainbow River',
        ],
    ),
    'I6 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'I5 Mineshaft Maze',
            'I7 Mineshaft Maze',
            'J6 Mineshaft Maze',
        ],
    ),
    'I6 Rainbow River': EBF5RegionData(
        [
            location_names.CHEST_RAINBOW_RIVER_STREAM_8,
        ],
        [
            'H6 Rainbow River Water',
            'J6 Rainbow River Water',
        ],
    ),
    'I6 Rainbow River Teleporter': EBF5RegionData(
        [],
        [
            'H6 Rainbow River S',
        ],
    ),
    'I7 Arcade Room': EBF5RegionData(
        [
            location_names.CHEST_RAPTURE_ARCADE_REWARD_LEFT_0,
            location_names.CHEST_RAPTURE_ARCADE_REWARD_LEFT_1,
            location_names.CHEST_RAPTURE_ARCADE_REWARD_RIGHT,
        ],
        [
            "I7 Zombie Hydra's Cave",
        ],
    ),
    'I7 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'I6 Mineshaft Maze',
            'J7 Mineshaft Maze',
        ],
    ),
    'I7 The Rapture': EBF5RegionData(
        [
            location_names.CHEST_RAPTURE_I7_TOP_LEFT,
        ],
        [
            "I7 Zombie Hydra's Cave",
            'I8 The Rapture',
            'J7 Lava Lake',
        ],
    ),
    "I7 Zombie Hydra's Cave": EBF5RegionData(
        [
            location_names.CHEST_RAPTURE_BONE_HYDRA_CAVE_LIGHTS,
        ],
        [
            'I7 Arcade Room',
            'I7 The Rapture',
        ],
    ),
    'I8 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'J8 Mineshaft Maze',
        ],
    ),
    'I8 The Beyond': EBF5RegionData(
        [],
        [
            'I8 The Rapture',
            'J8 The Beyond',
        ],
    ),
    'I8 The Rapture': EBF5RegionData(
        [],
        [
            'H8 The Rapture',
            'I7 The Rapture',
            'I8 The Beyond',
            'I9 The Rapture',
            'J8 Lava Lake',
        ],
    ),
    'I9 Crystal Caverns': EBF5RegionData(
        [
            location_names.CHEST_CRYSTAL_CAVERNS_ICE_HYDRA_REWARD_RIGHT_MIDDLE,
            location_names.CHEST_CRYSTAL_CAVERNS_ICE_HYDRA_REWARD_TOP,
            location_names.CHEST_CRYSTAL_CAVERNS_ICE_HYDRA_ROOM_TOP_HIDDEN,
        ],
        [
            'H9 Crystal Caverns',
        ],
    ),
    'I9 Mineshaft Maze': EBF5RegionData(
        [
            location_names.CHEST_MINESHAFT_MAZE_BOSS_ROOM_BOTTOM,
            location_names.CHEST_MINESHAFT_MAZE_BOSS_ROOM_LEFT,
            location_names.CHEST_MINESHAFT_MAZE_BOSS_ROOM_RIGHT,
        ],
        [
            'H9 Mineshaft Maze',
        ],
    ),
    'I9 The Rapture': EBF5RegionData(
        [],
        [
            'H9 The Rapture',
            'I8 The Rapture',
            'J9 Lava Lake',
        ],
    ),
    "J0 Anna's House": EBF5RegionData(
        [],
        [
            'J0 Mystic Woods House',
            "J1 Anna's House",
        ],
    ),
    'J0 Mystic Woods': EBF5RegionData(
        [
            location_names.CHEST_MYSTIC_WOODS_J0_BOTTOM_LEFT,
        ],
        [
            'I0 Mystic Woods',
            'J0 Mystic Woods E',
            'J0 Mystic Woods House',
        ],
    ),
    'J0 Mystic Woods E': EBF5RegionData(
        [
            location_names.CHEST_MYSTIC_WOODS_J0_LEAFY_BOOTS,
        ],
        [
            'J0 Mystic Woods',
        ],
    ),
    'J0 Mystic Woods House': EBF5RegionData(
        [],
        [
            "J0 Anna's House",
            'J0 Mystic Woods',
        ],
    ),
    "J1 Anna's House": EBF5RegionData(
        [
            location_names.CHEST_GREENWOOD_VILLAGE_ANNAS_HOUSE_BRONZE_BOTTOM_LEFT,
            location_names.CHEST_GREENWOOD_VILLAGE_ANNAS_HOUSE_BRONZE_BOTTOM_RIGHT,
            location_names.CHEST_GREENWOOD_VILLAGE_ANNAS_HOUSE_BRONZE_TOP_LEFT,
            location_names.CHEST_GREENWOOD_VILLAGE_ANNAS_HOUSE_DRAWER,
        ],
        [
            "J0 Anna's House",
        ],
    ),
    'J1 Greenwood Village': EBF5RegionData(
        [
            location_names.CHEST_GREENWOOD_VILLAGE_OUTSIDE_ANNAS_HOUSE_TARGET,
        ],
        [
            "J1 Anna's House",
            'J2 Greenwood Village',
            'K1 Greenwood Village',
        ],
    ),
    'J1 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'J2 Mineshaft Maze',
            'J9 Mineshaft Maze',
        ],
    ),
    'J2 Greenwood Village': EBF5RegionData(
        [],
        [
            'I2 Mystic Woods',
            'J1 Greenwood Village',
            'J3 Greenwood Village',
            'K2 Greenwood Village',
        ],
    ),
    'J2 Library': EBF5RegionData(
        [
            location_names.CHEST_LIBRARY_MIDDLE_ROOM_BEHIND_CAT_WIZARD,
            location_names.CHEST_LIBRARY_MIDDLE_ROOM_BEHIND_PAPER_BOSS_LEFT,
            location_names.CHEST_LIBRARY_MIDDLE_ROOM_BEHIND_PAPER_BOSS_RIGHT,
        ],
        [
            'I2 Library',
            'J3 Library',
            'K2 Library',
        ],
    ),
    'J2 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'I2 Mineshaft Maze',
            'J1 Mineshaft Maze',
            'J3 Mineshaft Maze',
            'K2 Mineshaft Maze',
        ],
    ),
    'J3 Greenwood Village': EBF5RegionData(
        [],
        [
            'J2 Greenwood Village',
            'J3 Library',
            'J4 Greenwood Village',
            'K3 Greenwood Village',
        ],
    ),
    'J3 Library': EBF5RegionData(
        [],
        [
            'J2 Library',
            'J3 Greenwood Village',
        ],
    ),
    'J3 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'I3 Mineshaft Maze',
            'J2 Mineshaft Maze',
            'J4 Mineshaft Maze',
        ],
    ),
    'J4 Greenwood Village': EBF5RegionData(
        [
            location_names.CHEST_GREENWOOD_VILLAGE_FARM,
        ],
        [
            'J3 Greenwood Village',
            'J4 Stable',
            'J5 Rainbow River',
            'K4 Greenwood Village',
        ],
    ),
    'J4 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'J3 Mineshaft Maze',
            'J5 Mineshaft Maze',
            'K4 Mineshaft Maze',
        ],
    ),
    'J4 Stable': EBF5RegionData(
        [
            location_names.CHEST_GREENWOOD_VILLAGE_BARN_LEFT,
            location_names.CHEST_GREENWOOD_VILLAGE_BARN_RIGHT,
        ],
        None,
    ),
    'J5 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'I5 Mineshaft Maze',
            'J4 Mineshaft Maze',
        ],
    ),
    'J5 Rainbow River': EBF5RegionData(
        [
            location_names.CHEST_RAINBOW_RIVER_FORTRESS_SECRET,
        ],
        [
            "I5 No Man's Land",
            'J4 Greenwood Village',
            'J5 Rainbow River SW Water',
            'J5/K5 Rainbow River',
        ],
    ),
    'J5 Rainbow River SW Water': EBF5RegionData(
        [],
        [
            'J5 Rainbow River',
        ],
    ),
    'J5/K5 Rainbow River': EBF5RegionData(
        [
            location_names.CHEST_RAINBOW_RIVER_MIDDLE_ISLAND,
        ],
        [
            'J5 Rainbow River',
            'J6 Rainbow River Land',
            'K5 Rainbow River Water',
        ],
    ),
    'J6 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'I6 Mineshaft Maze',
            'J7 Mineshaft Maze',
            'K6 Mineshaft Maze',
        ],
    ),
    'J6 Rainbow River Land': EBF5RegionData(
        [],
        [
            'J5/K5 Rainbow River',
            'J6 Rainbow River Water',
        ],
    ),
    'J6 Rainbow River S': EBF5RegionData(
        [],
        [
            'J6 Rainbow River Water',
            'J7 Lava Lake',
        ],
    ),
    'J6 Rainbow River Water': EBF5RegionData(
        [],
        [
            'I6 Rainbow River',
            'J6 Rainbow River Land',
            'K6 Rainbow River Water',
        ],
    ),
    'J7 Lava Lake': EBF5RegionData(
        [
            location_names.CHEST_LAVA_LAKE_J7_CANDLE,
            # Technically a different screen, but reachable from J7
            location_names.CHEST_LAVA_LAKE_K7_FROM_TOP,
        ],
        [
            'I7 The Rapture',
            'J6 Rainbow River S',
        ],
    ),
    'J7 Lava Lake S': EBF5RegionData(
        [],
        [
            'J8 Lava Lake',
            'K7 Lava Lake',
        ],
    ),
    'J7 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'I7 Mineshaft Maze',
            'J6 Mineshaft Maze',
            'J8 Mineshaft Maze',
        ],
    ),
    'J8 Lava Lake': EBF5RegionData(
        [
            location_names.CHEST_LAVA_LAKE_J8_TOP_HIDDEN,
        ],
        [
            'I8 The Rapture',
            'J7 Lava Lake',
            'J9 Lava Lake',
        ],
    ),
    'J8 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'I8 Mineshaft Maze',
            'J7 Mineshaft Maze',
            'J9 Mineshaft Maze',
            'K8 Mineshaft Maze',
        ],
    ),
    'J8 The Beyond': EBF5RegionData(
        [],
        [
            'I8 The Beyond',
            'K8 The Beyond',
        ],
    ),
    'J9 Lava Lake': EBF5RegionData(
        [
            location_names.CHEST_LAVA_LAKE_J9_TILE_PUZZLE,
        ],
        [
            'I9 The Rapture',
            'J8 Lava Lake',
            'K9 Lava Lake',
        ],
    ),
    'J9 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'J1 Mineshaft Maze',
            'J8 Mineshaft Maze',
        ],
    ),
    'K0 Arcade Room': EBF5RegionData(
        [
            location_names.CHEST_GREENWOOD_VILLAGE_TOTOM_ARCADE_LEFT_SECRET,
            location_names.CHEST_GREENWOOD_VILLAGE_TOTOM_ARCADE_REWARD,
        ],
        [
            'K0 Greenwood Village',
        ],
    ),
    'K0 Greenwood Village': EBF5RegionData(
        [
            location_names.CHEST_GREENWOOD_VILLAGE_ORB_SHRINE_BEHIND_ENEMY,
            location_names.CHEST_GREENWOOD_VILLAGE_ORB_SHRINE_ORB_SECRET,
        ],
        [
            'K0 Arcade Room',
            'K1 Greenwood Village',
        ],
    ),
    'K1 Greenwood Village': EBF5RegionData(
        [
            location_names.CHEST_GREENWOOD_VILLAGE_BLOCK_PUZZLE,
            location_names.CHEST_GREENWOOD_VILLAGE_EGG_SHRINE,
        ],
        [
            'J1 Greenwood Village',
            'K0 Greenwood Village',
            'K2 Greenwood Village',
        ],
    ),
    'K1 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'K2 Mineshaft Maze',
            'L1 Mineshaft Maze',
        ],
    ),
    'K2 Arcade Room': EBF5RegionData(
        [
            location_names.CHEST_GREENWOOD_VILLAGE_BOSH_ARCADE_LEFT,
            location_names.CHEST_GREENWOOD_VILLAGE_BOSH_ARCADE_RIGHT,
        ],
        [
            'K2 Greenwood Village',
        ],
    ),
    'K2 Greenwood Village': EBF5RegionData(
        [
            location_names.CHEST_GREENWOOD_VILLAGE_STATUES,
            location_names.CHEST_GREENWOOD_VILLAGE_STATUE_ROOM_SECRET_PATH,
        ],
        [
            'J2 Greenwood Village',
            'K1 Greenwood Village',
            'K2 Arcade Room',
            'K2 Material Food Shops',
            'K3 Greenwood Village',
        ],
    ),
    'K2 Library': EBF5RegionData(
        [
            location_names.CHEST_LIBRARY_RIGHT_ROOM_BOOKSHELF,
        ],
        [
            'J2 Library',
        ],
    ),
    'K2 Material Food Shops': EBF5RegionData(
        [
            location_names.CHEST_GREENWOOD_VILLAGE_MATERIALS_SHOP,
        ],
        [
            'K2 Greenwood Village',
        ],
    ),
    'K2 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'J2 Mineshaft Maze',
            'K1 Mineshaft Maze',
            'L2 Mineshaft Maze',
        ],
    ),
    'K3 Equipment Shop': EBF5RegionData(
        [
            location_names.CHEST_GREENWOOD_VILLAGE_EQUIPMENT_SHOP_LEFT_DRAWER,
            location_names.CHEST_GREENWOOD_VILLAGE_EQUIPMENT_SHOP_RIGHT_DRAWER,
            location_names.CHEST_GREENWOOD_VILLAGE_EQUIPMENT_SHOP_SECRET_ROOM,
        ],
        [
            'K3 Greenwood Village',
        ],
    ),
    'K3 Greenwood Village': EBF5RegionData(
        [
            location_names.CHEST_GREENWOOD_VILLAGE_BEHIND_RANDYS_HOUSE,
        ],
        [
            'J3 Greenwood Village',
            'K2 Greenwood Village',
            'K3 Equipment Shop',
            "K3 Randy's House",
            'K4 Greenwood Village',
        ],
    ),
    'K3 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'K4 Mineshaft Maze',
            'M2 Mineshaft Maze',
        ],
    ),
    "K3 Randy's House": EBF5RegionData(
        [
            location_names.CHEST_GREENWOOD_VILLAGE_RANDYS_HOUSE_DRAWER,
        ],
        [
            'K3 Greenwood Village',
        ],
    ),
    'K4 Basement': EBF5RegionData(
        [
            location_names.CHEST_GREENWOOD_VILLAGE_JAMIES_BASEMENT_BOTTOM,
            location_names.CHEST_GREENWOOD_VILLAGE_JAMIES_BASEMENT_LEFT,
            location_names.CHEST_GREENWOOD_VILLAGE_JAMIES_BASEMENT_TOP,
        ],
        [
            "K4 Jamie's House",
        ],
    ),
    'K4 Greenwood Village': EBF5RegionData(
        [],
        [
            'J4 Greenwood Village',
            'K3 Greenwood Village',
            "K4 Jamie's House",
            'K5 Rainbow River N',
        ],
    ),
    "K4 Jamie's House": EBF5RegionData(
        [
            location_names.CHEST_GREENWOOD_VILLAGE_JAMIES_HOUSE_LEFT,
            location_names.CHEST_GREENWOOD_VILLAGE_JAMIES_HOUSE_RIGHT,
        ],
        [
            'K4 Basement',
        ],
    ),
    'K4 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'J4 Mineshaft Maze',
            'K3 Mineshaft Maze',
            'K5 Mineshaft Maze',
            'L4 Mineshaft Maze',
        ],
    ),
    'K5 Arcade Room': EBF5RegionData(
        [
            location_names.CHEST_RAINBOW_RIVER_ARCADE_REWARD_LEFT,
        ],
        [
            'K5 Rainbow River',
        ],
    ),
    'K5 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'K4 Mineshaft Maze',
            'L5 Mineshaft Maze',
        ],
    ),
    'K5 Rainbow River': EBF5RegionData(
        [
            location_names.CHEST_RAINBOW_RIVER_RIGHT_ISLAND_TOP,
        ],
        [
            'K5 Arcade Room',
            'K5 Rainbow River N',
            'K5 Rainbow River SE',
        ],
    ),
    'K5 Rainbow River N': EBF5RegionData(
        [],
        [
            'K4 Greenwood Village',
            'K5 Rainbow River',
        ],
    ),
    'K5 Rainbow River SE': EBF5RegionData(
        [],
        [
            'K5 Rainbow River',
            'K5 Rainbow River SE Port',
            'K6 Rainbow River',
        ],
    ),
    'K5 Rainbow River SE Port': EBF5RegionData(
        [
            location_names.CHEST_RAINBOW_RIVER_RIGHT_ISLAND_BOTTOM,
        ],
        [
            'K5 Rainbow River SE',
            'K5 Rainbow River Water',
        ],
    ),
    'K5 Rainbow River Water': EBF5RegionData(
        [],
        [
            'J5/K5 Rainbow River',
            'K5 Rainbow River N',
            'K5 Rainbow River SE Port',
            'K6 Rainbow River Water',
        ],
    ),
    'K5 Temple of Trials': EBF5RegionData(
        [
            location_names.CHEST_TEMPLE_OF_TRIALS_GOD_REWARD_LEFT,
            location_names.CHEST_TEMPLE_OF_TRIALS_GOD_REWARD_RIGHT_0,
            location_names.CHEST_TEMPLE_OF_TRIALS_GOD_REWARD_RIGHT_2,
        ],
        [
            'K6 Temple of Trials',
        ],
    ),
    'K6 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'J6 Mineshaft Maze',
            'K7 Mineshaft Maze',
            'L6 Mineshaft Maze',
        ],
    ),
    'K6 Rainbow River': EBF5RegionData(
        [
            location_names.CHEST_RAINBOW_RIVER_STREAM_10,
        ],
        [
            'K6 Rainbow River Water',
        ],
    ),
    'K6 Rainbow River Water': EBF5RegionData(
        [],
        [
            'J6 Rainbow River Water',
            'K5 Rainbow River Water',
            'K6 Rainbow River',
        ],
    ),
    'K6 Temple of Trials': EBF5RegionData(
        [],
        [
            'K5 Temple of Trials',
            'K7 Temple of Trials',
        ],
    ),
    'K7 Lava Lake': EBF5RegionData(
        [],
        [
            'J7 Lava Lake S',
            'K7 Temple of Trials',
        ],
    ),
    'K7 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'K6 Mineshaft Maze',
            'K8 Mineshaft Maze',
            'L7 Mineshaft Maze',
        ],
    ),
    'K7 Temple of Trials': EBF5RegionData(
        [
            location_names.CHEST_TEMPLE_OF_TRIALS_ANNABELLE_REWARD,
            location_names.CHEST_TEMPLE_OF_TRIALS_LANCELOT_REWARD,
            location_names.CHEST_TEMPLE_OF_TRIALS_MATTEUS_REWARD,
            location_names.CHEST_TEMPLE_OF_TRIALS_NATALIA_REWARD,
        ],
        [
            'K6 Temple of Trials',
            'K7 Lava Lake',
        ],
    ),
    'K8 Lava Lake': EBF5RegionData(
        [
            location_names.CHEST_LAVA_LAKE_K8_RIGHT,
        ],
        [
            'J8 Lava Lake',
            'K7 Lava Lake',
            'K9 Lava Lake',
        ],
    ),
    'K8 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'J8 Mineshaft Maze',
            'K7 Mineshaft Maze',
            'L8 Mineshaft Maze',
        ],
    ),
    'K8 The Beyond': EBF5RegionData(
        [],
        [
            'J8 The Beyond',
        ],
    ),
    'K9 Lava Lake': EBF5RegionData(
        [],
        [
            'J9 Lava Lake',
            'K8 Lava Lake',
        ],
    ),
    'L1 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'K1 Mineshaft Maze',
        ],
    ),
    'L2 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'K2 Mineshaft Maze',
            'L3 Mineshaft Maze',
        ],
    ),
    'L3 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'L2 Mineshaft Maze',
            'L4 Mineshaft Maze',
            'M3 Mineshaft Maze',
        ],
    ),
    'L4 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'K4 Mineshaft Maze',
            'L3 Mineshaft Maze',
            'L5 Mineshaft Maze',
        ],
    ),
    'L5 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'K5 Mineshaft Maze',
            'L4 Mineshaft Maze',
            'L6 Mineshaft Maze',
            'M5 Mineshaft Maze',
        ],
    ),
    'L6 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'K6 Mineshaft Maze',
            'L5 Mineshaft Maze',
            'L7 Mineshaft Maze',
        ],
    ),
    'L7 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'K7 Mineshaft Maze',
            'L6 Mineshaft Maze',
            'L8 Mineshaft Maze',
            'M7 Mineshaft Maze',
        ],
    ),
    'L8 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'K8 Mineshaft Maze',
            'L7 Mineshaft Maze',
        ],
    ),
    'M2 Mineshaft Maze': EBF5RegionData(
        [
            location_names.CHEST_MINESHAFT_MAZE_UPPER_LIGHT_PUZZLE_ROOM,
        ],
        [
            'K3 Mineshaft Maze',
        ],
    ),
    'M3 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'E3 Mineshaft Maze',
            'L3 Mineshaft Maze',
        ],
    ),
    'M4 Mineshaft Maze': EBF5RegionData(
        [
            location_names.CHEST_MINESHAFT_MAZE_SHOOTING_STAR,
        ],
        [
            'M5 Mineshaft Maze',
        ],
    ),
    'M5 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'L5 Mineshaft Maze',
            'M4 Mineshaft Maze',
        ],
    ),
    'M7 Mineshaft Maze': EBF5RegionData(
        [],
        [
            'L7 Mineshaft Maze',
            'M8 Mineshaft Maze',
        ],
    ),
    'M8 Mineshaft Maze': EBF5RegionData(
        [
            location_names.CHEST_MINESHAFT_MAZE_LOWER_LIGHT_PUZZLE_ROOM_LEFT,
            location_names.CHEST_MINESHAFT_MAZE_LOWER_LIGHT_PUZZLE_ROOM_RIGHT,
        ],
        [
            'M7 Mineshaft Maze',
        ],
    ),
}


# One entry per authored connection. Two-way connections get both directions.
connection_rules: Dict[Tuple[str, str], Rule] = {
    ('A2 Hope Harbor', 'A3 Wild Tropics'):
        Has(item_names.THE_SHOVEL),
    ('A3 Wild Tropics', 'A2 Hope Harbor'):
        Has(item_names.THE_SHOVEL),
    ('A4 Wild Tropics', 'A5 Hope Harbor'):
        Has(item_names.THE_SHOVEL),
    ('A5 Hope Harbor', 'A4 Wild Tropics'):
        Has(item_names.THE_SHOVEL),
    ('A7 Frozen Valley Water', 'A7 Frozen Valley E'):
        Has(item_names.THE_RAFT),
    ('A7 Frozen Valley E', 'A7 Frozen Valley Water'):
        Has(item_names.THE_RAFT),
    ('A7 Frozen Valley Water', 'A7 Frozen Valley SW'):
        Has(item_names.THE_RAFT),
    ('A7 Frozen Valley SW', 'A7 Frozen Valley Water'):
        Has(item_names.THE_RAFT),
    ('A8 Frozen Valley', 'B8 Frozen Valley'):
        Has(item_names.SPIKED_BOOTS),
    ('B8 Frozen Valley', 'A8 Frozen Valley'):
        Has(item_names.SPIKED_BOOTS),
    ('B2 Hope Harbor', 'B3 Wild Tropics'):
        Has(item_names.THE_SHOVEL),
    ('B3 Wild Tropics', 'B2 Hope Harbor'):
        Has(item_names.THE_SHOVEL),
    ('B3 Arcade Room', 'C3 Wild Tropics'):
        Has(item_names.THE_HAMMER),
    ('C3 Wild Tropics', 'B3 Arcade Room'):
        Has(item_names.THE_HAMMER),
    ('B3 Wild Tropics', 'B4 Wild Tropics'):
        Has(item_names.THE_SHOVEL),
    ('B4 Wild Tropics', 'B3 Wild Tropics'):
        Has(item_names.THE_SHOVEL),
    ('B5 Hope Harbor', 'B5 Hope Harbor Water'):
        Has(item_names.THE_RAFT),
    ('B5 Hope Harbor Water', 'B5 Hope Harbor'):
        Has(item_names.THE_RAFT),
    ('B6 Rainbow River', 'B6 Rainbow River Land'):
        Has(item_names.THE_RAFT),
    ('B6 Rainbow River Land', 'B6 Rainbow River'):
        Has(item_names.THE_RAFT),
    ('B8 Frozen Valley', 'B9 Frozen Valley'):
        Has(item_names.SPIKED_BOOTS),
    ('B9 Frozen Valley', 'B8 Frozen Valley'):
        Has(item_names.SPIKED_BOOTS),
    ('B9 Frozen Valley', 'C9 Frozen Valley'):
        Has(item_names.SPIKED_BOOTS),
    ('C9 Frozen Valley', 'B9 Frozen Valley'):
        Has(item_names.SPIKED_BOOTS),
    ('C2 Arcade Room', 'C2 Hope Harbor'):
        Has(item_names.THE_SHOVEL),
    ('C2 Hope Harbor', 'C2 Arcade Room'):
        Has(item_names.THE_SHOVEL),
    ('C2 Hope Harbor', 'D2 Hope Harbor W'):
        Has(item_names.THE_SHOVEL),
    ('D2 Hope Harbor W', 'C2 Hope Harbor'):
        Has(item_names.THE_SHOVEL),
    ('C3 Wild Tropics', 'C3 Dragon Armor Cave'):
        Has(item_names.THE_HAMMER),
    ('C3 Dragon Armor Cave', 'C3 Wild Tropics'):
        Has(item_names.THE_HAMMER),
    # Unlock once you get out of sphere 0
    # TODO: Change the logic to be more robust, but this generally makes it so you can afford all the crafting items
    ('C3 Wild Tropics', "C3 Indy's Cave"):
        CanReachRegion('D3 Hope Harbor'),
    ('C3 Wild Tropics', 'D3 Hope Harbor'):
        Has(item_names.THE_SHOVEL),
    ('D3 Hope Harbor', 'C3 Wild Tropics'):
        Has(item_names.THE_SHOVEL),
    ('C5 Hope Harbor', 'C5 Hope Harbor Water'):
        Has(item_names.THE_RAFT),
    ('C5 Hope Harbor Water', 'C5 Hope Harbor'):
        Has(item_names.THE_RAFT),
    ('C6 Rainbow River Land', 'C7 Frozen Valley'):
        Has(item_names.STONE_HEAD, 6),
    ('C7 Frozen Valley', 'C7 Frozen Valley Ice'):
        Has(item_names.SPIKED_BOOTS),
    ('C7 Frozen Valley Ice', 'C7 Frozen Valley'):
        Has(item_names.SPIKED_BOOTS),
    ('C8 Frozen Valley', 'C9 Frozen Valley'):
        Has(item_names.SPIKED_BOOTS),
    ('C9 Frozen Valley', 'C8 Frozen Valley'):
        Has(item_names.SPIKED_BOOTS),
    ('C9 Frozen Valley', 'C9 Frozen Valley Water'):
        Has(item_names.THE_RAFT),
    ('C9 Frozen Valley Water', 'C9 Frozen Valley'):
        Has(item_names.THE_RAFT),
    ('D1 Forgotten Ruins', 'D1 Forgotten Ruins NW'):
        Has(item_names.THE_SHOVEL),
    ('D1 Forgotten Ruins NW', 'D1 Forgotten Ruins'):
        Has(item_names.THE_SHOVEL),
    ('D14 The Great Sea', 'D14 The Great Sea Island'):
        Has(item_names.THE_STEPLADDER),
    ('D14 The Great Sea Island', 'D14 The Great Sea'):
        Has(item_names.THE_STEPLADDER),
    ('D15 The Great Sea', 'D15 The Great Sea Island'):
        Has(item_names.THE_RAFT),
    ('D15 The Great Sea Island', 'D15 The Great Sea'):
        Has(item_names.THE_RAFT),
    ('D2 Deathly Hollows Start', 'D2 Deathly Hollows'):
        Has(item_names.THE_HAMMER),
    ('D2 Hope Harbor E', 'E2 Mystic Woods W'):
        Has(item_names.THE_RAFT),
    ('E2 Mystic Woods W', 'D2 Hope Harbor E'):
        Has(item_names.THE_RAFT),
    ('D2 Hope Harbor W', 'D2 Hope Harbor Water'):
        Has(item_names.THE_RAFT),
    ('D2 Hope Harbor Water', 'D2 Hope Harbor W'):
        Has(item_names.THE_RAFT),
    ('D2 Hope Harbor Water', 'D2 Hope Harbor E'):
        Has(item_names.THE_RAFT),
    ('D2 Hope Harbor E', 'D2 Hope Harbor Water'):
        Has(item_names.THE_RAFT),
    ('D4 Hope Harbor', 'D4 Hope Harbor Water'):
        Has(item_names.THE_RAFT),
    ('D4 Hope Harbor Water', 'D4 Hope Harbor'):
        Has(item_names.THE_RAFT),
    ('D4 Hope Harbor', "E4 No Man's Land NW"):
        Has(item_names.THE_HAMMER),
    ("E4 No Man's Land NW", 'D4 Hope Harbor'):
        Has(item_names.THE_HAMMER),
    ('D4 Hope Harbor Cave Chest', 'D4 Ice Cave'):
        Has(item_names.SPIKED_BOOTS),
    ('D4 Ice Cave', 'D4 Hope Harbor Cave Chest'):
        Has(item_names.SPIKED_BOOTS),
    ('D5 Hope Harbor', 'D5 Hope Harbor Water'):
        Has(item_names.THE_RAFT),
    ('D5 Hope Harbor Water', 'D5 Hope Harbor'):
        Has(item_names.THE_RAFT),
    ('D9 Redpine Town', 'D9 Redpine Town Water'):
        Has(item_names.THE_RAFT),
    ('D9 Redpine Town Water', 'D9 Redpine Town'):
        Has(item_names.THE_RAFT),
    ('D9 Redpine Town Water', 'D10 The Great Sea'):
        Has(item_names.THE_RAFT),
    ('D10 The Great Sea', 'D9 Redpine Town Water'):
        Has(item_names.THE_RAFT),
    ('E0 Crystal Caverns', 'D0 Crystal Caverns'):
        Has(item_names.THE_SHOVEL),
    ('D0 Crystal Caverns', 'E0 Crystal Caverns'):
        Has(item_names.THE_SHOVEL),
    ('E0 Freezeflame Dungeon', 'E1 Freezeflame Dungeon'):
        CanReachRegion('E1 Freezeflame Dungeon E') & CanReachRegion('E1 Freezeflame Dungeon W'),
    ('E1 Freezeflame Dungeon', 'E0 Freezeflame Dungeon'):
        CanReachRegion('E1 Freezeflame Dungeon E') & CanReachRegion('E1 Freezeflame Dungeon W'),
    ('E1 Forgotten Ruins NE', 'E1 Forgotten Ruins NW'):
        Has(item_names.THE_SHOVEL),
    ('E1 Forgotten Ruins NW', 'E1 Forgotten Ruins NE'):
        Has(item_names.THE_SHOVEL),
    ('E1 Forgotten Ruins S', 'D1 Forgotten Ruins'):
        Has(item_names.THE_SHOVEL),
    ('D1 Forgotten Ruins', 'E1 Forgotten Ruins S'):
        Has(item_names.THE_SHOVEL),
    ('E2 Mystic Woods E', 'E2 Mystic Woods W'):
        Has(item_names.THE_RAFT),
    ('E2 Mystic Woods W', 'E2 Mystic Woods E'):
        Has(item_names.THE_RAFT),
    ('E2 Mystic Woods E', 'F2 Mystic Woods'):
        Has(item_names.LEAFY_BOOTS),
    ('F2 Mystic Woods', 'E2 Mystic Woods E'):
        Has(item_names.LEAFY_BOOTS),
    ("E4 No Man's Land", "E4 No Man's Land Water"):
        Has(item_names.THE_RAFT),
    ("E4 No Man's Land Water", "E4 No Man's Land"):
        Has(item_names.THE_RAFT),
    ("E5 No Man's Land", "E5 No Man's Land Water"):
        Has(item_names.THE_RAFT),
    ("E5 No Man's Land Water", "E5 No Man's Land"):
        Has(item_names.THE_RAFT),
    ('F0 Mystic Woods', 'F0 Mystic Woods W'):
        Has(item_names.THE_STEPLADDER),
    ('F0 Mystic Woods W', 'F0 Mystic Woods'):
        Has(item_names.THE_STEPLADDER),
    ('F0 Mystic Woods', 'G0 Mystic Woods'):
        Has(item_names.THE_STEPLADDER),
    ('G0 Mystic Woods', 'F0 Mystic Woods'):
        Has(item_names.THE_STEPLADDER),
    ('F2 Mystic Woods', 'G2 Mystic Woods'):
        Has(item_names.LEAFY_BOOTS),
    ('G2 Mystic Woods', 'F2 Mystic Woods'):
        Has(item_names.LEAFY_BOOTS),
    ("F5 No Man's Land", 'F6 Rainbow River NE'):
        Has(item_names.THE_HAMMER),
    ('F6 Rainbow River NE', "F5 No Man's Land"):
        Has(item_names.THE_HAMMER),
    ('F9 Crystal Caverns', 'G9 Crystal Caverns'):
        Has(item_names.THE_BIG_HAMMER),
    ('G9 Crystal Caverns', 'F9 Crystal Caverns'):
        Has(item_names.THE_BIG_HAMMER),
    ('F9 Redpine Town', 'F9 Crystal Caverns'):
        Has(item_names.SPIKED_BOOTS),
    ('F9 Crystal Caverns', 'F9 Redpine Town'):
        Has(item_names.SPIKED_BOOTS),
    ('G0 Mystic Woods', 'H0 Mystic Woods'):
        Has(item_names.THE_STEPLADDER),
    ('H0 Mystic Woods', 'G0 Mystic Woods'):
        Has(item_names.THE_STEPLADDER),
    ('G3 Iron Fortress', 'G4 Iron Fortress'):
        Has(item_names.THE_HAMMER),
    ('G4 Iron Fortress', 'G3 Iron Fortress'):
        Has(item_names.THE_HAMMER),
    ('G6 Rainbow River NE', 'G6 Rainbow River'):
        Has(item_names.THE_RAFT),
    ('G8 The Rapture', 'G7 The Rapture'):
        Has(item_names.THE_BIG_HAMMER),
    ('G7 The Rapture', 'G8 The Rapture'):
        Has(item_names.THE_BIG_HAMMER),
    ('G8 The Rapture SE', 'G8 The Rapture E Crystal'):
        Has(item_names.THE_BIG_HAMMER),
    ('G8 The Rapture SE Crystal', 'G9 The Rapture'):
        Has(item_names.THE_BIG_HAMMER),
    ('G9 The Rapture', 'G8 The Rapture SE Crystal'):
        Has(item_names.THE_BIG_HAMMER),
    ('G9 Crystal Caverns', 'H9 Crystal Caverns'):
        Has(item_names.THE_BIG_HAMMER),
    ('H9 Crystal Caverns', 'G9 Crystal Caverns'):
        Has(item_names.THE_BIG_HAMMER),
    ('G9 The Rapture', 'G8 The Rapture'):
        Has(item_names.THE_BIG_HAMMER),
    ('G8 The Rapture', 'G9 The Rapture'):
        Has(item_names.THE_BIG_HAMMER),
    ('H2 Mystic Woods', 'I2 Mystic Woods'):
        Has(item_names.LEAFY_BOOTS),
    ('I2 Mystic Woods', 'H2 Mystic Woods'):
        Has(item_names.LEAFY_BOOTS),
    ("H5 No Man's Land", "I5 No Man's Land"):
        Has(item_names.THE_HAMMER),
    ("I5 No Man's Land", "H5 No Man's Land"):
        Has(item_names.THE_HAMMER),
    ('H6 Rainbow River Water', 'H6 Rainbow River N'):
        Has(item_names.THE_RAFT),
    ('H6 Rainbow River N', 'H6 Rainbow River Water'):
        Has(item_names.THE_RAFT),
    ('I2 Mystic Woods', 'J2 Greenwood Village'):
        Has(item_names.THE_AXE),
    ('J2 Greenwood Village', 'I2 Mystic Woods'):
        Has(item_names.THE_AXE),
    ("I7 Zombie Hydra's Cave", 'I7 The Rapture'):
        Has(item_names.THE_CANDLE),
    ('I7 The Rapture', "I7 Zombie Hydra's Cave"):
        Has(item_names.THE_CANDLE),
    ('I8 The Beyond', 'I8 The Rapture'):
        Has(item_names.WATER_ORB) & Has(item_names.EARTH_ORB) & Has(item_names.FIRE_ORB) & Has(item_names.WIND_ORB),
    ('I8 The Rapture', 'I8 The Beyond'):
        Has(item_names.WATER_ORB) & Has(item_names.EARTH_ORB) & Has(item_names.FIRE_ORB) & Has(item_names.WIND_ORB),
    ('J0 Mystic Woods', 'J0 Mystic Woods E'):
        Has(item_names.THE_STEPLADDER),
    ('J0 Mystic Woods E', 'J0 Mystic Woods'):
        Has(item_names.THE_STEPLADDER),
    ('J0 Mystic Woods', 'J0 Mystic Woods House'):
        Has(item_names.THE_STEPLADDER),
    ('J0 Mystic Woods House', 'J0 Mystic Woods'):
        Has(item_names.THE_STEPLADDER),
    ('J5 Rainbow River', 'J5 Rainbow River SW Water'):
        Has(item_names.THE_RAFT),
    ('J5 Rainbow River SW Water', 'J5 Rainbow River'):
        Has(item_names.THE_RAFT),
    ('J5 Rainbow River', 'J5/K5 Rainbow River'):
        Has(item_names.THE_AXE),
    ('J5/K5 Rainbow River', 'J5 Rainbow River'):
        Has(item_names.THE_AXE),
    ('J5/K5 Rainbow River', 'K5 Rainbow River Water'):
        Has(item_names.THE_RAFT),
    ('K5 Rainbow River Water', 'J5/K5 Rainbow River'):
        Has(item_names.THE_RAFT),
    ('J6 Rainbow River Land', 'J5/K5 Rainbow River'):
        Has(item_names.THE_AXE),
    ('J5/K5 Rainbow River', 'J6 Rainbow River Land'):
        Has(item_names.THE_AXE),
    ('J6 Rainbow River S', 'J6 Rainbow River Water'):
        Has(item_names.THE_RAFT),
    ('J6 Rainbow River Water', 'J6 Rainbow River Land'):
        Has(item_names.THE_RAFT),
    ('J6 Rainbow River Land', 'J6 Rainbow River Water'):
        Has(item_names.THE_RAFT),
    ('K2 Arcade Room', 'K2 Greenwood Village'):
        Has(item_names.THE_HAMMER),
    ('K2 Greenwood Village', 'K2 Arcade Room'):
        Has(item_names.THE_HAMMER),
    ('K5 Rainbow River', 'K5 Rainbow River N'):
        Has(item_names.THE_STEPLADDER),
    ('K5 Rainbow River N', 'K5 Rainbow River'):
        Has(item_names.THE_STEPLADDER),
    ('K5 Rainbow River', 'K5 Rainbow River SE'):
        Has(item_names.THE_BIG_HAMMER),
    ('K5 Rainbow River SE', 'K5 Rainbow River'):
        Has(item_names.THE_BIG_HAMMER),
    ('K5 Rainbow River SE', 'K5 Rainbow River SE Port'):
        Has(item_names.THE_BIG_HAMMER),
    ('K5 Rainbow River SE Port', 'K5 Rainbow River SE'):
        Has(item_names.THE_BIG_HAMMER),
    ('K5 Rainbow River Water', 'K5 Rainbow River N'):
        Has(item_names.THE_RAFT),
    ('K5 Rainbow River Water', 'K5 Rainbow River SE Port'):
        Has(item_names.THE_RAFT),
    ('K5 Rainbow River SE Port', 'K5 Rainbow River Water'):
        Has(item_names.THE_RAFT),
    ('K6 Rainbow River', 'K6 Rainbow River Water'):
        Has(item_names.THE_RAFT) & Has(item_names.THE_BIG_HAMMER),
    ('K6 Rainbow River Water', 'K6 Rainbow River'):
        Has(item_names.THE_RAFT) & Has(item_names.THE_BIG_HAMMER),
}

location_rules: Dict[str, Rule] = {
    # Add other rules here like quest NPCs or items to get to specific chests
}

def location_table() -> Dict[str, object]:
    table: Dict[str, object] = {}
    for group in (Locations.shop_items, 
                  Locations.chests, 
                  Locations.secrets, 
                  Locations.pedestals, 
                  Locations.pickups):
        for location in group:
            table[location.display_name] = location
    return table

def create_regions(world) -> None:
    table = location_table()

    regions: Dict[str, Region] = {}
    for name in [MENU_REGION, *region_data]:
        regions[name] = Region(name, world.player, world.multiworld)
        world.multiworld.regions.append(regions[name])

    regions[MENU_REGION].connect(regions[START_REGION])

    for name, data in region_data.items():
        region = regions[name]
        for location_name in data.locations:
            entry = table.get(location_name)
            region.locations.append(
                EBF5Location(world.player, location_name,
                             getattr(entry, "id", None), region))
        for target in data.region_exits or []:
            world.create_entrance(region, regions[target],
                                  connection_rules.get((name, target)))

def set_rules(world) -> None:
    for location_name, rule in location_rules.items():
        world.set_rule(world.multiworld.get_location(location_name, world.player),
                       rule)
