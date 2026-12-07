
from enum import IntEnum
from typing import NamedTuple
from BaseClasses import Item, ItemClassification
from worlds.ebf5.static_names.item_names import *

class EBF5Item(Item):
    game: str = "Epic Battle Fantasy 5"
 
class EBF5ItemCategory(IntEnum): 
    KEY_ITEM        = 1
    SWORD           = 2
    STAFF           = 3
    GUN             = 4
    BOW             = 5
    TOY             = 6
    MALE_HATS       = 7
    MALE_ARMOR      = 8
    FEMALE_HATS     = 9
    FEMALE_ARMOR    = 10
    FLAIR           = 11
    CARD            = 12
    SKILL           = 13
    LIMIT_BREAK     = 14
    CRAFTING        = 15
    FOOD            = 16
    BOOSTER         = 17

class ItemData(NamedTuple):
    display_name: str
    id: int
    sid: str
    category: EBF5ItemCategory
    classification: ItemClassification
    is_unique: bool = True
    max_amount: int = 1 # 0 max_amount means no limit

    def is_equipment(self) -> bool:
        return self.category in {
            EBF5ItemCategory.SWORD,
            EBF5ItemCategory.STAFF,
            EBF5ItemCategory.GUN,
            EBF5ItemCategory.BOW,
            EBF5ItemCategory.MALE_HATS,
            EBF5ItemCategory.MALE_ARMOR,
            EBF5ItemCategory.FEMALE_HATS,
            EBF5ItemCategory.FEMALE_ARMOR,
            EBF5ItemCategory.FLAIR
        }

def create_new_item(name: str, sid: str, category: EBF5ItemCategory, classification: ItemClassification, sub_index: int, is_unique: bool = True, max_amount: int = 1):
    # Use category int * 100000 + sub_index as the item ID
    item_id = category.value * 100000 + sub_index
    return ItemData(name, item_id, sid, category, classification, is_unique=is_unique, max_amount=max_amount)

