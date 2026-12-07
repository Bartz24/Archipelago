from enum import IntEnum
from typing import NamedTuple, Optional
from BaseClasses import Location
from worlds.ebf5.static_names.location_names import *

# Location ID limits used by generate_location_int_id
# These max consts should be well above any future limits for compatibility purposes with poptracker, etc
# Never will be > 1000 maps
MAX_MAP_IDS = 1000
# Never will be > 100 object IDs per category per map, ex: we're never going to have more than 100 chests per map
MAX_OBJECT_IDS = 100
# Never will be > 100 categories, ex: chest, shop, pickup, secret. I expect we'll go over 10 types as sanity options are added
MAX_CATEGORY_IDS = 100
# Item no is unlimited since it's the most likely to go over in terms of sanity options

class EBF5Location(Location):
    game: str = "Epic Battle Fantasy 5"

class EBF5LocationCategory(IntEnum):
    # Comment will be the game typically used type name for this category, e.g., "chest" for CHEST
    CHEST       = 0     # chest
    PEDESTAL    = 1     # pedestal
    SHOP        = 2     # shop
    PICKUP      = 3     # pickup/event
    SECRET      = 4     # secret

class LocationData(NamedTuple):
    display_name: str
    id: Optional[int]
    game_id: str
    category: EBF5LocationCategory

def type_name_to_category(type: str) -> EBF5LocationCategory:
    # Get only the string prefix of the type, e.g., "chest" from "chest0"
    type_prefix = ''.join(filter(str.isalpha, type))
    match type_prefix.lower():
        case "chest":
            return EBF5LocationCategory.CHEST
        case "pedestal":
            return EBF5LocationCategory.PEDESTAL
        case "shop":
            return EBF5LocationCategory.SHOP
        case "pickup":
            return EBF5LocationCategory.PICKUP
        case "secret":
            return EBF5LocationCategory.SECRET
        case _:
            raise ValueError(f"Unknown location type: {type}")

def validate_location_id(location_id: str) -> bool:
    """
    Validate the location IDs have 3 parts, e.g., "map0-chest0-item0"
    """
    parts = location_id.split('-')
    if len(parts) != 3:
        return False
    if not parts[0].startswith('map') or not parts[1].startswith(('chest', 'pedestal', 'shop', 'pickup', 'secret')) or not parts[2].startswith('item'):
        return False
    return True

def generate_location_int_id(game_id: str) -> int:
    """
    If the location is not map specific, use map ID 0. This ID doesn't seem to be used by the game at all so it's a safe indicator for global locations.
    """

    # Generate a consistent integer ID based on the game_id string
    # mapXXX-objYYY-itemZZZ
    # Map # (X), obj -> category, type # (Y), item # (Z)
    parts = game_id.split('-')
    map_no = int(parts[0].replace('map', ''))
    category = type_name_to_category(parts[1])
    obj_no = int(''.join(filter(str.isdigit, parts[1])))
    item_no = int(parts[2].replace('item', ''))

    # Ensure the map, object, and category numbers are within the expected ranges
    assert 0 <= map_no < MAX_MAP_IDS and 0 <= obj_no < MAX_OBJECT_IDS and 0 <= category < MAX_CATEGORY_IDS, f"Location ID out of range: {game_id}"

    # + 1 on the end is needed since AP doesn't allow a 0 ID
    return item_no * (MAX_CATEGORY_IDS * MAX_OBJECT_IDS * MAX_MAP_IDS) + category * (MAX_OBJECT_IDS * MAX_MAP_IDS) + obj_no * (MAX_MAP_IDS) + map_no + 1

'''
# For all items, the array item will look like the below
{
  location_name: LocationData(
     arbitrary item id for AP,
     game_id: chess access code, explained below
     array of item types
  )
}

# To explain the item code, look at this example
if (mapNo == 139)
{
    setArea(GLITCH_ZONE);
    ...
    maps.objectData = [ {
             "mc": "chest0",
             "type": CHEST,
             "data": [Equips.powerpaw, 1, Items.turnip, 1, Items.poptart, 1]
          }, {
             "mc": "chest1",
             "type": CHEST,
             "data": [Equips.popedress, 1, Items.bread, 1, Items.riceball, 1]
          }];
    ...
}
the location CHEST_AFTER_SNOWFLAKE_LEFT can be found here with 139-0-0,
139 for the mapNo in the if statement
0 for the index in the maps.objectData
0 for chestX, in this case chest0

It will either be chest access code will either be "{mapNo}-{chestNo}-{itemIndex}" or something epecific like "eqsh-1" for equipment shop item 1.
'''

'''
# New LocationData game_id formatting for (chests):
    <mapid>-<chestid>-<itemid>
    where
        mapid = the id of the map in mapData
        chestid = the name of the chest in mapData, e.g. "chest0" (for chests)
        itemid = the index of the item in the chest in mapData
    so, for the example above,
    "map139-chest0-item0"
    would describe the Equips.powerpaw location. This only refers to ONE stack of items in the chest now.
'''

def create_shop_location(display_name: str, game_id: str) -> LocationData:
    if not validate_location_id(game_id):
        raise ValueError(f"Invalid shoplocation ID: {game_id}")
    int_id = generate_location_int_id(game_id)
    return LocationData(display_name, int_id, game_id, EBF5LocationCategory.SHOP)

shop_items = {
    create_shop_location(EQUIPMENT_SHOP_ITEM_1, "map0-shop0-item0"),
    create_shop_location(EQUIPMENT_SHOP_ITEM_2, "map0-shop0-item1"),
    create_shop_location(EQUIPMENT_SHOP_ITEM_3, "map0-shop0-item2"),
    create_shop_location(EQUIPMENT_SHOP_ITEM_4, "map0-shop0-item3"),
    create_shop_location(EQUIPMENT_SHOP_ITEM_5, "map0-shop0-item4"),
    create_shop_location(EQUIPMENT_SHOP_ITEM_6, "map0-shop0-item5"),
    create_shop_location(EQUIPMENT_SHOP_ITEM_7, "map0-shop0-item6"),
    create_shop_location(EQUIPMENT_SHOP_ITEM_8, "map0-shop0-item7"),
    create_shop_location(EQUIPMENT_SHOP_ITEM_9, "map0-shop0-item8"),
    create_shop_location(EQUIPMENT_SHOP_ITEM_10, "map0-shop0-item9"),
    create_shop_location(EQUIPMENT_SHOP_ITEM_11, "map0-shop0-item10"),
    create_shop_location(EQUIPMENT_SHOP_ITEM_12, "map0-shop0-item11"),
    create_shop_location(EQUIPMENT_SHOP_ITEM_13, "map0-shop0-item12"),
    create_shop_location(EQUIPMENT_SHOP_ITEM_14, "map0-shop0-item13"),
    create_shop_location(EQUIPMENT_SHOP_ITEM_15, "map0-shop0-item14"),
    create_shop_location(EQUIPMENT_SHOP_ITEM_16, "map0-shop0-item15"),
    create_shop_location(EQUIPMENT_SHOP_ITEM_17, "map0-shop0-item16"),
    create_shop_location(EQUIPMENT_SHOP_ITEM_18, "map0-shop0-item17"),
    create_shop_location(EQUIPMENT_SHOP_ITEM_19, "map0-shop0-item18"),
    create_shop_location(EQUIPMENT_SHOP_ITEM_20, "map0-shop0-item19"), # Seasonal
    create_shop_location(EQUIPMENT_SHOP_ITEM_21, "map0-shop0-item20"), # Seasonal
    create_shop_location(EQUIPMENT_SHOP_ITEM_22, "map0-shop0-item21"), # Seasonal
}

def create_chest_location(display_name: str, game_id: str, category: EBF5LocationCategory = EBF5LocationCategory.CHEST) -> LocationData:    
    # Leaving category setting as an option, as some are technically SECRET in game. May want to change this later if needed.
    
    if not validate_location_id(game_id):
        raise ValueError(f"Invalid chest location ID: {game_id}")
    int_id = generate_location_int_id(game_id)
    return LocationData(display_name, int_id, game_id, category)