# Set of all item data
# Do NOT change item numeric IDs unless necessary. This breaks compatibility with older ap worlds (and eventually external tools like poptrackers).
all_items = {
    # Swords
    create_new_item(ULTRA_PRO_9000X, "ultrapro9000", EBF5ItemCategory.SWORD, ItemClassification.useful, 0), # Starting Equipment
    create_new_item(HEAVENS_GATE, "heavensgate", EBF5ItemCategory.SWORD, ItemClassification.useful, 1),
    create_new_item(BERZERKER, "berzerker", EBF5ItemCategory.SWORD, ItemClassification.useful, 2),
    create_new_item(INFERNO, "inferno", EBF5ItemCategory.SWORD, ItemClassification.useful, 3),
    create_new_item(ICE_NEEDLE, "iceneedle", EBF5ItemCategory.SWORD, ItemClassification.useful, 4),
    create_new_item(LIGHTNING_SHARD, "lightningbolt", EBF5ItemCategory.SWORD, ItemClassification.useful, 5),
    create_new_item(SAPPHIRE_SAINT, "sapphiresaint", EBF5ItemCategory.SWORD, ItemClassification.useful, 6),
    create_new_item(BLACK_FANG, "poisonfang", EBF5ItemCategory.SWORD, ItemClassification.useful, 7), # Shop
    create_new_item(THE_CHOPPER, "thechopper", EBF5ItemCategory.SWORD, ItemClassification.useful, 8),
    create_new_item(GIANT_SLAYER, "giantslayer", EBF5ItemCategory.SWORD, ItemClassification.useful, 9), # Shop
    create_new_item(HYPER_DRILL, "hypderdrill", EBF5ItemCategory.SWORD, ItemClassification.useful, 10),
    create_new_item(EMERALD_SMASHER, "emeraldsmasher", EBF5ItemCategory.SWORD, ItemClassification.useful, 11),
    create_new_item(DEVILS_FORK, "devilsfork", EBF5ItemCategory.SWORD, ItemClassification.useful, 12),
    create_new_item(CLUB_OF_WITHERING, "clubofwithering", EBF5ItemCategory.SWORD, ItemClassification.useful, 13),
    create_new_item(CRIMSON_RAZORBACK, "crimsonrazorback", EBF5ItemCategory.SWORD, ItemClassification.useful, 14),
    create_new_item(DRAGONS_FEATHER, "dragonsfeather", EBF5ItemCategory.SWORD, ItemClassification.useful, 15),
    create_new_item(GOLDEN_AXE, "goldenaxe", EBF5ItemCategory.SWORD, ItemClassification.useful, 16),
    create_new_item(DARK_STALKER, "darkstalker", EBF5ItemCategory.SWORD, ItemClassification.useful, 17),
    create_new_item(FUSION_BLADE, "fusionblade", EBF5ItemCategory.SWORD, ItemClassification.useful, 18),
    create_new_item(SOUL_EATER, "souleather", EBF5ItemCategory.SWORD, ItemClassification.useful, 19),
    create_new_item(LOVE_BLADE, "loveblade", EBF5ItemCategory.SWORD, ItemClassification.useful, 20), # Seasonal

    # Staves
    create_new_item(DARK_TOOTH, "darktooth", EBF5ItemCategory.STAFF, ItemClassification.useful, 0), # Starting Equipment
    create_new_item(SOL_SPEAR, "solspear", EBF5ItemCategory.STAFF, ItemClassification.useful, 1),
    create_new_item(ARCTIC_TRIDENT, "arctictrident", EBF5ItemCategory.STAFF, ItemClassification.useful, 2),
    create_new_item(WRATH_OF_ZEUS, "wrathofzeus", EBF5ItemCategory.STAFF, ItemClassification.useful, 3),
    create_new_item(DRUID_STAFF, "druidstaff", EBF5ItemCategory.STAFF, ItemClassification.useful, 4),
    create_new_item(NIMBUS_ROD, "nimbusrod", EBF5ItemCategory.STAFF, ItemClassification.useful, 5), # Shop
    create_new_item(DRAGON_WINGS, "dragonwings", EBF5ItemCategory.STAFF, ItemClassification.useful, 6),
    create_new_item(GIGAVOLT, "gigavolt", EBF5ItemCategory.STAFF, ItemClassification.useful, 7),
    create_new_item(ALCHEMY_SET, "alchemyset", EBF5ItemCategory.STAFF, ItemClassification.useful, 8),
    create_new_item(KALADANDA, "kaladanda", EBF5ItemCategory.STAFF, ItemClassification.useful, 9),
    create_new_item(WRECKING_ROD, "wreckingrod", EBF5ItemCategory.STAFF, ItemClassification.useful, 10),
    create_new_item(ELDERS_WISDOM, "elderswisdom", EBF5ItemCategory.STAFF, ItemClassification.useful, 11),
    create_new_item(OBSIDIAN_STAFF, "obsidianstaff", EBF5ItemCategory.STAFF, ItemClassification.useful, 12),
    create_new_item(CELTIC_CROSS, "celticcross", EBF5ItemCategory.STAFF, ItemClassification.useful, 13),
    create_new_item(THE_KNIFE, "knife", EBF5ItemCategory.STAFF, ItemClassification.useful, 14),
    create_new_item(PAPER_FAN, "paperfan", EBF5ItemCategory.STAFF, ItemClassification.useful, 15),
    create_new_item(OAK_STAFF, "oakstaff", EBF5ItemCategory.STAFF, ItemClassification.useful, 16),
    create_new_item(BEHOLDING_EYE, "beholdingeye", EBF5ItemCategory.STAFF, ItemClassification.useful, 17),
    create_new_item(SOUL_CRUSHER, "soulcrusher", EBF5ItemCategory.STAFF, ItemClassification.useful, 18),
    create_new_item(SHOOTING_STAR, "shootingstar", EBF5ItemCategory.STAFF, ItemClassification.useful, 19),
    create_new_item(SLIME_STAFF, "slimestaff", EBF5ItemCategory.STAFF, ItemClassification.useful, 20), # Shop, Seasonal

    # Guns
    create_new_item(SHADOW_BLASTER, "shadowblaster", EBF5ItemCategory.GUN, ItemClassification.useful, 0), # Starting Equipment
    create_new_item(NITRO_BOMBER_XL, "nitrobomber", EBF5ItemCategory.GUN, ItemClassification.useful, 1),
    create_new_item(HELLFIRE_SHOTGUN, "hellfireshotgun", EBF5ItemCategory.GUN, ItemClassification.useful, 2),
    create_new_item(THUNDER_CORE, "thundercore", EBF5ItemCategory.GUN, ItemClassification.useful, 3),
    create_new_item(DEEP_BLUE, "deepblue", EBF5ItemCategory.GUN, ItemClassification.useful, 4),
    create_new_item(CHAINSAW_GUN, "chainsawgun", EBF5ItemCategory.GUN, ItemClassification.useful, 5),
    create_new_item(VORTEX_CANNON, "vortexcannon", EBF5ItemCategory.GUN, ItemClassification.useful, 6), # Shop
    create_new_item(SUB_ZERO, "subzero", EBF5ItemCategory.GUN, ItemClassification.useful, 7),
    create_new_item(BIOHAZARD_BLASTER, "biohazardblaster", EBF5ItemCategory.GUN, ItemClassification.useful, 8),
    create_new_item(CRYSTAL_WING, "crystalwing", EBF5ItemCategory.GUN, ItemClassification.useful, 9),
    create_new_item(HEAVY_CLAW, "heavyclaw", EBF5ItemCategory.GUN, ItemClassification.useful, 10),
    create_new_item(SOUL_PISTOL, "soulpistol", EBF5ItemCategory.GUN, ItemClassification.useful, 11),
    create_new_item(SUPER_SNIPE_ZX, "supersnipe", EBF5ItemCategory.GUN, ItemClassification.useful, 12),
    create_new_item(COCONUT_SHOOTER, "coconutshooter", EBF5ItemCategory.GUN, ItemClassification.useful, 13),
    create_new_item(FLAME_TITAN, "flametitan", EBF5ItemCategory.GUN, ItemClassification.useful, 14),
    create_new_item(HEARTSTOPPER, "heartstopper", EBF5ItemCategory.GUN, ItemClassification.useful, 15),
    create_new_item(GUNGNIR, "gungnir", EBF5ItemCategory.GUN, ItemClassification.useful, 16),
    create_new_item(SPINE_SNAPPER, "spinesnapper", EBF5ItemCategory.GUN, ItemClassification.useful, 17),
    create_new_item(DESERT_SCORPION, "desertscorpion", EBF5ItemCategory.GUN, ItemClassification.useful, 18),
    create_new_item(ACCELERATOR, "accelerator", EBF5ItemCategory.GUN, ItemClassification.useful, 19),
    create_new_item(GREEN_GOLIATH, "greengoliath", EBF5ItemCategory.GUN, ItemClassification.useful, 20),

    # Bows
    create_new_item(FAIRY_BOW, "fairybow", EBF5ItemCategory.BOW, ItemClassification.useful, 0), # Starting Equipment
    create_new_item(COLD_STEEL, "coldsteel", EBF5ItemCategory.BOW, ItemClassification.useful, 1),
    create_new_item(THORS_HAMMER, "thorshammer", EBF5ItemCategory.BOW, ItemClassification.useful, 2),
    create_new_item(AQUAMARINE, "aquamarine", EBF5ItemCategory.BOW, ItemClassification.useful, 3),
    create_new_item(GAIAS_GIFT, "gaiasgift", EBF5ItemCategory.BOW, ItemClassification.useful, 4),
    create_new_item(CRIMSON_DRAGON, "crimsondragon", EBF5ItemCategory.BOW, ItemClassification.useful, 5),
    create_new_item(IRON_TUSK, "irontusk", EBF5ItemCategory.BOW, ItemClassification.useful, 6),
    create_new_item(FENRIRS_JAW, "fenrirsjaw", EBF5ItemCategory.BOW, ItemClassification.useful, 7), # Shop
    create_new_item(THE_DECEASED, "thedeceased", EBF5ItemCategory.BOW, ItemClassification.useful, 8),
    create_new_item(JUGGERNAUT, "juggernaut", EBF5ItemCategory.BOW, ItemClassification.useful, 9),
    create_new_item(EMERALD_CYCLONE, "emeraldcyclone", EBF5ItemCategory.BOW, ItemClassification.useful, 10),
    create_new_item(EAGLE_EYE, "eagleeye", EBF5ItemCategory.BOW, ItemClassification.useful, 11),
    create_new_item(THE_STINGER, "thestinger", EBF5ItemCategory.BOW, ItemClassification.useful, 12),
    create_new_item(CHIEFTAINS_HORNS, "chieftainshorns", EBF5ItemCategory.BOW, ItemClassification.useful, 13),
    create_new_item(REGAL_TURTLE, "regalturtle", EBF5ItemCategory.BOW, ItemClassification.useful, 14),
    create_new_item(ALCHEMISTS_BOW, "alchemistsbow", EBF5ItemCategory.BOW, ItemClassification.useful, 15), # Shop
    create_new_item(BLACK_WIDOW, "blackwidow", EBF5ItemCategory.BOW, ItemClassification.useful, 16),
    create_new_item(ANGEL_WING, "angelwing", EBF5ItemCategory.BOW, ItemClassification.useful, 17),
    create_new_item(SHARANGA, "sharanga", EBF5ItemCategory.BOW, ItemClassification.useful, 18),
    create_new_item(EARTHS_WHISPER, "earthswhisper", EBF5ItemCategory.BOW, ItemClassification.useful, 19),
    create_new_item(HEAVENS_VOICE, "heavensvoice", EBF5ItemCategory.BOW, ItemClassification.useful, 20), # Seasonal

    # Toys
    create_new_item(STEEL_BUCKLER, "steelbuckler", EBF5ItemCategory.TOY, ItemClassification.useful, 0), # Starting Equipment
    create_new_item(BANDIT_BLADE, "banditblade", EBF5ItemCategory.TOY, ItemClassification.useful, 1),
    create_new_item(NEON_LIGHTBULB, "neonlightbulb", EBF5ItemCategory.TOY, ItemClassification.useful, 2),
    create_new_item(HONJO_MASAMUNE, "masamune", EBF5ItemCategory.TOY, ItemClassification.useful, 3),
    create_new_item(RIOT_SHIELD, "riotshield", EBF5ItemCategory.TOY, ItemClassification.useful, 4),
    create_new_item(LEAF_SHIELD, "leafshield", EBF5ItemCategory.TOY, ItemClassification.useful, 5),
    create_new_item(STAR_HAMMER, "starhammer", EBF5ItemCategory.TOY, ItemClassification.useful, 6),
    create_new_item(DOG_SAUSAGE, "dogsausage", EBF5ItemCategory.TOY, ItemClassification.useful, 7),
    create_new_item(ICECREAM_SANDWICH, "icecreamsandwich", EBF5ItemCategory.TOY, ItemClassification.useful, 8), # Shop
    create_new_item(GODLY_BOOK, "godlybook", EBF5ItemCategory.TOY, ItemClassification.useful, 9),
    create_new_item(HUMAN_SKULL, "humanskull", EBF5ItemCategory.TOY, ItemClassification.useful, 10),
    create_new_item(BLOOD_BANK, "bloodbank", EBF5ItemCategory.TOY, ItemClassification.useful, 11),
    create_new_item(VIKING_BUCKLER, "vikingbuckler", EBF5ItemCategory.TOY, ItemClassification.useful, 12), # Shop
    create_new_item(TURTLE_SHELL, "turtleshell", EBF5ItemCategory.TOY, ItemClassification.useful, 13),
    create_new_item(ELVEN_SHIELD, "elvenshield", EBF5ItemCategory.TOY, ItemClassification.useful, 14),
    create_new_item(PIXEL_POPPER, "pixelpopper", EBF5ItemCategory.TOY, ItemClassification.useful, 15),
    create_new_item(BOOK_OF_SPELLS, "bookofspells", EBF5ItemCategory.TOY, ItemClassification.useful, 16),
    create_new_item(POWER_PAW, "powerpaw", EBF5ItemCategory.TOY, ItemClassification.useful, 17),
    create_new_item(DEVILS_SUNRISE, "devilssunrise", EBF5ItemCategory.TOY, ItemClassification.useful, 18),
    create_new_item(KINGS_GUARD, "kingsguard", EBF5ItemCategory.TOY, ItemClassification.useful, 19),
    create_new_item(BUSTER_SWORD, "bustersword", EBF5ItemCategory.TOY, ItemClassification.useful, 20),

    # Male Hats
    create_new_item(CAPTAINS_HAT, "captainshat", EBF5ItemCategory.MALE_HATS, ItemClassification.useful, 0), # Starting Equipment
    create_new_item(KNIGHTS_HELMET, "knightshelmet", EBF5ItemCategory.MALE_HATS, ItemClassification.useful, 1), # Starting Equipment
    create_new_item(OFFICERS_HAT, "officershat", EBF5ItemCategory.MALE_HATS, ItemClassification.useful, 2), # Starting Equipment
    create_new_item(HORNED_HELMET, "hornedhelmet", EBF5ItemCategory.MALE_HATS, ItemClassification.useful, 3),
    create_new_item(SPARTAN_HELMET, "spartanhelmet", EBF5ItemCategory.MALE_HATS, ItemClassification.useful, 4),
    create_new_item(GENJI_HELMET, "genjihelmet", EBF5ItemCategory.MALE_HATS, ItemClassification.useful, 5),
    create_new_item(BASKET_HAT, "baskethat", EBF5ItemCategory.MALE_HATS, ItemClassification.useful, 6),
    create_new_item(DRAGON_HELM, "dragonhelm", EBF5ItemCategory.MALE_HATS, ItemClassification.useful, 7),
    create_new_item(ARMY_HELMET, "armyhelmet", EBF5ItemCategory.MALE_HATS, ItemClassification.useful, 8), # Shop
    create_new_item(SPACE_HELMET, "spacehelmet", EBF5ItemCategory.MALE_HATS, ItemClassification.useful, 9),
    create_new_item(SCOTTISH_CAP, "scottishcap", EBF5ItemCategory.MALE_HATS, ItemClassification.useful, 10),
    create_new_item(SPELUNKING_HAT, "spelunkinghat", EBF5ItemCategory.MALE_HATS, ItemClassification.useful, 11),
    create_new_item(WIZARD_HAT, "wizardhat", EBF5ItemCategory.MALE_HATS, ItemClassification.useful, 12),
    create_new_item(HEADBAND, "headband", EBF5ItemCategory.MALE_HATS, ItemClassification.useful, 13),
    create_new_item(NECROMANCERS_HELMET, "necromandershelmet", EBF5ItemCategory.MALE_HATS, ItemClassification.useful, 14),
    create_new_item(CARDBOARD_BOX, "cardboardbox", EBF5ItemCategory.MALE_HATS, ItemClassification.useful, 15),
    create_new_item(GAS_MASK, "gasmask", EBF5ItemCategory.MALE_HATS, ItemClassification.useful, 16),
    create_new_item(DEATH_MASK, "deathmask", EBF5ItemCategory.MALE_HATS, ItemClassification.useful, 17),
    create_new_item(PUPPY_HAT, "puppyhat", EBF5ItemCategory.MALE_HATS, ItemClassification.useful, 18),
    create_new_item(PUMPKIN_HEAD, "pumpkinhead", EBF5ItemCategory.MALE_HATS, ItemClassification.useful, 19), # Shop, Seasonal
    create_new_item(SANTA_HAT, "santahat", EBF5ItemCategory.MALE_HATS, ItemClassification.useful, 20), # Shop, Seasonal

    # Male Armor
    create_new_item(HOBO_CLOTHES, "hoboclothes", EBF5ItemCategory.MALE_ARMOR, ItemClassification.useful, 0), # Starting Equipment
    create_new_item(HEROIC_ARMOR, "heroicarmor", EBF5ItemCategory.MALE_ARMOR, ItemClassification.useful, 1), # Starting Equipment
    create_new_item(OFFICERS_COAT, "officerscoat", EBF5ItemCategory.MALE_ARMOR, ItemClassification.useful, 2), # Starting Equipment
    create_new_item(CAPTAINS_COAT, "captainscoat", EBF5ItemCategory.MALE_ARMOR, ItemClassification.useful, 3),
    create_new_item(VIKING_FUR, "vikingfur", EBF5ItemCategory.MALE_ARMOR, ItemClassification.useful, 4), # Shop
    create_new_item(SPARTAN_CUIRASS, "spartancuirass", EBF5ItemCategory.MALE_ARMOR, ItemClassification.useful, 5),
    create_new_item(GENJI_ARMOR, "genjiarmor", EBF5ItemCategory.MALE_ARMOR, ItemClassification.useful, 6), # Shop
    create_new_item(NINJA_GEAR, "ninjagear", EBF5ItemCategory.MALE_ARMOR, ItemClassification.useful, 7),
    create_new_item(DRAGON_ARMOR, "dragonarmor", EBF5ItemCategory.MALE_ARMOR, ItemClassification.useful, 8),
    create_new_item(CAMO_JACKET, "camojacket", EBF5ItemCategory.MALE_ARMOR, ItemClassification.useful, 9),
    create_new_item(SPACE_ACE, "spaceace", EBF5ItemCategory.MALE_ARMOR, ItemClassification.useful, 10),
    create_new_item(SCOTTISH_KILT, "scottishkilt", EBF5ItemCategory.MALE_ARMOR, ItemClassification.useful, 11),
    create_new_item(EXPLORERS_JACKET, "explorersjacket", EBF5ItemCategory.MALE_ARMOR, ItemClassification.useful, 12),
    create_new_item(WIZARD_ROBE, "wizardrobe", EBF5ItemCategory.MALE_ARMOR, ItemClassification.useful, 13),
    create_new_item(TURTLE_GI, "turtlegi", EBF5ItemCategory.MALE_ARMOR, ItemClassification.useful, 14),
    create_new_item(FLAME_SUIT, "flamesuit", EBF5ItemCategory.MALE_ARMOR, ItemClassification.useful, 15),
    create_new_item(HIPSTER_SHIRT, "hipstershirt", EBF5ItemCategory.MALE_ARMOR, ItemClassification.useful, 16),
    create_new_item(SHELL_ARMOR, "shellarmor", EBF5ItemCategory.MALE_ARMOR, ItemClassification.useful, 17),
    create_new_item(PRIESTS_TUNIC, "prieststunic", EBF5ItemCategory.MALE_ARMOR, ItemClassification.useful, 18),
    create_new_item(COAT_OF_TEETH, "coatofteeth", EBF5ItemCategory.MALE_ARMOR, ItemClassification.useful, 19), # Seasonal
    create_new_item(SANTA_OUTFIT, "santaoutfit", EBF5ItemCategory.MALE_ARMOR, ItemClassification.useful, 20), # Seasonal

    # Female Hats
    create_new_item(RED_RIBBON, "redribbon", EBF5ItemCategory.FEMALE_HATS, ItemClassification.useful, 0), # Starting Equipment
    create_new_item(AMBER_BOBBLE, "fierybobble", EBF5ItemCategory.FEMALE_HATS, ItemClassification.useful, 1), # Starting Equipment
    create_new_item(NURSE_HAT, "nursehat", EBF5ItemCategory.FEMALE_HATS, ItemClassification.useful, 2), # Shop
    create_new_item(FUR_HAT, "furhat", EBF5ItemCategory.FEMALE_HATS, ItemClassification.useful, 3),
    create_new_item(POPE_HAT, "popehat", EBF5ItemCategory.FEMALE_HATS, ItemClassification.useful, 4),
    create_new_item(LEAFY_HAIRCLIP, "leafyhairclip", EBF5ItemCategory.FEMALE_HATS, ItemClassification.useful, 5),
    create_new_item(CURLY_HORNS, "curlyhorns", EBF5ItemCategory.FEMALE_HATS, ItemClassification.useful, 6),
    create_new_item(CAT_EARS, "kittyears", EBF5ItemCategory.FEMALE_HATS, ItemClassification.useful, 7),
    create_new_item(FLOWER_BOBBLE, "flowerbobble", EBF5ItemCategory.FEMALE_HATS, ItemClassification.useful, 8),
    create_new_item(DARK_BOBBLE, "darkbobble", EBF5ItemCategory.FEMALE_HATS, ItemClassification.useful, 9),
    create_new_item(SLIME_BUNNY, "slimebunny", EBF5ItemCategory.FEMALE_HATS, ItemClassification.useful, 10),
    create_new_item(NINJA_CHOPSTICKS, "ninjachopsticks", EBF5ItemCategory.FEMALE_HATS, ItemClassification.useful, 11),
    create_new_item(ROBOT_EARS, "robotears", EBF5ItemCategory.FEMALE_HATS, ItemClassification.useful, 12),
    create_new_item(DRILL_BITS, "drillbits", EBF5ItemCategory.FEMALE_HATS, ItemClassification.useful, 13),
    create_new_item(BUNNY_EARS, "bunnyears", EBF5ItemCategory.FEMALE_HATS, ItemClassification.useful, 14),
    create_new_item(ICE_SHARDS, "iceshards", EBF5ItemCategory.FEMALE_HATS, ItemClassification.useful, 15),
    create_new_item(ROYAL_CROWN, "royalcrown", EBF5ItemCategory.FEMALE_HATS, ItemClassification.useful, 16),
    create_new_item(RUBBER_DUCK, "rubberduck", EBF5ItemCategory.FEMALE_HATS, ItemClassification.useful, 17),
    create_new_item(BLUE_ELEPHANT, "blueelephant", EBF5ItemCategory.FEMALE_HATS, ItemClassification.useful, 18),
    create_new_item(SPIDER_BOBBLE, "spiderbobble", EBF5ItemCategory.FEMALE_HATS, ItemClassification.useful, 19), # Shop, Seasonal
    create_new_item(HOLLY_HAIRPIN, "hollyhairpin", EBF5ItemCategory.FEMALE_HATS, ItemClassification.useful, 20), # Shop, Seasonal

    # Female Armor
    create_new_item(RED_DRESS, "reddress", EBF5ItemCategory.FEMALE_ARMOR, ItemClassification.useful, 0), # Starting Equipment
    create_new_item(RANGER_SKIRT, "rangerskirt", EBF5ItemCategory.FEMALE_ARMOR, ItemClassification.useful, 1), # Starting Equipment
    create_new_item(NURSE_UNIFORM, "nurseuniform", EBF5ItemCategory.FEMALE_ARMOR, ItemClassification.useful, 2), # Shop
    create_new_item(FUR_DRESS, "furdress", EBF5ItemCategory.FEMALE_ARMOR, ItemClassification.useful, 3),
    create_new_item(POPE_DRESS, "popedress", EBF5ItemCategory.FEMALE_ARMOR, ItemClassification.useful, 4),
    create_new_item(CACTUS_DRESS, "cactusdress", EBF5ItemCategory.FEMALE_ARMOR, ItemClassification.useful, 5),
    create_new_item(COW_COSTUME, "cowcostume", EBF5ItemCategory.FEMALE_ARMOR, ItemClassification.useful, 6),
    create_new_item(MAID_OUTFIT, "maidoutfit", EBF5ItemCategory.FEMALE_ARMOR, ItemClassification.useful, 7),
    create_new_item(SUMMER_KIMONO, "summerkimono", EBF5ItemCategory.FEMALE_ARMOR, ItemClassification.useful, 8),
    create_new_item(DARK_GOWN, "darkgown", EBF5ItemCategory.FEMALE_ARMOR, ItemClassification.useful, 9),
    create_new_item(MAGICAL_SKIRT, "magicalskirt", EBF5ItemCategory.FEMALE_ARMOR, ItemClassification.useful, 10),
    create_new_item(NINJA_SKIRT, "ninjaskirt", EBF5ItemCategory.FEMALE_ARMOR, ItemClassification.useful, 11),
    create_new_item(MECHA_SUIT, "mechasuit", EBF5ItemCategory.FEMALE_ARMOR, ItemClassification.useful, 12),
    create_new_item(OBSIDIAN_ARMOR, "obsidianarmor", EBF5ItemCategory.FEMALE_ARMOR, ItemClassification.useful, 13),
    create_new_item(SCHOOL_UNIFORM, "schooluniform", EBF5ItemCategory.FEMALE_ARMOR, ItemClassification.useful, 14),
    create_new_item(BUBBLE_DRESS, "bubblydress", EBF5ItemCategory.FEMALE_ARMOR, ItemClassification.useful, 15), # Shop
    create_new_item(CAMO_SKIRT, "camoskirt", EBF5ItemCategory.FEMALE_ARMOR, ItemClassification.useful, 16),
    create_new_item(SAMI_DRESS, "samidress", EBF5ItemCategory.FEMALE_ARMOR, ItemClassification.useful, 17),
    create_new_item(CASUAL_SKIRT, "casualskirt", EBF5ItemCategory.FEMALE_ARMOR, ItemClassification.useful, 18),
    create_new_item(SPIDER_GOWN, "spidergown", EBF5ItemCategory.FEMALE_ARMOR, ItemClassification.useful, 19), # Seasonal
    create_new_item(SANTA_SKIRT, "santaskirt", EBF5ItemCategory.FEMALE_ARMOR, ItemClassification.useful, 20), # Seasonal

    # Flairs
    create_new_item(FLAME_BADGE, "flamebadge", EBF5ItemCategory.FLAIR, ItemClassification.useful, 0),
    create_new_item(LIGHTNING_BADGE, "lightningbadge", EBF5ItemCategory.FLAIR, ItemClassification.useful, 1),
    create_new_item(FROST_BADGE, "frostbadge", EBF5ItemCategory.FLAIR, ItemClassification.useful, 2),
    create_new_item(PEARL_NECKLACE, "pearlnecklace", EBF5ItemCategory.FLAIR, ItemClassification.useful, 3),
    create_new_item(SURGICAL_MASK, "surgicalmask", EBF5ItemCategory.FLAIR, ItemClassification.useful, 4),
    create_new_item(ANGEL_PIN, "angelpin", EBF5ItemCategory.FLAIR, ItemClassification.useful, 5),
    create_new_item(BANDAGE, "bandage", EBF5ItemCategory.FLAIR, ItemClassification.useful, 6),
    create_new_item(IRON_CROSS, "ironcross", EBF5ItemCategory.FLAIR, ItemClassification.useful, 7),
    create_new_item(SILVER_CROSS, "silvercross", EBF5ItemCategory.FLAIR, ItemClassification.useful, 8),
    create_new_item(GOLDEN_PENDANT, "goldenpentagram", EBF5ItemCategory.FLAIR, ItemClassification.useful, 9),
    create_new_item(NANO_MACHINES, "nanomachines", EBF5ItemCategory.FLAIR, ItemClassification.useful, 10),
    create_new_item(BATTLE_PAINT, "battlepaint", EBF5ItemCategory.FLAIR, ItemClassification.useful, 11),
    create_new_item(LUCKY_CLOVER, "luckyclover", EBF5ItemCategory.FLAIR, ItemClassification.useful, 12),
    create_new_item(HOOP_EARRINGS, "hoopearings", EBF5ItemCategory.FLAIR, ItemClassification.useful, 13),
    create_new_item(THE_TRIFORCE, "thetriforce", EBF5ItemCategory.FLAIR, ItemClassification.useful, 14),
    create_new_item(GREEN_CROSS, "greencross", EBF5ItemCategory.FLAIR, ItemClassification.useful, 15),
    create_new_item(FAIRY, "fairy", EBF5ItemCategory.FLAIR, ItemClassification.useful, 16),
    create_new_item(POCKET_WATCH, "pocketwatch", EBF5ItemCategory.FLAIR, ItemClassification.useful, 17), # Shop
    create_new_item(MEOW_MEOW_BADGE, "meowmeowbadge", EBF5ItemCategory.FLAIR, ItemClassification.useful, 18),
    create_new_item(CAPTAIN_VIRIDIAN, "viridian", EBF5ItemCategory.FLAIR, ItemClassification.useful, 19),
    create_new_item(AGNRY_FAIC, "angryfaic", EBF5ItemCategory.FLAIR, ItemClassification.useful, 20),
    create_new_item(TARGET_BADGE, "targetbadge", EBF5ItemCategory.FLAIR, ItemClassification.useful, 21),
    create_new_item(TENTACLE, "tentacle", EBF5ItemCategory.FLAIR, ItemClassification.useful, 22),
    create_new_item(PEACE_BADGE, "peacebadge", EBF5ItemCategory.FLAIR, ItemClassification.useful, 23),
    create_new_item(CROSSBONE_PIN, "crossbonepin", EBF5ItemCategory.FLAIR, ItemClassification.useful, 24),
    create_new_item(CHROME_EARRINGS, "chromeearings", EBF5ItemCategory.FLAIR, ItemClassification.useful, 25),
    create_new_item(AMETHYST_EARRINGS, "amethystearings", EBF5ItemCategory.FLAIR, ItemClassification.useful, 26),
    create_new_item(EMERALD_EARRINGS, "emeraldearings", EBF5ItemCategory.FLAIR, ItemClassification.useful, 27),
    create_new_item(FAT_FLY, "fatfly", EBF5ItemCategory.FLAIR, ItemClassification.useful, 28),
    create_new_item(BITEY_BADGE, "biteybadge", EBF5ItemCategory.FLAIR, ItemClassification.useful, 29),
    create_new_item(BABY_PENGUIN, "babypenguin", EBF5ItemCategory.FLAIR, ItemClassification.useful, 30),
    create_new_item(PET_ROCK, "petrock", EBF5ItemCategory.FLAIR, ItemClassification.useful, 31),
    create_new_item(TETROMINO, "tetromino", EBF5ItemCategory.FLAIR, ItemClassification.useful, 32),
    create_new_item(PIXEL_GLASSES, "pixelglasses", EBF5ItemCategory.FLAIR, ItemClassification.useful, 33),
    create_new_item(FAKE_MUSTACHE, "fakemustache", EBF5ItemCategory.FLAIR, ItemClassification.useful, 34),
    create_new_item(BIG_EYEBROWS, "bigeyebrows", EBF5ItemCategory.FLAIR, ItemClassification.useful, 35),
    create_new_item(RAM_CHIP, "ramchip", EBF5ItemCategory.FLAIR, ItemClassification.useful, 36),
    create_new_item(JUICY_BEAST, "juicybeast", EBF5ItemCategory.FLAIR, ItemClassification.useful, 37),
    create_new_item(SMALL_CLOUD, "smallcloud", EBF5ItemCategory.FLAIR, ItemClassification.useful, 38),
    create_new_item(DINOSAUR_EGG, "dinoegg", EBF5ItemCategory.FLAIR, ItemClassification.useful, 39),
    create_new_item(LUCKY_FISH, "luckyfish", EBF5ItemCategory.FLAIR, ItemClassification.useful, 40), # Shop, Seasonal
    create_new_item(COIN_CHARM, "coincharm", EBF5ItemCategory.FLAIR, ItemClassification.useful, 41), # Seasonal
    create_new_item(MINI_DRONE, "minidrone", EBF5ItemCategory.FLAIR, ItemClassification.useful, 42),
    create_new_item(HEART_PENDANT, "heartpendant", EBF5ItemCategory.FLAIR, ItemClassification.useful, 43), # Shop, Seasonal
    create_new_item(THE_ONE_RING, "onering", EBF5ItemCategory.FLAIR, ItemClassification.useful, 44),
    create_new_item(COMPANION_CUBE, "companioncube", EBF5ItemCategory.FLAIR, ItemClassification.useful, 45),
    create_new_item(DOG_TAGS, "dogtags", EBF5ItemCategory.FLAIR, ItemClassification.useful, 46),
    create_new_item(NARUTOMAKI, "narutomaki", EBF5ItemCategory.FLAIR, ItemClassification.useful, 47),
    create_new_item(CAT_TAIL, "cattail", EBF5ItemCategory.FLAIR, ItemClassification.useful, 48),
    create_new_item(TOOTH, "tooth", EBF5ItemCategory.FLAIR, ItemClassification.useful, 49),
    create_new_item(BALANCE_BADGE, "balancebadge", EBF5ItemCategory.FLAIR, ItemClassification.useful, 50),
    create_new_item(SWORD_MEDAL, "swordmedal", EBF5ItemCategory.FLAIR, ItemClassification.useful, 51),
    create_new_item(SHIELD_MEDAL, "shieldmedal", EBF5ItemCategory.FLAIR, ItemClassification.useful, 52),
    create_new_item(GOLD_STAR, "goldstar", EBF5ItemCategory.FLAIR, ItemClassification.useful, 53),
    create_new_item(PLATINUM_STAR, "platinumstar", EBF5ItemCategory.FLAIR, ItemClassification.useful, 54),

    # Cards
    create_new_item(CARD_01_BABY_BUSH, "card1", EBF5ItemCategory.CARD, ItemClassification.useful, 0),
    create_new_item(CARD_02_BIG_BUSH, "card2", EBF5ItemCategory.CARD, ItemClassification.useful, 1),
    create_new_item(CARD_03_BAZOOKA_BUSH, "card3", EBF5ItemCategory.CARD, ItemClassification.useful, 2),
    create_new_item(CARD_04_CREEPY_IDOL, "card4", EBF5ItemCategory.CARD, ItemClassification.useful, 3),
    create_new_item(CARD_05_UNDEAD_BOULDER, "card5", EBF5ItemCategory.CARD, ItemClassification.useful, 4),
    create_new_item(CARD_06_SNARKY_RADISH, "card6", EBF5ItemCategory.CARD, ItemClassification.useful, 5),
    create_new_item(CARD_07_SNARKY_TREE, "card7", EBF5ItemCategory.CARD, ItemClassification.useful, 6),
    create_new_item(CARD_08_EYEBALL_PLANT, "card8", EBF5ItemCategory.CARD, ItemClassification.useful, 7),
    create_new_item(CARD_09_BEHOLDING_BAT, "card9", EBF5ItemCategory.CARD, ItemClassification.useful, 8),
    create_new_item(CARD_10_BEHOLDING_BEAST, "card10", EBF5ItemCategory.CARD, ItemClassification.useful, 9),
    create_new_item(CARD_11_POTTED_GLOOP, "card11", EBF5ItemCategory.CARD, ItemClassification.useful, 10),
    create_new_item(CARD_12_CRYSTAL_GLOOP, "card12", EBF5ItemCategory.CARD, ItemClassification.useful, 11),
    create_new_item(CARD_13_SANDSTONE_GLOOP, "card13", EBF5ItemCategory.CARD, ItemClassification.useful, 12),
    create_new_item(CARD_14_FAMINE_FACE, "card14", EBF5ItemCategory.CARD, ItemClassification.useful, 13),
    create_new_item(CARD_15_FROSTY_FACE, "card15", EBF5ItemCategory.CARD, ItemClassification.useful, 14),
    create_new_item(CARD_16_FIRE_FACE, "card16", EBF5ItemCategory.CARD, ItemClassification.useful, 15),
    create_new_item(CARD_17_CURSED_MEDALLION, "card17", EBF5ItemCategory.CARD, ItemClassification.useful, 16),
    create_new_item(CARD_18_CURSED_CHEST, "card18", EBF5ItemCategory.CARD, ItemClassification.useful, 17),
    create_new_item(CARD_19_SPY_SATELLITE, "card19", EBF5ItemCategory.CARD, ItemClassification.useful, 18),
    create_new_item(CARD_20_FLYBOT_DRONE, "card20", EBF5ItemCategory.CARD, ItemClassification.useful, 19),
    create_new_item(CARD_21_LAVA_SLIME, "card21", EBF5ItemCategory.CARD, ItemClassification.useful, 20),
    create_new_item(CARD_22_MAGMA_SLIME, "card22", EBF5ItemCategory.CARD, ItemClassification.useful, 21),
    create_new_item(CARD_23_VOLCANO_SLIME, "card23", EBF5ItemCategory.CARD, ItemClassification.useful, 22),
    create_new_item(CARD_24_TOUCHY_OCTOPUS, "card24", EBF5ItemCategory.CARD, ItemClassification.useful, 23),
    create_new_item(CARD_25_ANGRY_BEE, "card25", EBF5ItemCategory.CARD, ItemClassification.useful, 24),
    create_new_item(CARD_26_FIGHTER_BEE, "card26", EBF5ItemCategory.CARD, ItemClassification.useful, 25),
    create_new_item(CARD_27_MOUNTAIN_GOAT, "card27", EBF5ItemCategory.CARD, ItemClassification.useful, 26),
    create_new_item(CARD_28_CHIBI_ROBOT, "card28", EBF5ItemCategory.CARD, ItemClassification.useful, 27),
    create_new_item(CARD_29_DAI_ROBOT, "card29", EBF5ItemCategory.CARD, ItemClassification.useful, 28),
    create_new_item(CARD_30_NORMAL_TURTLE, "card30", EBF5ItemCategory.CARD, ItemClassification.useful, 29),
    create_new_item(CARD_31_DERPY_TURTLE, "card31", EBF5ItemCategory.CARD, ItemClassification.useful, 30),
    create_new_item(CARD_32_TITANIC_TURTLE, "card32", EBF5ItemCategory.CARD, ItemClassification.useful, 31),
    create_new_item(CARD_33_SEA_JELLY, "card33", EBF5ItemCategory.CARD, ItemClassification.useful, 32),
    create_new_item(CARD_34_ELECTRON_CHILD, "card34", EBF5ItemCategory.CARD, ItemClassification.useful, 33),
    create_new_item(CARD_35_ELECTRON_CLOUD, "card35", EBF5ItemCategory.CARD, ItemClassification.useful, 34),
    create_new_item(CARD_36_ELECTRON_KNIGHT, "card36", EBF5ItemCategory.CARD, ItemClassification.useful, 35),
    create_new_item(CARD_37_SACRED_GUARDIAN, "card37", EBF5ItemCategory.CARD, ItemClassification.useful, 36),
    create_new_item(CARD_38_EVIL_FUNGUS, "card38", EBF5ItemCategory.CARD, ItemClassification.useful, 37),
    create_new_item(CARD_39_ICE_MITE, "card39", EBF5ItemCategory.CARD, ItemClassification.useful, 38),
    create_new_item(CARD_40_ICE_ROACH, "card40", EBF5ItemCategory.CARD, ItemClassification.useful, 39),
    create_new_item(CARD_41_PUPPER, "card41", EBF5ItemCategory.CARD, ItemClassification.useful, 40),
    create_new_item(CARD_42_DOGGO, "card42", EBF5ItemCategory.CARD, ItemClassification.useful, 41),
    create_new_item(CARD_43_SPECTER, "card43", EBF5ItemCategory.CARD, ItemClassification.useful, 42),
    create_new_item(CARD_44_HOLLOW_SOLDIER, "card44", EBF5ItemCategory.CARD, ItemClassification.useful, 43),
    create_new_item(CARD_45_FIRE_ELEMENTAL, "card45", EBF5ItemCategory.CARD, ItemClassification.useful, 44),
    create_new_item(CARD_46_DONUT_SNAKE, "card46", EBF5ItemCategory.CARD, ItemClassification.useful, 45),
    create_new_item(CARD_47_TOASTER, "card47", EBF5ItemCategory.CARD, ItemClassification.useful, 46),
    create_new_item(CARD_48_BABY_BACON, "card48", EBF5ItemCategory.CARD, ItemClassification.useful, 47),
    create_new_item(CARD_49_BACON_ROLL, "card49", EBF5ItemCategory.CARD, ItemClassification.useful, 48),
    create_new_item(CARD_50_ADULT_BACON, "card50", EBF5ItemCategory.CARD, ItemClassification.useful, 49),

    # Skills
    create_new_item(IVY, "ivy", EBF5ItemCategory.SKILL, ItemClassification.useful, 0),
    create_new_item(ACID, "acid3", EBF5ItemCategory.SKILL, ItemClassification.useful, 1),
    create_new_item(GALE, "gale", EBF5ItemCategory.SKILL, ItemClassification.useful, 2),
    create_new_item(SHOCK, "laserblade", EBF5ItemCategory.SKILL, ItemClassification.useful, 3),
    create_new_item(SAND, "sand", EBF5ItemCategory.SKILL, ItemClassification.useful, 4),
    create_new_item(BULLET_BOB, "bulletbob", EBF5ItemCategory.SKILL, ItemClassification.useful, 5),
    create_new_item(PURGING_FLAME, "purgingflame", EBF5ItemCategory.SKILL, ItemClassification.useful, 6),
    create_new_item(GIGA_DRILL, "teradrill", EBF5ItemCategory.SKILL, ItemClassification.useful, 7),
    create_new_item(ELECTRON_GUN, "electrongun", EBF5ItemCategory.SKILL, ItemClassification.useful, 8),
    create_new_item(BUBBLE_RING, "bubblering", EBF5ItemCategory.SKILL, ItemClassification.useful, 9),
    create_new_item(GAIA_SEED, "gaia", EBF5ItemCategory.SKILL, ItemClassification.useful, 10),
    create_new_item(BUBBLE, "bubbles", EBF5ItemCategory.SKILL, ItemClassification.useful, 11),
    create_new_item(AIR, "air", EBF5ItemCategory.SKILL, ItemClassification.useful, 12),
    create_new_item(ENERGY, "energy", EBF5ItemCategory.SKILL, ItemClassification.useful, 13),
    create_new_item(SAWBLADE, "sawblade", EBF5ItemCategory.SKILL, ItemClassification.useful, 14),
    create_new_item(SNOW_BUNNIES, "snowbunny", EBF5ItemCategory.SKILL, ItemClassification.useful, 15),
    create_new_item(FIRE_SPIN, "firespin", EBF5ItemCategory.SKILL, ItemClassification.useful, 16),
    create_new_item(FAIRY_BOMBS, "fairy2", EBF5ItemCategory.SKILL, ItemClassification.useful, 17),
    create_new_item(DEMON_SWORDS, "retroswords", EBF5ItemCategory.SKILL, ItemClassification.useful, 18),
    create_new_item(GEOMETRY, "geometry", EBF5ItemCategory.SKILL, ItemClassification.useful, 19),
    create_new_item(ENCORE, "encore", EBF5ItemCategory.SKILL, ItemClassification.useful, 20),
    create_new_item(POWER_METAL, "powermetal", EBF5ItemCategory.SKILL, ItemClassification.useful, 21),
    create_new_item(SCREAMER, "screamer", EBF5ItemCategory.SKILL, ItemClassification.useful, 22),
    create_new_item(THE_REAPER, "death", EBF5ItemCategory.SKILL, ItemClassification.useful, 23),
    create_new_item(LOCK_ON, "lockon", EBF5ItemCategory.SKILL, ItemClassification.useful, 24),
    create_new_item(HEAVENLY_SHIELD, "guardian", EBF5ItemCategory.SKILL, ItemClassification.useful, 25),
    create_new_item(REFLEX, "reflex", EBF5ItemCategory.SKILL, ItemClassification.useful, 26),
    create_new_item(ENFEEBLE, "enfeeble", EBF5ItemCategory.SKILL, ItemClassification.useful, 27),
    create_new_item(SHARPEN, "sharpen", EBF5ItemCategory.SKILL, ItemClassification.useful, 28),
    create_new_item(BIND, "bind", EBF5ItemCategory.SKILL, ItemClassification.useful, 29),
    create_new_item(FLARE, "flare", EBF5ItemCategory.SKILL, ItemClassification.useful, 30),
    create_new_item(REVIVE, "revive", EBF5ItemCategory.SKILL, ItemClassification.useful, 31),
    create_new_item(PURIFY, "purify", EBF5ItemCategory.SKILL, ItemClassification.useful, 32),
    create_new_item(PHYRNNAS_BLESSING, "musicalblast", EBF5ItemCategory.SKILL, ItemClassification.useful, 33),
    create_new_item(FIRECRACKERS, "firecrackers", EBF5ItemCategory.SKILL, ItemClassification.useful, 34), # Seasonal

    # Limit Breaks
    create_new_item(ANNIHILATE, "annihilate", EBF5ItemCategory.LIMIT_BREAK, ItemClassification.useful, 0),
    create_new_item(SUPERNOVA, "supernova", EBF5ItemCategory.LIMIT_BREAK, ItemClassification.useful, 1),
    create_new_item(ABSOLUTE_ZERO, "abzero", EBF5ItemCategory.LIMIT_BREAK, ItemClassification.useful, 2),
    create_new_item(TSUNAMI, "tsunami", EBF5ItemCategory.LIMIT_BREAK, ItemClassification.useful, 3),
    create_new_item(BLACK_HOLE, "blackhole", EBF5ItemCategory.LIMIT_BREAK, ItemClassification.useful, 4),
    create_new_item(SEVEN_SWORDS, "sevenswords", EBF5ItemCategory.LIMIT_BREAK, ItemClassification.useful, 5),
    create_new_item(DEATH_METAL, "deathmetal", EBF5ItemCategory.LIMIT_BREAK, ItemClassification.useful, 6),
    create_new_item(HIDDEN_POWER, "rapture", EBF5ItemCategory.LIMIT_BREAK, ItemClassification.useful, 7),
    create_new_item(ART_ATTACK, "artattack", EBF5ItemCategory.LIMIT_BREAK, ItemClassification.useful, 8),

    # Crafting Items
    create_new_item(SNOWBALL, "snowball", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 0, max_amount=0),
    create_new_item(WOOL, "wool", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 1, max_amount=0),
    create_new_item(BRICK, "brick", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 2, max_amount=0),
    create_new_item(EARTH_BALL, "earth", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 3, max_amount=0),
    create_new_item(SEA_SHELL, "seashell", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 4, max_amount=0),
    create_new_item(CACTUS, "cactus", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 5, max_amount=0),
    create_new_item(IRON_PLATE, "iron", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 6, max_amount=0),
    create_new_item(SHURIKEN, "shuriken", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 7, max_amount=0),
    create_new_item(WHITE_FEATHER, "feather", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 8, max_amount=0),
    create_new_item(JUNGLE_FLOWER, "flower", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 9, max_amount=0),
    create_new_item(SPRING, "spring", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 10, max_amount=0),
    create_new_item(SOFT_WOOD, "wood", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 11, max_amount=0),
    create_new_item(HAND_BOMB, "bomb", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 12, max_amount=0),
    create_new_item(AN_HERB, "herb", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 13, max_amount=0),
    create_new_item(COPPER_PIPE, "pipe", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 14, max_amount=0),
    create_new_item(SUPER_TAPE, "tape", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 15, max_amount=0),
    create_new_item(GEODE, "geode", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 16, max_amount=0),
    create_new_item(GASH_ROOT, "root", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 17, max_amount=0),
    create_new_item(GUNPOWDER, "powder", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 18, max_amount=0),
    create_new_item(GLASS_SHARDS, "glass", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 19, max_amount=0),
    create_new_item(FINE_FUR, "fur", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 20, max_amount=0),
    create_new_item(BUTTERFLY_WING, "wing", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 21, max_amount=0),
    create_new_item(RAINBOW_ORE, "gems", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 22, max_amount=0),
    create_new_item(LIQUID_ICE, "ice", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 23, max_amount=0),
    create_new_item(SOLID_WATER, "water", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 24, max_amount=0),
    create_new_item(BELT_BUCKLE, "buckle", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 25, max_amount=0),
    create_new_item(STEEL_PLATE, "steel", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 26, max_amount=0),
    create_new_item(MAGMA_CHUNK, "magma", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 27, max_amount=0),
    create_new_item(FLOPPY, "floppy", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 28, max_amount=0),
    create_new_item(SILK, "silk", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 29, max_amount=0),
    create_new_item(METAL_GEAR, "gear", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 30, max_amount=0),
    create_new_item(PLASTIC, "plastic", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 31, max_amount=0),
    create_new_item(AMBER, "amber", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 32, max_amount=0),
    create_new_item(LEATHER, "leather", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 33, max_amount=0),
    create_new_item(BIO_VIRUS, "virus", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 34, max_amount=0),
    create_new_item(RAZOR_CLAW, "claw", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 35, max_amount=0),
    create_new_item(SACRED_RUNE, "rune2", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 36, max_amount=0),
    create_new_item(BONE_SPIKE, "spike", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 37, max_amount=0),
    create_new_item(SILVER_PLATE, "silver", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 38, max_amount=0),
    create_new_item(SATIN, "satin", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 39, max_amount=0),
    create_new_item(RUBY, "ruby", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 40, max_amount=0),
    create_new_item(TOPAZ, "topaz", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 41, max_amount=0),
    create_new_item(SAPPHIRE, "sapphire", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 42, max_amount=0),
    create_new_item(EMERALD, "emerald", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 43, max_amount=0),
    create_new_item(GOLD_PLATE, "gold", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 44, max_amount=0),
    create_new_item(DARK_RUNE, "rune", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 45, max_amount=0),
    create_new_item(P2_PROCESSOR, "cpu", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 46, max_amount=0),
    create_new_item(NANO_FIBRE, "kevlar", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 47, max_amount=0),
    create_new_item(OPAL, "opal", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 48, max_amount=0),
    create_new_item(LECKO_BRICK, "lego", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 49, max_amount=0),
    create_new_item(MOON_PEARL, "moonpearl", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 50, max_amount=0),
    create_new_item(DRAGON_SCALES, "scales", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 51, max_amount=0),
    create_new_item(GAME_CHILD, "gamechild", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 52, max_amount=0),
    create_new_item(TITANIUM, "titanium", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 53, max_amount=0),
    create_new_item(DIAMOND, "diamond", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 54, max_amount=0),
    create_new_item(DARK_MATTER, "darkmatter", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 55, max_amount=0),
    create_new_item(PLUTONIUM_CORE, "plutonium", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 56, max_amount=0),
    create_new_item(THE_HOLY_GRAIL, "grail", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 57, max_amount=0),
    create_new_item(MYTHRIL_SHARDS, "mythril", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 58, max_amount=0),
    create_new_item(STAR_FRAGMENT, "starfragment", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 59, max_amount=0),

    # Food
    create_new_item(PUMPKIN, "pumpkin", EBF5ItemCategory.FOOD, ItemClassification.filler, 0, max_amount=0),
    create_new_item(PINEAPPLE, "pineapple", EBF5ItemCategory.FOOD, ItemClassification.filler, 1, max_amount=0),
    create_new_item(WATERMELON, "watermelon", EBF5ItemCategory.FOOD, ItemClassification.filler, 2, max_amount=0),
    create_new_item(DRAGON_FRUIT, "dragonfruit", EBF5ItemCategory.FOOD, ItemClassification.filler, 3, max_amount=0),
    create_new_item(RASPBERRIES, "raspberries", EBF5ItemCategory.FOOD, ItemClassification.filler, 4, max_amount=0),
    create_new_item(BLUEBERRIES, "blueberries", EBF5ItemCategory.FOOD, ItemClassification.filler, 5, max_amount=0),
    create_new_item(CLOUDBERRIES, "cloudberries", EBF5ItemCategory.FOOD, ItemClassification.filler, 6, max_amount=0),
    create_new_item(GARLIC, "garlic", EBF5ItemCategory.FOOD, ItemClassification.filler, 7, max_amount=0),
    create_new_item(BANANA, "banana", EBF5ItemCategory.FOOD, ItemClassification.filler, 8, max_amount=0),
    create_new_item(PRETZEL, "pretzel", EBF5ItemCategory.FOOD, ItemClassification.filler, 9, max_amount=0),
    create_new_item(APPLE, "apple", EBF5ItemCategory.FOOD, ItemClassification.filler, 10, max_amount=0),
    create_new_item(CUPCAKE, "cupcake", EBF5ItemCategory.FOOD, ItemClassification.filler, 11, max_amount=0),
    create_new_item(BEER, "beer", EBF5ItemCategory.FOOD, ItemClassification.filler, 12, max_amount=0),
    create_new_item(COLA, "cola", EBF5ItemCategory.FOOD, ItemClassification.filler, 13, max_amount=0),
    create_new_item(IRON_BREW, "bru", EBF5ItemCategory.FOOD, ItemClassification.filler, 14, max_amount=0),
    create_new_item(ENERGY_DRINK, "energy", EBF5ItemCategory.FOOD, ItemClassification.filler, 15, max_amount=0),
    create_new_item(COFFEE, "coffee", EBF5ItemCategory.FOOD, ItemClassification.filler, 16, max_amount=0),
    create_new_item(ESPRESSO, "espresso", EBF5ItemCategory.FOOD, ItemClassification.filler, 17, max_amount=0),
    create_new_item(CHILI_PEPPER, "chili", EBF5ItemCategory.FOOD, ItemClassification.filler, 18, max_amount=0),
    create_new_item(ORANGE_JUICE, "oj", EBF5ItemCategory.FOOD, ItemClassification.filler, 19, max_amount=0),
    create_new_item(CRISPS, "crisps", EBF5ItemCategory.FOOD, ItemClassification.filler, 20, max_amount=0),
    create_new_item(CHIPS, "chips", EBF5ItemCategory.FOOD, ItemClassification.filler, 21, max_amount=0),
    create_new_item(HAMBURGER, "burger", EBF5ItemCategory.FOOD, ItemClassification.filler, 22, max_amount=0),
    create_new_item(PIZZA, "pizza", EBF5ItemCategory.FOOD, ItemClassification.filler, 23, max_amount=0),

    # Boosters
    create_new_item(CRISPY_BACON, "bacon", EBF5ItemCategory.BOOSTER, ItemClassification.filler, 0, max_amount=0),
    create_new_item(RAW_BEEF, "beef", EBF5ItemCategory.BOOSTER, ItemClassification.filler, 1, max_amount=0),
    create_new_item(CHICKEN_LEG, "chicken", EBF5ItemCategory.BOOSTER, ItemClassification.filler, 2, max_amount=0),
    create_new_item(FRIED_EGG, "egg", EBF5ItemCategory.BOOSTER, ItemClassification.filler, 3, max_amount=0),
    create_new_item(POPTART, "poptart", EBF5ItemCategory.BOOSTER, ItemClassification.filler, 4, max_amount=0),
    create_new_item(DONUT, "donut", EBF5ItemCategory.BOOSTER, ItemClassification.filler, 5, max_amount=0),
    create_new_item(CAKE, "cake", EBF5ItemCategory.BOOSTER, ItemClassification.filler, 6, max_amount=0),
    create_new_item(LOLLIPOP, "lollipop", EBF5ItemCategory.BOOSTER, ItemClassification.filler, 7, max_amount=0),
    create_new_item(BREAD, "bread", EBF5ItemCategory.BOOSTER, ItemClassification.filler, 8, max_amount=0),
    create_new_item(POTATO, "potato", EBF5ItemCategory.BOOSTER, ItemClassification.filler, 9, max_amount=0),
    create_new_item(RED_PILL, "pill", EBF5ItemCategory.BOOSTER, ItemClassification.filler, 10, max_amount=0),
    create_new_item(MUSHROOM, "mushroom", EBF5ItemCategory.BOOSTER, ItemClassification.filler, 11, max_amount=0),
    create_new_item(TURNIP, "turnip", EBF5ItemCategory.BOOSTER, ItemClassification.filler, 12, max_amount=0),
    create_new_item(GRAPES, "grapes", EBF5ItemCategory.BOOSTER, ItemClassification.filler, 13, max_amount=0),
    create_new_item(MINT_LEAF, "mint", EBF5ItemCategory.BOOSTER, ItemClassification.filler, 14, max_amount=0),
    create_new_item(HARD_NUT, "nut", EBF5ItemCategory.BOOSTER, ItemClassification.filler, 15, max_amount=0),
    create_new_item(SUSHI, "sushi", EBF5ItemCategory.BOOSTER, ItemClassification.filler, 16, max_amount=0),
    create_new_item(RICEBALL, "riceball", EBF5ItemCategory.BOOSTER, ItemClassification.filler, 17, max_amount=0),
    create_new_item(YOGHURT, "yoghurt", EBF5ItemCategory.BOOSTER, ItemClassification.filler, 18, max_amount=0),
    create_new_item(CHOCOLATE_MILK, "milk", EBF5ItemCategory.BOOSTER, ItemClassification.filler, 19, max_amount=0),

    # Key Items
    create_new_item(SCOUTER, "scouter", EBF5ItemCategory.KEY_ITEM, ItemClassification.filler, 0), # Starting Item
    create_new_item(OLD_BOOTS, "oldboots", EBF5ItemCategory.KEY_ITEM, ItemClassification.filler, 1), # Starting Item
    create_new_item(MAGNETIC_BOOTS, "magneticboots", EBF5ItemCategory.KEY_ITEM, ItemClassification.progression, 2),
    create_new_item(LEAFY_BOOTS, "leafyboots", EBF5ItemCategory.KEY_ITEM, ItemClassification.progression, 3),
    create_new_item(SPIKED_BOOTS, "spikedboots", EBF5ItemCategory.KEY_ITEM, ItemClassification.progression, 4),
    create_new_item(THERMAL_BOOTS, "thermalboots", EBF5ItemCategory.KEY_ITEM, ItemClassification.progression, 5),
    create_new_item(WINGED_BOOTS, "wingedboots", EBF5ItemCategory.KEY_ITEM, ItemClassification.progression, 6),
    create_new_item(RUBBER_BOOTS, "rubberboots", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 7),
    create_new_item(THE_HAMMER, "hammer", EBF5ItemCategory.KEY_ITEM, ItemClassification.progression, 8),
    create_new_item(THE_BIG_HAMMER, "bighammer", EBF5ItemCategory.KEY_ITEM, ItemClassification.progression, 9),
    create_new_item(THE_AXE, "axe", EBF5ItemCategory.KEY_ITEM, ItemClassification.progression, 10),
    create_new_item(THE_SHOVEL, "shovel", EBF5ItemCategory.KEY_ITEM, ItemClassification.progression, 11),
    create_new_item(THE_STEPLADDER, "stepladder", EBF5ItemCategory.KEY_ITEM, ItemClassification.progression, 12),
    create_new_item(THE_RAFT, "raft", EBF5ItemCategory.KEY_ITEM, ItemClassification.progression, 13),
    create_new_item(THE_CANDLE, "candle", EBF5ItemCategory.KEY_ITEM, ItemClassification.progression, 14),
    create_new_item(THE_FISHING_ROD, "fishingrod", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 15),
    create_new_item(WORLD_MAP, "map", EBF5ItemCategory.KEY_ITEM, ItemClassification.filler, 16), # Starting Item
    create_new_item(RED_ENVELOPE, "map2", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 17),
    create_new_item(WOODEN_KEY, "woodenkey", EBF5ItemCategory.KEY_ITEM, ItemClassification.progression, 18, is_unique=False, max_amount=5),
    create_new_item(CORAL_KEY, "coralkey", EBF5ItemCategory.KEY_ITEM, ItemClassification.progression, 19, is_unique=False, max_amount=6),
    create_new_item(TOPAZ_KEY, "topazkey", EBF5ItemCategory.KEY_ITEM, ItemClassification.progression, 20, is_unique=False, max_amount=4),
    create_new_item(COPPER_KEY, "copperkey", EBF5ItemCategory.KEY_ITEM, ItemClassification.progression, 21, is_unique=False, max_amount=4),
    create_new_item(GOLD_KEY, "goldkey", EBF5ItemCategory.KEY_ITEM, ItemClassification.progression, 22, is_unique=False, max_amount=6),
    create_new_item(DIAMOND_KEY, "diamondkey", EBF5ItemCategory.KEY_ITEM, ItemClassification.progression, 23, is_unique=False, max_amount=4),
    create_new_item(FLUTE, "flute", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 24),
    create_new_item(OCARINA, "ocarina", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 25),
    create_new_item(STAR_BALL, "starball", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 26, is_unique=False, max_amount=6),
    create_new_item(MUSIC_CD, "musicCD", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 27, is_unique=False, max_amount=6),
    create_new_item(STICK, "stick", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 28, is_unique=False, max_amount=6),
    # create_new_item(WOODEN_PLANK, "plank", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 29, is_unique=False, max_amount=0), # NOT A CHECK, dropped by Enemy
    create_new_item(PANTIES, "panties", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 30, is_unique=False, max_amount=4),
    create_new_item(STONE_HEAD, "stonehead", EBF5ItemCategory.KEY_ITEM, ItemClassification.progression, 31, is_unique=False, max_amount=6), # prog AND quest item
    create_new_item(EARTHENWARE, "earthenware", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 32, is_unique=False, max_amount=5),
    create_new_item(NEWSPAPER, "newspaper", EBF5ItemCategory.KEY_ITEM, ItemClassification.filler, 33),
    create_new_item(MEOW_MAGAZINE, "magazine", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 34),
    create_new_item(SNAIL_MAIL, "mail", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 35),
    create_new_item(POPCORN, "popcorn", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 36, is_unique=False, max_amount=9),
    create_new_item(GOLDEN_TICKET, "keycard", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 37, is_unique=False, max_amount=12), # Golden Ticket
    # create_new_item(GREEN_KEYCARD, "keycard2", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 38, is_unique=False, max_amount=0), # Green Keycard, NOT A CHECK, dropped by Enemy
    create_new_item(EMPTY_BOTTLE, "emptybottle", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 39, is_unique=False, max_amount=4),
    create_new_item(BOTTLED_MILK, "milkbottle", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 40, is_unique=False, max_amount=5),
    create_new_item(LAVA_SAMPLE, "lavabottle", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 41, is_unique=False, max_amount=5),
    create_new_item(HOLY_WATER, "waterbottle", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 42, is_unique=False, max_amount=4),
    create_new_item(EVIL_ESSENCE, "darkbottle", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 43, is_unique=False, max_amount=4),
    create_new_item(FAIRY_DUST, "holybottle", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 44, is_unique=False, max_amount=4),
    create_new_item(SUNGLASSES, "sunglasses", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 45, is_unique=False, max_amount=2),
    create_new_item(GLASSES, "glasses", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 46),
    create_new_item(LEFT_SOCK, "sock1", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 47, is_unique=False, max_amount=4),
    create_new_item(RIGHT_SOCK, "sock2", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 48, is_unique=False, max_amount=4),
    create_new_item(COOL_HEADBAND, "coolheadband", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 49, is_unique=False, max_amount=5), # Custom SID change since this conflicted with the equip lol
    # create_new_item(BIG_BATTERY, "battery", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 50, is_unique=False, max_amount=0), # NOT A CHECK, dropped by Enemy
    create_new_item(TURD, "turd", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 51, is_unique=False, max_amount=4),
    create_new_item(COOKIE, "cookie", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 52, is_unique=False, max_amount=9),
    create_new_item(CHOCOLATE, "chocolate", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 53, is_unique=False, max_amount=5),
    create_new_item(EARTH_ORB, "earthorb", EBF5ItemCategory.KEY_ITEM, ItemClassification.progression, 54),
    create_new_item(WIND_ORB, "windorb", EBF5ItemCategory.KEY_ITEM, ItemClassification.progression, 55),
    create_new_item(FIRE_ORB, "fireorb", EBF5ItemCategory.KEY_ITEM, ItemClassification.progression, 56),
    create_new_item(WATER_ORB, "waterorb", EBF5ItemCategory.KEY_ITEM, ItemClassification.progression, 57),
    create_new_item(EMERALD_OF_LIFE, "greenjewel", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 58),
    create_new_item(SAPPHIRE_OF_DREAMS, "bluejewel", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 59),
    create_new_item(RUBY_OF_DEATH, "redjewel", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 60),    
    # Seasonal items
    # create_new_item(HALLOWEEN_CANDY, "halloweencandy", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 61), # Seasonal, NOT A CHECK, dropped by Enemy
    # create_new_item(CANDY_CANE, "candycane", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 62), # Seasonal, NOT A CHECK, dropped by Enemy
    # create_new_item(HEART_CHOCOLATE, "valentine", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 63), # Seasonal, NOT A CHECK, dropped by Enemy
    # create_new_item(EASTER_EGG, "easteregg", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 64), # Seasonal, NOT A CHECK, dropped by Enemy
}

item_table = {item.display_name: item.id for item in all_items}
filler_items = [item.display_name for item in all_items if item.classification == ItemClassification.filler]

item_names_to_items = {item.display_name: item for item in all_items}