chests = { # Chest locations aren't visibly obvious, so I've written comments with a location that is first then world map co-ords (if on world map), then map co-ords (co-ords from EBF Wiki)
    # (From UniverseGlory) Parenthesis in the location is the entrance for a room that doesn't appear on the main map. If this includes multiple connected rooms, the entrance is treated as a header before a "|" sign.
    # (From Solanum) Locations marked with a * on their position are "minor" items (not cards/equips/skills/key items/etc). I put (one per chest of) these in for HH/WT but we're not using them yet.

    # Secret World (Undertale)
    # create_chest_location(CHEST_SECRET_WORLD_2, "138-0-0"),                                                                # E0(M04) | J04 - C02*
    # create_chest_location(CHEST_SECRET_WORLD_1, "138-1-1"),                                                                # E0(M04) | J04 - N06*
    create_chest_location(CHEST_AFTER_SNOWFLAKE_LEFT, "map139-chest0-item0"),                                                # E0(M04) | J04 | I00 - H01
    create_chest_location(CHEST_AFTER_SNOWFLAKE_RIGHT, "map139-chest1-item0"),                                               # E0(M04) | J04 | I00 - P01
    # HOPE HARBOR / WILD TROPICS    
    # create_chest_location(CHEST_OUTSIDE_JERRYS_HOUSE_LEFT, "21-1-1"),                                                      # A5 - B02*
    create_chest_location(CHEST_OUTSIDE_JERRYS_HOUSE_PUZZLE, "map21-chest2-item0"),                                          # A5 - B06
    # create_chest_location(CHEST_OUTSIDE_JERRYS_HOUSE_SHOVEL, "21-3-3"),                                                    # A5 - G01*
    # create_chest_location(CHEST_OUTSIDE_JERRYS_HOUSE_LADDER, "21-4-4"),                                                    # A5 - M09*
    # create_chest_location(CHEST_OUTSIDE_MATTS_HOUSE_CACTUS, "22-0-5", EBF5LocationCategory.SECRET),                        # B5 - O03*
    # create_chest_location(CHEST_NOLEGS_ROOM_BOTTOM_LEFT, "21-0-1"),                                                        # C5 - D08*
    # create_chest_location(CHEST_NOLEGS_ROOM_CRACKED_POT, "21-1-2", EBF5LocationCategory.SECRET),                           # C5 - J04*
    # create_chest_location(CHEST_NOLEGS_ROOM_AFTER_NOLEGS, "21-2-6"),                                                       # C5 - N02*
    # create_chest_location(CHEST_HOPE_HARBOR_SHOPS_BEHIND_LOGS, "27-0-1"),                                                  # C4 - R02*
    # create_chest_location(CHEST_HOPE_HARBOR_SHOPS_BEHIND_TREE, "27-1-2"),                                                  # C4 - S07*
    # create_chest_location(CHEST_HOPE_HARBOR_SHOPS_CHILI, "27-2-5", EBF5LocationCategory.SECRET),                           # C4 - F07*
    # create_chest_location(CHEST_HOPE_HARBOR_SHOPS_LOGS, "27-3-6", EBF5LocationCategory.SECRET),                            # C4 - O01*
    create_chest_location(CHEST_WILD_TROPICS_ENTRANCE_TOP_RIGHT, "map26-chest1-item1"),                                      # B4 - P01
    # create_chest_location(CHEST_WILD_TROPICS_ENTRANCE_CENTER, "26-1-2"),                                                   # B4 - H07*
    # create_chest_location(CHEST_WILD_TROPICS_ENTRANCE_BOTTOM_LEFT, "26-2-3"),                                              # B4 - E10*
    # create_chest_location(CHEST_WILD_TROPICS_ENTRANCE_TOP_LEFT, "26-3-4"),                                                 # B4 - C01*
    # create_chest_location(CHEST_WILD_TROPICS_WELL_ROOM_TOP_RIGHT, "26-4-5"),                                               # B4 - R05*
    # create_chest_location(CHEST_WILD_TROPICS_ENTRANCE_GRASS, "25-0-1"),                                                    # A4 - S01*
    # create_chest_location(CHEST_WILD_TROPICS_WELL_ROOM_PUZZLE, "25-1-2"),                                                  # A4 - C01*
    # create_chest_location(CHEST_WILD_TROPICS_WELL_ROOM_BOTTOM_LEFT, "25-2-3"),                                             # A4 - B09*
    # create_chest_location(CHEST_WILD_TROPICS_WELL_ROOM_CACTUS, "25-3-5", EBF5LocationCategory.SECRET),                     # A4 - E05*
    # create_chest_location(CHEST_WILD_TROPICS_WELL_ROOM_ROOT, "25-4-6", EBF5LocationCategory.SECRET),                       # A4 - P01*
    # create_chest_location(CHEST_WILD_TROPICS_FARM_BLOCK_BOTTOM_LEFT, "29-0-1"),                                            # A3 - B10*
    create_chest_location(CHEST_WILD_TROPICS_FARM_BLOCK_ENEMY, "map29-chest2-item0"),                                        # A3 - C06
    create_chest_location(CHEST_WILD_TROPICS_FARM_BLOCK_PUZZLE, "map29-chest3-item0"),                                       # A3 - B02
    # create_chest_location(CHEST_WILD_TROPICS_FARM_BLOCK_BOTTOM_RIGHT, "29-3-4"),                                           # A3 - S10*
    # create_chest_location(CHEST_WILD_TROPICS_FARM_BLOCK_KEG, "29-4-5", EBF5LocationCategory.SECRET),                       # A3 - B08*
    # create_chest_location(CHEST_WILD_TROPICS_FARM_BLOCK_PUMPKIN, "29-5-6", EBF5LocationCategory.SECRET),                   # A3 - M06*
    # create_chest_location(CHEST_WILD_TROPICS_FARM_BLOCK_GARLIC, "29-6-7", EBF5LocationCategory.SECRET),                    # A3 - Q06*
    # create_chest_location(CHEST_WILD_TROPICS_MIDDLE_AREA_BAT, "30-0-1"),                                                   # B3 - N10*
    # create_chest_location(CHEST_WILD_TROPICS_MIDDLE_AREA_BOTTOM_LEFT, "30-1-2"),                                           # B3 - B10*
    create_chest_location(CHEST_WILD_TROPICS_MIDDLE_AREA_RIGHT_ENTRANCE_CHEST_RIGHT, "map30-chest3-item0"),                  # B3 - S04
    # create_chest_location(CHEST_WILD_TROPICS_MIDDLE_AREA_RIGHT_ENTRANCE_CHEST_LEFT, "30-3-4"),                             # B3 - Q05*
    create_chest_location(CHEST_WILD_TROPICS_MIDDLE_AREA_SECRET_BUSH, "map30-chest5-item0", EBF5LocationCategory.SECRET),    # B3 - B01
    # create_chest_location(CHEST_WILD_TROPICS_MONOLITH_LEFT, "31-0-1"),                                                     # C3 - J10*
    # create_chest_location(CHEST_WILD_TROPICS_MONOLITH_RIGHT, "31-1-2"),                                                    # C3 - R10*
    create_chest_location(CHEST_WILD_TROPICS_OUTSIDE_KITCHEN_HIDDEN, "map35-chest1-item0"),                                  # C2 - G10 note: there is technically a visible chest here.
    # create_chest_location(CHEST_WILD_TROPICS_OUTSIDE_KITCHEN_LOGS, "35-2-6", EBF5LocationCategory.SECRET),                 # C2 - K04*
    # create_chest_location(PICKUP_SHOVEL, "33-??-??", EBF5LocationCategory.PICKUP),                                         # A2 - K06 TODO: INVESTIGATE ACQUIRING SHOVEL - Bartz: This is a pedestal, so will handle later
    create_chest_location(CHEST_WILD_TROPICS_MARKET_BEHIND_ENEMY, "map33-chest1-item0"),                                     # A2 - P02
    create_chest_location(CHEST_WILD_TROPICS_MARKET_BEHIND_DIRT, "map33-chest2-item0"),                                      # A2 - C01
    create_chest_location(CHEST_WILD_TROPICS_MARKET_BEHIND_FOOD_SHOP, "map33-chest3-item0"),                                 # A2 - L02
    create_chest_location(CHEST_WILD_TROPICS_MARKET_BEHIND_HIGHER_PATH, "map33-chest4-item0"),                               # A2 - O06
    # create_chest_location(CHEST_WILD_TROPICS_MARKET_LEFT, "33-6-5"),                                                       # A2 - B07*
    # create_chest_location(CHEST_WILD_TROPICS_MARKET_MEAT, "33-7-6"),                                                       # A2 - L07*
    # create_chest_location(CHEST_WILD_TROPICS_NATALIE_RIGHT, "34-0-1"),                                                     # B2 - N03*
    # create_chest_location(CHEST_WILD_TROPICS_NATALIE_LEFT, "34-1-2"),                                                      # B2 - F03*
    create_chest_location(CHEST_MATTS_HOUSE_OTHER_ROOM, "map152-chest0-item1"),                                              # B5(H05) - R05
    # create_chest_location(CHEST_MATTS_HOUSE_FRIDGE, "152-4-1", EBF5LocationCategory.SECRET),                               # B5(H05) -JF03*
    create_chest_location(CHEST_MATTS_HOUSE_LEFT_SOCK_DRAWER, "map152-chest2-item0", EBF5LocationCategory.SECRET),           # B5(H05) - D03
    create_chest_location(CHEST_MATTS_HOUSE_RIGHT_SOCK_DRAWER, "map152-chest3-item0", EBF5LocationCategory.SECRET),          # B5(H05) - F03
    # create_chest_location(CHEST_MATTS_HOUSE_ARCADE_REWARD, "152-7-4"),                                                     # B5(H05) - G07*
    create_chest_location(CHEST_DRAGON_ARMOR_CAVE_BEHIND_ENEMY_LEFT, "map166-chest0-item1"),                                 # C3(G04) - D07
    create_chest_location(CHEST_DRAGON_ARMOR_CAVE_BEHIND_ENEMY_RIGHT, "map166-chest1-item0"),                                # C3(G04) - R05
    # create_chest_location(CHEST_DRAGON_ARMOR_CAVE_BOTTOM, "166-2-2"),                                                      # C3(G04) - J10*
    create_chest_location(CHEST_DRAGON_ARMOR_CAVE_CENTER, "map166-chest2-item0"),                                            # C3(G04) - L06
    create_chest_location(CHEST_PHOENIX_ARCADE_BOTTOM_LEFT_0, "map324-chest0-item0"),                                        # C3(G04) | A05 - C04
    create_chest_location(CHEST_PHOENIX_ARCADE_BOTTOM_LEFT_2, "map324-chest0-item2"),                                        # C3(G04) | A05 - C04
    create_chest_location(CHEST_INDYS_CAVE_BLOCK_PUZZLE_TOP, "map167-chest0-item0"),                                         # C3(R07) - R05
    create_chest_location(CHEST_INDYS_CAVE_BLOCK_PUZZLE_BOTTOM, "map167-chest1-item0"),                                      # C3(R07) - R06
    # create_chest_location(CHEST_INDYS_CAVE_ENEMY, "167-3-2"),                                                              # C3(R07) - G03*
    # create_chest_location(CHEST_JERRYS_HOUSE_DRESSER, "150-1-0", EBF5LocationCategory.SECRET),                             # A5(N03) - G03*
    # create_chest_location(CHEST_JERRYS_HOUSE_CHEST, "150-2-1"),                                                            # A5(N03) - M04*
    # create_chest_location(CHEST_JERRYS_BASEMENT_LEFT, "151-0-1"),                                                          # A5(N03) | I04 - E09*
    # create_chest_location(CHEST_JERRYS_BASEMENT_RIGHT, "151-1-2"),                                                         # A5(N03) | I04 - Q08*
    # create_chest_location(CHEST_WILD_TROPICS_MATERIAL_SHOP_CHEST, "153-3-0"),                                              # C4(K03) - N05*
    # create_chest_location(CHEST_WILD_TROPICS_FOOD_SHOP_CHEST, "154-3-0"),                                                  # C4(D06) - F08*
    # create_chest_location(CHEST_WILD_TROPICS_FOOD_SHOP_SECOND_FLOOR, "155-1-0"),                                           # C4(D06) | M04 - J09*
    # create_chest_location(CHEST_WILD_TROPICS_KITCHEN_HIDDEN, "156-1-0"),                                                   # C2(F05) - P04*
    # create_chest_location(CHEST_WILD_TROPICS_KITCHEN_FRIDGE, "156-2-1", EBF5LocationCategory.SECRET),                      # C2(F05) - H04*
    # create_chest_location(CHEST_WILD_TROPICS_KITCHEN_OVEN, "156-3-2", EBF5LocationCategory.SECRET),                        # C2(F05) - J04*
    # create_chest_location(CHEST_WILD_TROPICS_EQUIP_SHOP_CHEST, "157-2-0"),                                                 # C2(Q02) - E04*
    # create_chest_location(CHEST_WILD_TROPICS_EQUIP_SHOP_BASEMENT_RIGHT, "158-0-0"),                                        # C2(Q02) | C2 - P03*
    # create_chest_location(CHEST_WILD_TROPICS_EQUIP_SHOP_BASEMENT_LEFT, "158-1-1"),                                         # C2(Q02) | C2 - E04*
    create_chest_location(CHEST_HOPE_HARBOR_EAST_COAST_1_ENEMY, "map36-chest1-item0"),                                       # D2 - B02
    # create_chest_location(CHEST_HOPE_HARBOR_AFTER_LAURELIN_LEFT, "36-2-2"),                                                # D2 - Q07*
    create_chest_location(CHEST_HOPE_HARBOR_AFTER_LAURELIN_RIGHT, "map36-chest3-item0"),                                     # D2 - S07
    create_chest_location(CHEST_HOPE_HARBOR_AFTER_LAURELIN_MIDDLE, "map36-chest4-item0"),                                    # D2 - R07
    # create_chest_location(CHEST_HOPE_HARBOR_EAST_COAST_1_RAFT, "36-5-5"),                                                  # D2 - B02*
    create_chest_location(CHEST_HOPE_HARBOR_EAST_COAST_2_BOTTOM_ENEMY, "map32-chest1-item1"),                                # D3 - S10
    create_chest_location(CHEST_HOPE_HARBOR_EAST_COAST_2_BEHIND_TENT, "map32-chest2-item0"),                                 # D3 - P04
    create_chest_location(CHEST_HOPE_HARBOR_EAST_COAST_2_TOP_ENEMY, "map32-chest3-item0"),                                   # D3 - S01
    # create_chest_location(CHEST_HOPE_HARBOR_EAST_COAST_2_FISH, "32-5-5", EBF5LocationCategory.SECRET),                     # D3 - M06*
    # create_chest_location(CHEST_HOPE_HARBOR_EAST_COAST_2_TENT, "32-6-6"),                                                  # D3 - P07*
    # create_chest_location(CHEST_HOPE_HARBOR_EAST_COAST_3_BOTTOM_RIGHT, "28-1-1"),                                          # D4 - Q10*
    # create_chest_location(CHEST_HOPE_HARBOR_EAST_COAST_3_BOTTOM_LEFT, "28-2-2"),                                           # D4 - B09*
    create_chest_location(CHEST_HOPE_HARBOR_EAST_COAST_3_BEHIND_ENEMY, "map28-chest3-item0"),                                # D4 - M10
    # create_chest_location(CHEST_HOPE_HARBOR_EAST_COAST_3_CACTUS, "28-4-5", EBF5LocationCategory.SECRET),                   # D4 - B01*
    create_chest_location(CHEST_HOPE_HARBOR_BEHIND_ICE_CAVE, "map24-chest1-item0"),                                          # D5 - R02
    # create_chest_location(CHEST_HOPE_HARBOR_JOTUN_ROOM_LEFT, "24-1-2"),                                                    # D5 - C07*
    create_chest_location(CHEST_HOPE_HARBOR_OUTSIDE_ICE_CAVE_LEFT, "map24-chest3-item0"),                                    # D5 - M07
    create_chest_location(CHEST_HOPE_HARBOR_OUTSIDE_ICE_CAVE_MIDDLE, "map24-chest4-item0"),                                  # D5 - N08
    # create_chest_location(CHEST_HOPE_HARBOR_OUTSIDE_ICE_CAVE_RIGHT, "24-4-5"),                                             # D5 - R08*
    # create_chest_location(CHEST_HOPE_HARBOR_JOTUN_ROOM_BONE, "24-5-6", EBF5LocationCategory.SECRET),                       # D5 - B01*
    create_chest_location(CHEST_HOPE_HARBOR_ARCADE_LEFT_0, "map331-chest0-item0"),                                           # C2(H05) | H03 - D05
    create_chest_location(CHEST_HOPE_HARBOR_ARCADE_LEFT_1, "map331-chest0-item1"),                                           # C2(H05) | H03 - D05
    create_chest_location(CHEST_HOPE_HARBOR_ARCADE_BOTTOM_LEFT, "map331-chest1-item2"),                                      # C2(H05) | H03 - G08
    #   ICE CAVE
    create_chest_location(CHEST_ICE_CAVE_ROOM_2_BEHIND_ENEMY, "map19-chest2-item1"),                                         # D5(P06) | D4 - K09
    create_chest_location(CHEST_ICE_CAVE_ROOM_3_BEHIND_ENEMY, "map20-chest2-item0"),                                         # D5(P06) | E3 - S03
    #       FREEZEFLAME DUNGEON
    create_chest_location(CHEST_FREEZEFLAME_DUNGEON_BEHIND_ENEMY_LEFT, "map201-chest0-item0"),                               # D5(P06) | E2 - D03
    create_chest_location(CHEST_FREEZEFLAME_DUNGEON_BEHIND_ENEMY_RIGHT, "map201-chest2-item0"),                              # D5(P06) | E2 - M08
    create_chest_location(CHEST_FREEZEFLAME_DUNGEON_ICE_BLOCK_PUZZLE_ROOM, "map200-chest2-item0"),                           # D5(P06) | D2 - B04
    create_chest_location(CHEST_FREEZEFLAME_DUNGEON_ICE_SLIDE_PUZZLE_ROOM, "map203-chest1-item0"),                           # D5(P06) | D1 - B06
    create_chest_location(CHEST_FREEZEFLAME_DUNGEON_FIRE_BLOCK_PUZZLE_ROOM, "map202-chest2-item0"),                          # D5(P06) | F2 - Q06
    create_chest_location(CHEST_FREEZEFLAME_DUNGEON_FIRE_COMBAT_ROOM_LAST, "map205-chest1-item0"),                           # D5(P06) | F1 - R06
    create_chest_location(CHEST_FREEZEFLAME_DUNGEON_BOSS_ROOM_ICE_TOP, "map206-chest0-item0"),                               # D5(P06) | E0 - D02
    create_chest_location(CHEST_FREEZEFLAME_DUNGEON_BOSS_ROOM_FIRE_TOP, "map206-chest1-item0"),                              # D5(P06) | E0 - P02
    create_chest_location(CHEST_FREEZEFLAME_DUNGEON_BOSS_ROOM_FIRE_MIDDLE, "map206-chest3-item0"),                           # D5(P06) | E0 - R03
    create_chest_location(CHEST_FREEZEFLAME_DUNGEON_BOSS_ROOM_FIRE_BOTTOM, "map206-chest4-item0"),                           # D5(P06) | E0 - Q05
    #   GRAND GALLERY
    create_chest_location(CHEST_GRAND_GALLERY_ENTRANCE, "map38-chest3-item0"),                                               # B1 - Q08
    create_chest_location(CHEST_GRAND_GALLERY_LEFT_HALL, "map40-chest0-item1"),                                              # A0 - L05
    create_chest_location(CHEST_GRAND_GALLERY_LEFT_TOP_KEY, "map40-chest1-item1"),                                           # A0 - B05
    create_chest_location(CHEST_GRAND_GALLERY_LEFT_MIDDLE_KEY, "map40-chest2-item1"),                                        # A0 - B06
    create_chest_location(CHEST_GRAND_GALLERY_LEFT_BOTTOM_KEY, "map40-chest3-item1"),                                        # A0 - B07
    create_chest_location(CHEST_GRAND_GALLERY_LEFT_MAZE_RIGHT, "map37-chest1-item0"),                                        # A1 - P10 
    create_chest_location(CHEST_GRAND_GALLERY_LEFT_MAZE_LEFT, "map37-chest4-item0"),                                         # A1 - C08
    create_chest_location(CHEST_GRAND_GALLERY_RIGHT_MAZE_BEHIND_ENEMY_LEFT, "map39-chest2-item0"),                           # C1 - G10
    create_chest_location(CHEST_GRAND_GALLERY_RIGHT_MAZE_ANGEL_STATUE_LEFT, "map39-chest4-item0"),                           # C1 - K08
    create_chest_location(CHEST_GRAND_GALLERY_RIGHT_MAZE_ANGEL_STATUE_RIGHT, "map39-chest5-item0"),                          # C1 - M08
    create_chest_location(CHEST_GRAND_GALLERY_RIGHT_TOP_KEY, "map42-chest1-item1"),                                          # C0 - S05
    create_chest_location(CHEST_GRAND_GALLERY_RIGHT_MIDDLE_KEY, "map42-chest2-item1"),                                       # C0 - S06
    create_chest_location(CHEST_GRAND_GALLERY_RIGHT_BOTTOM_KEY, "map42-chest3-item1"),                                       # C0 - S07
    create_chest_location(CHEST_GRAND_GALLERY_80_MEDALS_ROOM, "map336-chest0-item1"),                                        # C0(R03) - G06
    create_chest_location(CHEST_GRAND_GALLERY_50_MEDALS_ROOM_BEHIND_LEFT_ENEMY, "map162-chest2-item0"),                      # C0(N03) - F04
    create_chest_location(CHEST_GRAND_GALLERY_50_MEDALS_ROOM_BEHIND_RIGHT_ENEMY, "map162-chest5-item1"),                     # C0(N03) - R04
    create_chest_location(CHEST_GRAND_GALLERY_40_MEDALS_ROOM_BEHIND_LEFT_ENEMY, "map160-chest2-item1"),                      # C0(D04) - B03
    create_chest_location(CHEST_GRAND_GALLERY_40_MEDALS_ROOM_BEHIND_RIGHT_ENEMY, "map160-chest5-item1"),                     # C0(D04) - R03
    create_chest_location(CHEST_GRAND_GALLERY_20_MEDALS_ROOM_BEHIND_LEFT_ENEMY, "map159-chest5-item1"),                      # A0(G03) - D07
    create_chest_location(CHEST_GRAND_GALLERY_20_MEDALS_ROOM_BEHIND_RIGHT_ENEMY, "map159-chest2-item1"),                     # A0(G03) - R07
    create_chest_location(CHEST_GRAND_GALLERY_90_MEDALS_ROOM_LEFT, "map335-chest0-item0"),                                   # A0(K03) - O03
    create_chest_location(CHEST_GRAND_GALLERY_90_MEDALS_ROOM_RIGHT, "map335-chest1-item0"),                                  # A0(K03) - S03
    create_chest_location(CHEST_GRAND_GALLERY_30_MEDALS_ROOM_BEHIND_LEFT_ENEMY, "map161-chest3-item1"),                      # A0(Q04) - E08
    create_chest_location(CHEST_GRAND_GALLERY_30_MEDALS_ROOM_BEHIND_RIGHT_ENEMY, "map161-chest5-item1"),                     # A0(Q04) - Q08
    create_chest_location(CHEST_GRAND_GALLERY_70_MEDALS_ROOM_TOP, "map164-chest4-item0"),                                    # B0(D04) - B07
    create_chest_location(CHEST_GRAND_GALLERY_70_MEDALS_ROOM_BOTTOM, "map164-chest3-item0"),                                 # B0(D04) - B08
    create_chest_location(CHEST_GRAND_GALLERY_60_MEDALS_ROOM_PUZZLE, "map165-chest4-item1"),                                 # B0(O04) - S07
    create_chest_location(CHEST_GRAND_GALLERY_60_MEDALS_ROOM_BEHIND_ENEMY, "map165-chest3-item0"),                           # B0(O04) - T04
    # NO MAN'S LAND
    create_chest_location(CHEST_NO_MANS_LAND_HARBOR_SECRET, "map44-chest1-item0"),                                           # E3 - B09
    create_chest_location(CHEST_NO_MANS_LAND_HARBOR_BEHIND_ENEMY, "map45-chest2-item0"),                                     # E4 - Q07
    create_chest_location(CHEST_NO_MANS_LAND_SOUTH_WEST_BEHIND_ENEMY, "map46-chest1-item0"),                                 # E5 - C05
    create_chest_location(CHEST_NO_MANS_LAND_SOUTH_ROOM_2_BEHIND_ENEMY, "map48-chest2-item0"),                               # G5 - P03
    create_chest_location(CHEST_NO_MANS_LAND_ARCADE_ROOM_0, "map323-chest0-item0"),                                          # H5(D05) - C03
    create_chest_location(CHEST_NO_MANS_LAND_ARCADE_ROOM_2, "map323-chest0-item2"),                                          # H5(D05) - C03
    create_chest_location(CHEST_NO_MANS_LAND_EXIT_FORTRESS_LEFT, "map50-chest3-item0"),                                      # I5 - J03
    create_chest_location(CHEST_NO_MANS_LAND_EXIT_FORTRESS_MIDDLE, "map50-chest2-item0"),                                    # I5 - K02
    create_chest_location(CHEST_NO_MANS_LAND_EXIT_FORTRESS_RIGHT, "map50-chest1-item0"),                                     # I5 - Q02
    #   IRON FORTRESS
    create_chest_location(CHEST_IRON_FORTRESS_SUB_ENTRANCE, "map59-chest1-item1"),                                           # E3(Q03) - E08
    create_chest_location(CHEST_IRON_FORTRESS_SUB_ENTRANCE_MAGNET, "map59-chest2-item0"),                                    # E3(Q03) - K04
    create_chest_location(CHEST_IRON_FORTRESS_SUB_EXIT_BEHIND_ENEMY, "map51-chest1-item0"),                                  # F3 - B10
    create_chest_location(CHEST_IRON_FORTRESS_SUB_EXIT_LADDER, "map51-chest4-item0"),                                        # F3 - T08
    create_chest_location(CHEST_IRON_FORTRESS_SUB_EXIT_LEO_TOILET, "map51-chest6-item0"),                                    # F3 - J02
    create_chest_location(CHEST_IRON_FORTRESS_STORAGE_ROOM_BOTTOM_LEFT, "map55-chest3-item0"),                               # F4 - B09
    create_chest_location(CHEST_IRON_FORTRESS_STORAGE_ROOM_PAINTING, "map55-chest1-item0"),                                  # F4 - C01
    create_chest_location(CHEST_IRON_FORTRESS_STORAGE_ROOM_PUZZLE, "map55-chest4-item0"),                                    # F4 - R09
    create_chest_location(CHEST_IRON_FORTRESS_MONOLITH, "map56-chest6-item0"),                                               # G4 - I05
    create_chest_location(CHEST_IRON_FORTRESS_MONOLITH_ROOM_BEHIND_TOP_ENEMY, "map56-chest1-item0"),                         # G4 - Q02
    create_chest_location(CHEST_IRON_FORTRESS_MONOLITH_ROOM_BEHIND_BOTTOM_ENEMY, "map56-chest2-item0"),                      # G4 - S10
    create_chest_location(CHEST_IRON_FORTRESS_MIDBOSS_ROOM_BEHIND_LANCE, "map52-chest1-item0"),                              # G3 - P02
    create_chest_location(CHEST_IRON_FORTRESS_MIDBOSS_ROOM_BEHIND_ENEMY, "map52-chest2-item0"),                              # G3 - R08
    create_chest_location(CHEST_IRON_FORTRESS_NATALIE_ROOM, "map53-chest3-item1"),                                           # H3 - H02
    create_chest_location(CHEST_IRON_FORTRESS_LOWER_ARROW_ROOM_ABDUL_CELL, "map58-chest2-item0"),                            # I4 - B10
    create_chest_location(CHEST_IRON_FORTRESS_LOWER_ARROW_ROOM_SECRET_STORAGE_LEFT, "map58-chest3-item0"),                   # I4 - O02
    create_chest_location(CHEST_IRON_FORTRESS_LOWER_ARROW_ROOM_SECRET_STORAGE_RIGHT, "map58-chest4-item0"),                  # I4 - P02
    create_chest_location(CHEST_IRON_FORTRESS_UPPER_ARROW_ROOM, "map54-chest3-item1"),                                      # I3 - E06
    #   MINESHAFT MAZE
    create_chest_location(CHEST_MINESHAFT_MAZE_UPPER_LIGHT_PUZZLE_ROOM, "map208-chest0-item0"),                              # I5(F04) | M2(I04) - O05
    create_chest_location(CHEST_MINESHAFT_MAZE_UPPER_LIGHT_PUZZLE_ROOM, "map208-chest0-item1"),                              # I5(F04) | M2(I04) - O05
    create_chest_location(CHEST_MINESHAFT_MAZE_SHOOTING_STAR, "map207-chest0-item0"),                                        # I5(F04) | M4 - J05
    create_chest_location(CHEST_MINESHAFT_MAZE_EARTHS_WHISPER, "map207-chest3-item1"),                                       # I5(F04) | H7 - J06
    create_chest_location(CHEST_MINESHAFT_MAZE_LOWER_LIGHT_PUZZLE_ROOM_LEFT, "map210-chest0-item0"),                         # I5(F04) | M7(L04) - C07
    create_chest_location(CHEST_MINESHAFT_MAZE_LOWER_LIGHT_PUZZLE_ROOM_RIGHT, "map210-chest1-item0"),                        # I5(F04) | M7(L04) - R06
    create_chest_location(CHEST_MINESHAFT_MAZE_BOSS_ROOM_BOTTOM, "map209-chest4-item0"),                                     # I5(F04) | H9(K06) - D09
    create_chest_location(CHEST_MINESHAFT_MAZE_BOSS_ROOM_LEFT, "map209-chest3-item0"),                                       # I5(F04) | H9(K06) - B06
    create_chest_location(CHEST_MINESHAFT_MAZE_BOSS_ROOM_RIGHT, "map209-chest1-item0"),                                      # I5(F04) | H9(K06) - R06
    # RAINBOW RIVER
    create_chest_location(CHEST_RAINBOW_RIVER_FORTRESS_SECRET, "map60-chest2-item0"),                                        # J5 - C03
    create_chest_location(CHEST_RAINBOW_RIVER_MIDDLE_ISLAND, "map61-chest4-item0"),                                          # K5 - C05
    create_chest_location(CHEST_RAINBOW_RIVER_RIGHT_ISLAND_BOTTOM, "map61-chest1-item0"),                                    # K5 - N07
    create_chest_location(CHEST_RAINBOW_RIVER_RIGHT_ISLAND_TOP, "map61-chest0-item0"),                                       # K5 - S01
    create_chest_location(CHEST_RAINBOW_RIVER_STREAM_10, "map99-chest7-item1"),                                              # K6 - M07
    create_chest_location(CHEST_RAINBOW_RIVER_STREAM_8, "map97-chest7-item0"),                                               # I6 - C11
    create_chest_location(CHEST_RAINBOW_RIVER_STREAM_6, "map95-chest0-item0"),                                               # G6 - C04
    create_chest_location(CHEST_RAINBOW_RIVER_STREAM_5_RIGHT, "map94-chest3-item0"),                                         # F6 - Q09
    create_chest_location(CHEST_RAINBOW_RIVER_STREAM_5_BOTTOM, "map94-chest2-item0"),                                        # F6 - N11
    create_chest_location(CHEST_RAINBOW_RIVER_STREAM_3, "map92-chest7-item0"),                                               # D6 - N06
    create_chest_location(CHEST_RAINBOW_RIVER_STREAM_2_SECRET, "map91-chest4-item1"),                                        # C6 - G04
    create_chest_location(CHEST_RAINBOW_RIVER_STREAM_2_ENEMY, "map91-chest3-item0"),                                         # C6 - Q06
    create_chest_location(CHEST_RAINBOW_RIVER_STREAM_1_FROM_VALLEY, "map90-chest2-item0"),                                   # B6 - C10
    create_chest_location(CHEST_RAINBOW_RIVER_ARCADE_REWARD_LEFT, "map333-chest0-item1"),                                    # K5(O06) - F06
    # GREENWOOD VILLAGE
    create_chest_location(CHEST_GREENWOOD_VILLAGE_FARM, "map62-chest1-item1"),                                               # J4 - H06
    create_chest_location(CHEST_GREENWOOD_VILLAGE_BARN_LEFT, "map172-chest0-item0"),                                         # J4(K03) - F05
    create_chest_location(CHEST_GREENWOOD_VILLAGE_BARN_RIGHT, "map172-chest1-item0"),                                        # J4(K03) - H05
    create_chest_location(CHEST_GREENWOOD_VILLAGE_JAMIES_HOUSE_LEFT, "map175-chest1-item0"),                                 # K4(P03) - B05
    create_chest_location(CHEST_GREENWOOD_VILLAGE_JAMIES_HOUSE_RIGHT, "map175-chest3-item0"),                                # K4(P03) - S03
    create_chest_location(CHEST_GREENWOOD_VILLAGE_JAMIES_BASEMENT_LEFT, "map176-chest2-item0"),                              # K4(P03)(L02) - A07
    create_chest_location(CHEST_GREENWOOD_VILLAGE_JAMIES_BASEMENT_BOTTOM, "map176-chest0-item0"),                            # K4(P03)(L02) - M08
    create_chest_location(CHEST_GREENWOOD_VILLAGE_JAMIES_BASEMENT_TOP, "map176-chest1-item1"),                               # K4(P03)(L02) - K02
    create_chest_location(CHEST_GREENWOOD_VILLAGE_BEHIND_RANDYS_HOUSE, "map65-chest1-item0"),                                # K3 - P02
    create_chest_location(CHEST_GREENWOOD_VILLAGE_EQUIPMENT_SHOP_LEFT_DRAWER, "map169-chest3-item0"),                        # K3(J04) - G05
    create_chest_location(CHEST_GREENWOOD_VILLAGE_EQUIPMENT_SHOP_RIGHT_DRAWER, "map169-chest2-item0"),                       # K3(J04) - H05
    create_chest_location(CHEST_GREENWOOD_VILLAGE_EQUIPMENT_SHOP_SECRET_ROOM, "map169-chest1-item0"),                        # K3(J04) - R03
    create_chest_location(CHEST_GREENWOOD_VILLAGE_RANDYS_HOUSE_DRAWER, "map171-chest1-item1"),                               # K3(P06) - N04
    create_chest_location(CHEST_GREENWOOD_VILLAGE_STATUES, "map67-chest2-item0"),                                            # K2 - S02
    create_chest_location(CHEST_GREENWOOD_VILLAGE_STATUE_ROOM_SECRET_PATH, "map67-chest1-item0"),                            # K2 - B04    
    create_chest_location(CHEST_GREENWOOD_VILLAGE_MATERIALS_SHOP, "map177-chest0-item1"),                                    # K2(F08) - L05
    create_chest_location(CHEST_GREENWOOD_VILLAGE_BOSH_ARCADE_LEFT, "map332-chest0-item0"),                                  # K2(D05) - G05 
    create_chest_location(CHEST_GREENWOOD_VILLAGE_BOSH_ARCADE_RIGHT, "map332-chest1-item0"),                                 # K2(D05) - N05
    create_chest_location(CHEST_GREENWOOD_VILLAGE_OUTSIDE_ANNAS_HOUSE_TARGET, "map68-chest4-item0"),                         # J1 - B08
    create_chest_location(CHEST_GREENWOOD_VILLAGE_ANNAS_HOUSE_BRONZE_TOP_LEFT, "map173-chest0-item0"),                       # J1(L06) | J1 - F05
    create_chest_location(CHEST_GREENWOOD_VILLAGE_ANNAS_HOUSE_BRONZE_BOTTOM_LEFT, "map173-chest3-item0"),                    # J1(L06) | J1 - F08
    create_chest_location(CHEST_GREENWOOD_VILLAGE_ANNAS_HOUSE_BRONZE_BOTTOM_RIGHT, "map173-chest4-item0"),                   # J1(L06) | J1 - O08
    create_chest_location(CHEST_GREENWOOD_VILLAGE_ANNAS_HOUSE_DRAWER, "map173-chest1-item0"),                                # J1(L06) | J1 - L02
    create_chest_location(CHEST_GREENWOOD_VILLAGE_BLOCK_PUZZLE, "map69-chest1-item0"),                                       # K1 - B01
    create_chest_location(CHEST_GREENWOOD_VILLAGE_EGG_SHRINE, "map69-chest4-item0"),                                         # K1 - L06
    create_chest_location(CHEST_GREENWOOD_VILLAGE_ORB_SHRINE_BEHIND_ENEMY, "map71-chest2-item0"),                            # K0 - C09
    create_chest_location(CHEST_GREENWOOD_VILLAGE_ORB_SHRINE_ORB_SECRET, "map71-chest3-item0"),                              # K0 - I03
    create_chest_location(CHEST_GREENWOOD_VILLAGE_TOTOM_ARCADE_REWARD, "map322-chest0-item0"),                               # K0(B01) - K07
    create_chest_location(CHEST_GREENWOOD_VILLAGE_TOTOM_ARCADE_LEFT_SECRET, "map322-chest1-item1"),                          # K0(B01) - B08
    #   LIBRARY
    create_chest_location(CHEST_LIBRARY_MIDDLE_ROOM_BEHIND_CAT_WIZARD, "map338-chest1-item0"),                               # J3(G06) | J2 - E02
    create_chest_location(CHEST_LIBRARY_MIDDLE_ROOM_BEHIND_PAPER_BOSS_LEFT, "map338-chest3-item0"),                          # J3(G06) | J2 - H03
    create_chest_location(CHEST_LIBRARY_MIDDLE_ROOM_BEHIND_PAPER_BOSS_RIGHT, "map338-chest4-item0"),                         # J3(G06) | J2 - L03
    create_chest_location(CHEST_LIBRARY_LEFT_ROOM_BEHIND_WISE_MIRROR, "map337-chest0-item0"),                                # J3(G06) | I2 - D08
    create_chest_location(CHEST_LIBRARY_LEFT_ROOM_PAPER_STACK, "map337-chest3-item0"),                                       # J3(G06) | I2 - D04
    create_chest_location(CHEST_LIBRARY_RIGHT_ROOM_BOOKSHELF, "map339-chest2-item1"),                                        # J3(G06) | K2 - H06
    # MYSTIC WOODS
    create_chest_location(CHEST_MYSTIC_WOODS_I2_TOP_RIGHT, "map85-chest1-item0"),                                            # I2 - S03
    create_chest_location(CHEST_MYSTIC_WOODS_H2_SQUID, "map84-chest1-item0"),                                                # H2 - F06
    create_chest_location(CHEST_MYSTIC_WOODS_G2_SLIME, "map83-chest2-item0"),                                                # G2 - B09
    create_chest_location(CHEST_MYSTIC_WOODS_F2_TOP_RIGHT, "map82-chest1-item0"),                                            # F2 - R02
    create_chest_location(CHEST_MYSTIC_WOODS_I1_TOP_LEFT_2, "map80-chest1-item0"),                                           # I1 - C02
    create_chest_location(CHEST_MYSTIC_WOODS_I1_TOP_HIDDEN, "map80-chest4-item0"),                                           # I1 - E01
    create_chest_location(CHEST_MYSTIC_WOODS_H1_PUZZLE, "map79-chest2-item0"),                                               # H1 - F08
    create_chest_location(CHEST_MYSTIC_WOODS_G1_TOP_HIDDEN, "map78-chest3-item0"),                                           # G1 - F08
    create_chest_location(CHEST_MYSTIC_WOODS_F1_PUZZLE_RIGHT, "map77-chest1-item0"),                                         # F1 - K03
    create_chest_location(CHEST_MYSTIC_WOODS_F1_SECRET_CODE, "map77-chest5-item0"),                                          # F1 - P10
    create_chest_location(CHEST_MYSTIC_WOODS_J0_LEAFY_BOOTS, "map70-chest3-item1"),                                          # J0 - R05
    create_chest_location(CHEST_MYSTIC_WOODS_J0_BOTTOM_LEFT, "map70-chest4-item0"),                                          # J0 - C10
    create_chest_location(CHEST_MYSTIC_WOODS_G0_TOP_HIDDEN, "map73-chest0-item0"),                                           # G0 - M01
    create_chest_location(CHEST_MYSTIC_WOODS_G0_LEFT, "map73-chest2-item0"),                                                 # G0 - E08
    create_chest_location(CHEST_MYSTIC_WOODS_F0_STEPLADDER, "map72-chest0-item1"),                                           # F0 - D06
    create_chest_location(CHEST_MYSTIC_WOODS_F0_TOP_RIGHT_HIDDEN, "map72-chest3-item1"),                                     # F0 - S02
    create_chest_location(CHEST_MYSTIC_WOODS_E2_ABOVE_LAURELIN, "map81-chest0-item0"),                                       # E2 - J01
    create_chest_location(CHEST_MYSTIC_WOODS_LEFT_TREE_LOWER_SPIKES, "map178-chest0-item0"),                                 # F1(D04) - H02
    create_chest_location(CHEST_MYSTIC_WOODS_LEFT_TREE_UPPER_HIDDEN_LEFT, "map179-chest2-item0"),                            # F0(O05) - Q09
    create_chest_location(CHEST_MYSTIC_WOODS_LEFT_TREE_UPPER_HIDDEN_RIGHT, "map179-chest3-item0"),                           # F0(O05) - S09
    create_chest_location(CHEST_MYSTIC_WOODS_SHOP_BED, "map181-chest3-item0", EBF5LocationCategory.SECRET),                  # H0(E08) - E08
    create_chest_location(CHEST_MYSTIC_WOODS_ARCADE_REWARD_CHEST, "map330-chest0-item0", EBF5LocationCategory.SECRET),       # F1(O05) | N05 - H06
    #   DEATHLY HOLLOWS
    create_chest_location(CHEST_DEATHLY_HOLLOWS_ENTRANCE_CENTER_HIDDEN, "map191-chest0-item0"),                              # D2(R02) - H06
    create_chest_location(CHEST_DEATHLY_HOLLOWS_TELPERION_REWARD_LOWER_LEFT, "map190-chest1-item0"),                         # D2(R02) | E09 | L06 - C08
    create_chest_location(CHEST_DEATHLY_HOLLOWS_TELPERION_REWARD_BOTTOM, "map190-chest2-item0"),                             # D2(R02) | E09 | L06 - E11
    create_chest_location(CHEST_DEATHLY_HOLLOWS_TELPERION_REWARD_TOP, "map190-chest3-item0"),                                # D2(R02) | E09 | L06 - F04
    create_chest_location(CHEST_DEATHLY_HOLLOWS_TELPERION_ROOM_RIGHT, "map190-chest5-item0"),                                # D2(R02) | E09 | L06 - R07
    create_chest_location(CHEST_DEATHLY_HOLLOWS_RIGHT_ROOM_LEFT_CODE, "map194-chest0-item0"),                                # D2(R02) | E09 | T06 - E03
    create_chest_location(CHEST_DEATHLY_HOLLOWS_RIGHT_ROOM_RIGHT_CODE, "map194-chest1-item0"),                               # D2(R02) | E09 | T06 - Q06
    create_chest_location(CHEST_DEATHLY_HOLLOWS_LEFT_ROOM_PUZZLE, "map192-chest1-item0"),                                    # D2(R02) | E09 | A05 - R04
    create_chest_location(CHEST_DEATHLY_HOLLOWS_BOTTOM_ROOM_SPIKES, "map196-chest1-item0"),                                  # D2(R02) | E09 | O11 - R03
    create_chest_location(CHEST_DEATHLY_HOLLOWS_TOP_ROOM_PUZZLE, "map195-chest2-item0"),                                     # D2(R02) | E09 | F00 - R04
    #   FORGOTTEN RUINS
    create_chest_location(CHEST_FORGOTTEN_RUINS_ENTRANCE_TOP, "map86-chest3-item0"),                                         # D1 - K01
    create_chest_location(CHEST_FORGOTTEN_RUINS_FLOWER_ROOM_TOP_LEFT, "map87-chest0-item0"),                                 # D0 - B03
    create_chest_location(CHEST_FORGOTTEN_RUINS_FLOWER_ROOM_CODE_1, "map87-chest2-item1"),                                   # D0 - J06
    create_chest_location(CHEST_FORGOTTEN_RUINS_FLOWER_ROOM_CODE_2, "map87-chest4-item1"),                                   # D0 - K06
    create_chest_location(CHEST_FORGOTTEN_RUINS_FLOWER_ROOM_CODE_4, "map87-chest5-item0"),                                   # D0 - K07
    create_chest_location(CHEST_FORGOTTEN_RUINS_FLOWER_ROOM_WINGED_BOOTS, "map87-chest6-item1"),                             # D0 - O01
    create_chest_location(CHEST_FORGOTTEN_RUINS_TEMPLE_ENTRANCE_TOP_LEFT, "map88-chest0-item0"),                             # E0 - E02
    create_chest_location(CHEST_FORGOTTEN_RUINS_TEMPLE_ENTRANCE_TOP_HIDDEN, "map88-chest1-item1"),                           # E0 - G01
    create_chest_location(CHEST_FORGOTTEN_RUINS_TEMPLE_TOP_LEFT_LOCKED, "map137-chest0-item0"),                              # E0(M04) - B05
    create_chest_location(CHEST_FORGOTTEN_RUINS_TEMPLE_BOTTOM_LEFT_LOCKED, "map137-chest1-item0"),                           # E0(M04) - B07
    create_chest_location(CHEST_FORGOTTEN_RUINS_TEMPLE_TOP_RIGHT_LOCKED, "map137-chest2-item0"),                             # E0(M04) - R05
    create_chest_location(CHEST_FORGOTTEN_RUINS_TEMPLE_BOTTOM_RIGHT_LOCKED, "map137-chest3-item0"),                          # E0(M04) - R07
    # FROZEN VALLEY
    create_chest_location(CHEST_FROZEN_VALLEY_C7_TOP_LEFT, "map102-chest0-item0"),                                           # C7 - C01
    create_chest_location(CHEST_FROZEN_VALLEY_C8_BOTTOM_LEFT_HIDDEN, "map105-chest2-item0"),                                 # C8 - C10
    create_chest_location(CHEST_FROZEN_VALLEY_C8_TENT, "map105-chest7-item1"),                                               # C8 - R07
    create_chest_location(CHEST_FROZEN_VALLEY_B8_TOP, "map104-chest0-item1"),                                                # B8 - M01
    create_chest_location(CHEST_FROZEN_VALLEY_B8_BLOCK_PUZZLE, "map104-chest3-item0"),                                       # B8 - M01
    create_chest_location(CHEST_FROZEN_VALLEY_B7_BELOW_ICE, "map101-chest0-item1"),                                          # B7 - O10
    create_chest_location(CHEST_FROZEN_VALLEY_A6_ABOVE_ICE, "map89-chest2-item1"),                                           # A6 - K01
    create_chest_location(CHEST_FROZEN_VALLEY_A6_RIGHT, "map89-chest3-item0"),                                               # A6 - Q04
    create_chest_location(CHEST_FROZEN_VALLEY_A8_ABOVE_ICE, "map103-chest0-item0"),                                          # A8 - Q01
    create_chest_location(CHEST_FROZEN_VALLEY_A9_BEHIND_MAMMOTH, "map106-chest2-item0"),                                     # A9 - F10
    create_chest_location(CHEST_FROZEN_VALLEY_A7_BOTTOM_RIGHT_HIDDEN, "map100-chest0-item1"),                                # A7 - S09
    create_chest_location(CHEST_FROZEN_VALLEY_B9_SPIKED_BOOTS, "map107-chest0-item1"),                                       # B9 - O03
    create_chest_location(CHEST_FROZEN_VALLEY_C9_POSEIDON_REWARD_1, "map108-chest1-item0"),                                  # C9 - K08
    create_chest_location(CHEST_FROZEN_VALLEY_C9_POSEIDON_REWARD_2, "map108-chest2-item0"),                                  # C9 - L08
    create_chest_location(CHEST_FROZEN_VALLEY_C9_POSEIDON_REWARD_3, "map108-chest3-item0"),                                  # C9 - K10
    create_chest_location(CHEST_FROZEN_VALLEY_C9_POSEIDON_REWARD_4, "map108-chest4-item0"),                                  # C9 - L10
    create_chest_location(CHEST_FROZEN_VALLEY_UNDERGROUND_BOTTOM, "map327-chest0-item0"),                                    # A8(F04) - H10
    create_chest_location(CHEST_FROZEN_VALLEY_SPACE_ARCADE_LEFT, "map328-chest0-item1"),                                     # A8(F04) | K10 - H10
    # REDPINE TOWN
    create_chest_location(CHEST_REDPINE_LOWER_GRAVEYARD_TOP_RIGHT, "map113-chest1-item0"),                                   # E8 - Q01
    create_chest_location(CHEST_REDPINE_ROKUS_HOUSE_BOTTOM_RIGHT, "map116-chest1-item0"),                                    # E9 - P09
    create_chest_location(CHEST_REDPINE_OUTSIDE_MATERIAL_SHOP_TOP_RIGHT_HIDDEN, "map111-chest1-item0"),                      # F7 - P03
    create_chest_location(CHEST_REDPINE_EQUIP_SHOP_BEHIND_LEFT_COUNTER, "map168-chest2-item0"),                              # D8(F05) - F05
    create_chest_location(CHEST_REDPINE_EQUIP_SHOP_BEHIND_RIGHT_COUNTER, "map168-chest3-item0"),                             # D8(F05) - Q05
    create_chest_location(CHEST_REDPINE_STABLE_BLOCK_PUZZLE, "map186-chest0-item0"),                                         # F7(K04) - G06
    create_chest_location(CHEST_REDPINE_MAUSOLEUM_BOTTOM_LEFT, "map187-chest1-item0"),                                       # E7(M06) - F09
    create_chest_location(CHEST_REDPINE_ARCADE_RIGHT, "map321-chest0-item0"),                                                # F9(S11) - L04
    create_chest_location(CHEST_REDPINE_ARCADE_LEFT, "map321-chest1-item1"),                                                 # F9(S11) - G05
    # CRYSTAL CAVERNS
    create_chest_location(CHEST_CRYSTAL_CAVERNS_VULCAN_ROOM_SECRET_ENTRANCE, "map212-chest3-item0"),                         # F9(D03) | left, down, left, D04 - I09
    create_chest_location(CHEST_CRYSTAL_CAVERNS_VULCAN_REWARD_UPPER_0, "map212-chest4-item0"),                               # F9(D03) | left, down, left, D04 - N02
    create_chest_location(CHEST_CRYSTAL_CAVERNS_VULCAN_REWARD_UPPER_1, "map212-chest4-item1"),                               # F9(D03) | left, down, left, D04 - N02
    create_chest_location(CHEST_CRYSTAL_CAVERNS_VULCAN_REWARD_LOWER_0, "map212-chest5-item0"),                               # F9(D03) | left, down, left, D04 - P07
    create_chest_location(CHEST_CRYSTAL_CAVERNS_LEFT_2_BOTTOM_HIDDEN, "map214-chest0-item0"),                                # F9(D03) | left, down - D10
    create_chest_location(CHEST_CRYSTAL_CAVERNS_LEFT_2_PUZZLE_REWARD_LEFT, "map214-chest1-item0"),                           # F9(D03) | left, down - G02
    create_chest_location(CHEST_CRYSTAL_CAVERNS_LEFT_1_PUZZLE_REWARD_RIGHT, "map215-chest2-item0"),                          # F9(D03) | left - Q02
    create_chest_location(CHEST_CRYSTAL_CAVERNS_CENTER_TOP_MIDDLE, "map216-chest1-item0"),                                   # F9(D03) - J02
    create_chest_location(CHEST_CRYSTAL_CAVERNS_RIGHT_1_TOP_MIDDLE_RIGHT, "map217-chest2-item0"),                            # F9(D03) | right - K01
    create_chest_location(CHEST_CRYSTAL_CAVERNS_RIGHT_2_TOP_MIDDLE, "map218-chest1-item0"),                                  # F9(D03) | right, right - L01
    create_chest_location(CHEST_CRYSTAL_CAVERNS_ICE_HYDRA_ROOM_TOP_HIDDEN, "map219-chest0-item0"),                           # F9(D03) | right, right, right - M01
    create_chest_location(CHEST_CRYSTAL_CAVERNS_ICE_HYDRA_REWARD_TOP, "map219-chest1-item0"),                                # F9(D03) | right, right, right - M01
    create_chest_location(CHEST_CRYSTAL_CAVERNS_ICE_HYDRA_REWARD_RIGHT_MIDDLE, "map219-chest4-item0"),                       # F9(D03) | right, right, right - M01
    # THE RAPTURE
    create_chest_location(CHEST_RAPTURE_H8_BOTTOM_LEFT, "map124-chest0-item0"),                                              # H8 - D10
    create_chest_location(CHEST_RAPTURE_H8_TOP_SECRET, "map124-chest1-item0", EBF5LocationCategory.SECRET),                  # H8 - I02
    create_chest_location(CHEST_RAPTURE_G9_LEVER_CHEST, "map128-chest3-item0"),                                              # G9 - N08
    create_chest_location(CHEST_RAPTURE_G9_CLOUD_CHEST, "map128-chest4-item0"),                                              # G9 - I10
    create_chest_location(CHEST_RAPTURE_H9_CLOUD_CHEST, "map129-chest4-item0"),                                              # H9 - N09
    create_chest_location(CHEST_RAPTURE_I9_BEHIND_BLUE_CREEP, "map130-chest0-item0"),                                        # I9 - B02
    create_chest_location(CHEST_RAPTURE_G7_BIG_HAMMER, "map118-chest5-item1"),                                               # G7 - P09
    create_chest_location(CHEST_RAPTURE_H7_CENTER_CHEST, "map119-chest2-item0"),                                             # H7 - J04
    create_chest_location(CHEST_RAPTURE_I7_TOP_LEFT, "map120-chest1-item0"),                                                 # I7 - D01
    create_chest_location(CHEST_RAPTURE_BONE_HYDRA_CAVE_LIGHTS, "map189-chest5-item0"),                                      # I7(F05) - D01
    create_chest_location(CHEST_RAPTURE_ARCADE_REWARD_LEFT_0, "map326-chest0-item0"),                                        # I7(F05) | G09 - D01
    create_chest_location(CHEST_RAPTURE_ARCADE_REWARD_LEFT_1, "map326-chest0-item1"),                                        # I7(F05) | G09 - D01
    create_chest_location(CHEST_RAPTURE_ARCADE_REWARD_RIGHT, "map326-chest2-item0"),                                         # I7(F05) | G09 - S07
    # LAVA LAKE
    create_chest_location(CHEST_LAVA_LAKE_J8_TOP_HIDDEN, "map126-chest1-item0"),                                             # J8 - I04
    create_chest_location(CHEST_LAVA_LAKE_K8_RIGHT, "map127-chest5-item0"),                                                  # K8 - S08
    create_chest_location(CHEST_LAVA_LAKE_J9_TILE_PUZZLE, "map131-chest0-item1"),                                            # J9 - D01
    create_chest_location(CHEST_LAVA_LAKE_K7_FROM_TOP, "map122-chest3-item0"),                                               # K7 - I04
    create_chest_location(CHEST_LAVA_LAKE_J7_CANDLE, "map121-chest5-item1"),                                                 # J7 - Q02
    # TEMPLE OF TRIALS
    create_chest_location(CHEST_TEMPLE_OF_TRIALS_MATTEUS_REWARD, "map197-chest0-item0"),                                     # K7(O02) - C06
    create_chest_location(CHEST_TEMPLE_OF_TRIALS_NATALIA_REWARD, "map197-chest1-item0"),                                     # K7(O02) - E05
    create_chest_location(CHEST_TEMPLE_OF_TRIALS_LANCELOT_REWARD, "map197-chest2-item0"),                                    # K7(O02) - O05
    create_chest_location(CHEST_TEMPLE_OF_TRIALS_ANNABELLE_REWARD, "map197-chest3-item0"),                                   # K7(O02) - Q06
    create_chest_location(CHEST_TEMPLE_OF_TRIALS_GOD_REWARD_LEFT, "map199-chest0-item0"),                                    # K7(O02) | J05 - G06
    create_chest_location(CHEST_TEMPLE_OF_TRIALS_GOD_REWARD_RIGHT_0, "map199-chest1-item0"),                                 # K7(O02) | J05 - M06
    create_chest_location(CHEST_TEMPLE_OF_TRIALS_GOD_REWARD_RIGHT_2, "map199-chest1-item2"),                                 # K7(O02) | J05 - M06
    # THE BEYOND
    # There are no key item chests in the beyond
    # GLITCH ZONE / THE VOID
    create_chest_location(CHEST_GLITCH_B9_BEHIND_DRAGON, "map143-chest0-item1"),                                             # B9(G10) - I07
    create_chest_location(CHEST_GLITCH_B9_FREE, "map143-chest1-item0"),                                                      # B9(G10) - I07
    create_chest_location(CHEST_GLITCH_G5_BEHIND_CAT, "map144-chest0-item0"),                                                # G5(M11) - E07
    create_chest_location(CHEST_GLITCH_H2_BEHIND_BUSH, "map145-chest0-item0"),                                               # H2(H05) - C05
    create_chest_location(CHEST_GLITCH_B2_BEHIND_BOULDER, "map146-chest0-item0"),                                            # B2(I05) - I08
    create_chest_location(CHEST_GLITCH_B2_BEHIND_BAT, "map146-chest1-item0"),                                                # B2(I05) - M04
    create_chest_location(CHEST_THE_VOID_REWARD_LEFT, "map148-chest0-item1"),                                                # D8(R02) | J0 - J07
    create_chest_location(CHEST_THE_VOID_REWARD_RIGHT, "map148-chest2-item1"),                                               # D8(R02) | J0 - L07
    create_chest_location(CHEST_THE_VOID_ROCKS_RIGHT, "map148-chest3-item2"),                                                # D8(R02) | J0 - L07
    # THE GREAT SEA
    create_chest_location(CHEST_THE_SEA_SECRET_ROOM_WAIT, "map301-chest0-item1"),                                            # lol - I04
    create_chest_location(CHEST_THE_SEA_ARCADE_REWARD_0, "map320-chest0-item0"),                                             # sea arcade room - J05
    create_chest_location(CHEST_THE_SEA_ARCADE_REWARD_1, "map320-chest0-item1"),                                             # sea arcade room - J05
    create_chest_location(CHEST_THE_SEA_ARCADE_HIDDEN, "map320-chest1-item1"),                                               # sea arcade room - J05
    # DATA BUNKER
    create_chest_location(CHEST_DATA_BUNKER_UPPER_CABINET, "map315-chest5-item0", EBF5LocationCategory.SECRET),              # upper bunker - I03   TODO: Bartz: Leaving "secrets" here for now but may want to move it
    create_chest_location(CHEST_DATA_BUNKER_MIDDLE_SLIMES_REWARD_0, "map316-chest1-item0"),                                  # middle bunker - B04
    create_chest_location(CHEST_DATA_BUNKER_MIDDLE_SLIMES_REWARD_2, "map316-chest1-item2"),                                  # middle bunker - B04
    create_chest_location(CHEST_DATA_BUNKER_MIDDLE_TREES_REWARD_0, "map316-chest2-item0"),                                   # middle bunker - H04
    create_chest_location(CHEST_DATA_BUNKER_MIDDLE_TREES_REWARD_1, "map316-chest2-item1"),                                   # middle bunker - H04
    create_chest_location(CHEST_DATA_BUNKER_MIDDLE_TURTLES_REWARD_0, "map316-chest3-item0"),                                 # middle bunker - B06
    create_chest_location(CHEST_DATA_BUNKER_MIDDLE_TURTLES_REWARD_2, "map316-chest3-item2"),                                 # middle bunker - B06
    create_chest_location(CHEST_DATA_BUNKER_MIDDLE_BEES_REWARD_0, "map316-chest4-item0"),                                    # middle bunker - H08
    create_chest_location(CHEST_DATA_BUNKER_MIDDLE_BEES_REWARD_1, "map316-chest4-item1"),                                    # middle bunker - H08
    create_chest_location(CHEST_DATA_BUNKER_MIDDLE_SLINGERS_REWARD_0, "map316-chest5-item0"),                                # middle bunker - P03
    create_chest_location(CHEST_DATA_BUNKER_MIDDLE_SLINGERS_REWARD_2, "map316-chest5-item2"),                                # middle bunker - P03
    create_chest_location(CHEST_DATA_BUNKER_MIDDLE_CLAYS_REWARD_0, "map316-chest6-item0"),                                   # middle bunker - R03
    create_chest_location(CHEST_DATA_BUNKER_MIDDLE_CLAYS_REWARD_1, "map316-chest6-item1"),                                   # middle bunker - R03
    create_chest_location(CHEST_DATA_BUNKER_MIDDLE_FLOWERS_REWARD_0, "map316-chest7-item0"),                                 # middle bunker - P06
    create_chest_location(CHEST_DATA_BUNKER_MIDDLE_FLOWERS_REWARD_2, "map316-chest7-item2"),                                 # middle bunker - P06
    create_chest_location(CHEST_DATA_BUNKER_MIDDLE_CRYSTALS_REWARD_0, "map316-chest8-item0"),                                # middle bunker - S06
    create_chest_location(CHEST_DATA_BUNKER_MIDDLE_CRYSTALS_REWARD_1, "map316-chest8-item1"),                                # middle bunker - S06
    create_chest_location(CHEST_DATA_BUNKER_LOWER_EBF1AND2_REWARD, "map317-chest2-item1"),                                   # lower bunker - D03
    create_chest_location(CHEST_DATA_BUNKER_LOWER_EBF3AND4_REWARD, "map317-chest3-item1"),                                   # lower bunker - P03
    # BATTLE ARENA
    create_chest_location(CHEST_BATTLE_ARENA_ENTRANCE_LEFT_REWARD, "map313-chest0-item1"),                                   # arena entrance - E09
    create_chest_location(CHEST_BATTLE_ARENA_ENTRANCE_RIGHT_REWARD, "map313-chest1-item1"),                                  # arena entrance - P09
    create_chest_location(CHEST_BATTLE_ARENA_MATT_REWARD, "map314-chest0-item0"),                                            # arena rear - E03
    create_chest_location(CHEST_BATTLE_ARENA_NATALIE_REWARD, "map314-chest1-item0"),                                         # arena rear - H03
    create_chest_location(CHEST_BATTLE_ARENA_LANCE_REWARD, "map314-chest2-item0"),                                           # arena rear - K03
    create_chest_location(CHEST_BATTLE_ARENA_ANNA_REWARD, "map314-chest3-item0"),                                            # arena rear - N03
    create_chest_location(CHEST_BATTLE_ARENA_NOLEGS_REWARD, "map314-chest4-item0"),                                          # arena rear - Q03    
}

secrets = {
    # TODO: Add a helper create method first, but secrets are effectively chest game IDs, they'll just have a different AP category
}

pedestals = {
    # TODO: Add a helper create method first
}

pickups = {
    # TODO: Add a helper create method first
}

def build_location_name_to_id_table():
    # Update this if we add new categories
    location_datas = list(chests) + list(secrets.values()) + list(pedestals.values()) + list(pickups.values())

    location_name_to_id = {}
    for i in range(len(location_datas)):
        location_name_to_id[location_datas[i].game_id] = location_datas[i].id
    
    return location_name_to_id

location_table = build_location_name_to_id_table()
