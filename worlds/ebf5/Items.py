
from enum import IntEnum
from typing import NamedTuple
from BaseClasses import Item, ItemClassification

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
    create_new_item("Ultra Pro 9000X", "ultrapro9000", EBF5ItemCategory.SWORD, ItemClassification.useful, 0), # Starting Equipment
    create_new_item("Heaven's Gate", "heavensgate", EBF5ItemCategory.SWORD, ItemClassification.useful, 1),
    create_new_item("Berzerker", "berzerker", EBF5ItemCategory.SWORD, ItemClassification.useful, 2),
    create_new_item("Inferno", "inferno", EBF5ItemCategory.SWORD, ItemClassification.useful, 3),
    create_new_item("Ice Needle", "iceneedle", EBF5ItemCategory.SWORD, ItemClassification.useful, 4),
    create_new_item("Lightning Shard", "lightningbolt", EBF5ItemCategory.SWORD, ItemClassification.useful, 5),
    create_new_item("Sapphire Saint", "sapphiresaint", EBF5ItemCategory.SWORD, ItemClassification.useful, 6),
    create_new_item("Black Fang", "poisonfang", EBF5ItemCategory.SWORD, ItemClassification.useful, 7), # Shop
    create_new_item("The Chopper", "thechopper", EBF5ItemCategory.SWORD, ItemClassification.useful, 8),
    create_new_item("Giant Slayer", "giantslayer", EBF5ItemCategory.SWORD, ItemClassification.useful, 9), # Shop
    create_new_item("Hyper Drill", "hypderdrill", EBF5ItemCategory.SWORD, ItemClassification.useful, 10),
    create_new_item("Emerald Smasher", "emeraldsmasher", EBF5ItemCategory.SWORD, ItemClassification.useful, 11),
    create_new_item("Devil's Fork", "devilsfork", EBF5ItemCategory.SWORD, ItemClassification.useful, 12),
    create_new_item("Club of Withering", "clubofwithering", EBF5ItemCategory.SWORD, ItemClassification.useful, 13),
    create_new_item("Crimson Razorback", "crimsonrazorback", EBF5ItemCategory.SWORD, ItemClassification.useful, 14),
    create_new_item("Dragon's Feather", "dragonsfeather", EBF5ItemCategory.SWORD, ItemClassification.useful, 15),
    create_new_item("Golden Axe", "goldenaxe", EBF5ItemCategory.SWORD, ItemClassification.useful, 16),
    create_new_item("Dark Stalker", "darkstalker", EBF5ItemCategory.SWORD, ItemClassification.useful, 17),
    create_new_item("Fusion Blade", "fusionblade", EBF5ItemCategory.SWORD, ItemClassification.useful, 18),
    create_new_item("Soul Eater", "souleather", EBF5ItemCategory.SWORD, ItemClassification.useful, 19),
    create_new_item("Love Blade", "loveblade", EBF5ItemCategory.SWORD, ItemClassification.useful, 20), # Seasonal

    # Staves
    create_new_item("Dark Tooth", "darktooth", EBF5ItemCategory.STAFF, ItemClassification.useful, 0), # Starting Equipment
    create_new_item("Sol Spear", "solspear", EBF5ItemCategory.STAFF, ItemClassification.useful, 1),
    create_new_item("Arctic Trident", "arctictrident", EBF5ItemCategory.STAFF, ItemClassification.useful, 2),
    create_new_item("Wrath of Zeus", "wrathofzeus", EBF5ItemCategory.STAFF, ItemClassification.useful, 3),
    create_new_item("Druid Staff", "druidstaff", EBF5ItemCategory.STAFF, ItemClassification.useful, 4),
    create_new_item("Nimbus Rod", "nimbusrod", EBF5ItemCategory.STAFF, ItemClassification.useful, 5), # Shop
    create_new_item("Dragon Wings", "dragonwings", EBF5ItemCategory.STAFF, ItemClassification.useful, 6),
    create_new_item("Gigavolt", "gigavolt", EBF5ItemCategory.STAFF, ItemClassification.useful, 7),
    create_new_item("Alchemy Set", "alchemyset", EBF5ItemCategory.STAFF, ItemClassification.useful, 8),
    create_new_item("Kaladanda", "kaladanda", EBF5ItemCategory.STAFF, ItemClassification.useful, 9),
    create_new_item("Wrecking Rod", "wreckingrod", EBF5ItemCategory.STAFF, ItemClassification.useful, 10),
    create_new_item("Elder's Wisdom", "elderswisdom", EBF5ItemCategory.STAFF, ItemClassification.useful, 11),
    create_new_item("Obsidian Staff", "obsidianstaff", EBF5ItemCategory.STAFF, ItemClassification.useful, 12),
    create_new_item("Celtic Cross", "celticcross", EBF5ItemCategory.STAFF, ItemClassification.useful, 13),
    create_new_item("The Knife", "knife", EBF5ItemCategory.STAFF, ItemClassification.useful, 14),
    create_new_item("Paper Fan", "paperfan", EBF5ItemCategory.STAFF, ItemClassification.useful, 15),
    create_new_item("Oak Staff", "oakstaff", EBF5ItemCategory.STAFF, ItemClassification.useful, 16),
    create_new_item("Beholding Eye", "beholdingeye", EBF5ItemCategory.STAFF, ItemClassification.useful, 17),
    create_new_item("Soul Crusher", "soulcrusher", EBF5ItemCategory.STAFF, ItemClassification.useful, 18),
    create_new_item("Shooting Star", "shootingstar", EBF5ItemCategory.STAFF, ItemClassification.useful, 19),
    create_new_item("Slime Staff", "slimestaff", EBF5ItemCategory.STAFF, ItemClassification.useful, 20), # Shop, Seasonal

    # Guns
    create_new_item("Shadow Blaster", "shadowblaster", EBF5ItemCategory.GUN, ItemClassification.useful, 0), # Starting Equipment
    create_new_item("Nitro Bomber XL", "nitrobomber", EBF5ItemCategory.GUN, ItemClassification.useful, 1),
    create_new_item("Hellfire Shotgun", "hellfireshotgun", EBF5ItemCategory.GUN, ItemClassification.useful, 2),
    create_new_item("Thunder Core", "thundercore", EBF5ItemCategory.GUN, ItemClassification.useful, 3),
    create_new_item("Deep Blue", "deepblue", EBF5ItemCategory.GUN, ItemClassification.useful, 4),
    create_new_item("Chainsaw Gun", "chainsawgun", EBF5ItemCategory.GUN, ItemClassification.useful, 5),
    create_new_item("Vortex Cannon", "vortexcannon", EBF5ItemCategory.GUN, ItemClassification.useful, 6), # Shop
    create_new_item("Sub Zero", "subzero", EBF5ItemCategory.GUN, ItemClassification.useful, 7),
    create_new_item("Biohazard Blaster", "biohazardblaster", EBF5ItemCategory.GUN, ItemClassification.useful, 8),
    create_new_item("Crystal Wing", "crystalwing", EBF5ItemCategory.GUN, ItemClassification.useful, 9),
    create_new_item("Heavy Claw", "heavyclaw", EBF5ItemCategory.GUN, ItemClassification.useful, 10),
    create_new_item("Soul Pistol", "soulpistol", EBF5ItemCategory.GUN, ItemClassification.useful, 11),
    create_new_item("Super Snipe ZX", "supersnipe", EBF5ItemCategory.GUN, ItemClassification.useful, 12),
    create_new_item("Coconut Shooter", "coconutshooter", EBF5ItemCategory.GUN, ItemClassification.useful, 13),
    create_new_item("Flame Titan", "flametitan", EBF5ItemCategory.GUN, ItemClassification.useful, 14),
    create_new_item("Heartstopper", "heartstopper", EBF5ItemCategory.GUN, ItemClassification.useful, 15),
    create_new_item("Gungnir", "gungnir", EBF5ItemCategory.GUN, ItemClassification.useful, 16),
    create_new_item("Spine Snapper", "spinesnapper", EBF5ItemCategory.GUN, ItemClassification.useful, 17),
    create_new_item("Desert Scorpion", "desertscorpion", EBF5ItemCategory.GUN, ItemClassification.useful, 18),
    create_new_item("Accelerator", "accelerator", EBF5ItemCategory.GUN, ItemClassification.useful, 19),
    create_new_item("Green Goliath", "greengoliath", EBF5ItemCategory.GUN, ItemClassification.useful, 20),

    # Bows
    create_new_item("Fairy Bow", "fairybow", EBF5ItemCategory.BOW, ItemClassification.useful, 0), # Starting Equipment
    create_new_item("Cold Steel", "coldsteel", EBF5ItemCategory.BOW, ItemClassification.useful, 1),
    create_new_item("Thor's Hammer", "thorshammer", EBF5ItemCategory.BOW, ItemClassification.useful, 2),
    create_new_item("Aquamarine", "aquamarine", EBF5ItemCategory.BOW, ItemClassification.useful, 3),
    create_new_item("Gaia's Gift", "gaiasgift", EBF5ItemCategory.BOW, ItemClassification.useful, 4),
    create_new_item("Crimson Dragon", "crimsondragon", EBF5ItemCategory.BOW, ItemClassification.useful, 5),
    create_new_item("Iron Tusk", "irontusk", EBF5ItemCategory.BOW, ItemClassification.useful, 6),
    create_new_item("Fenrir's Jaw", "fenrirsjaw", EBF5ItemCategory.BOW, ItemClassification.useful, 7), # Shop
    create_new_item("The Deceased", "thedeceased", EBF5ItemCategory.BOW, ItemClassification.useful, 8),
    create_new_item("Juggernaut", "juggernaut", EBF5ItemCategory.BOW, ItemClassification.useful, 9),
    create_new_item("Emerald Cyclone", "emeraldcyclone", EBF5ItemCategory.BOW, ItemClassification.useful, 10),
    create_new_item("Eagle Eye", "eagleeye", EBF5ItemCategory.BOW, ItemClassification.useful, 11),
    create_new_item("The Stinger", "thestinger", EBF5ItemCategory.BOW, ItemClassification.useful, 12),
    create_new_item("Chieftain's Horns", "chieftainshorns", EBF5ItemCategory.BOW, ItemClassification.useful, 13),
    create_new_item("Regal Turtle", "regalturtle", EBF5ItemCategory.BOW, ItemClassification.useful, 14),
    create_new_item("Alchemist's Bow", "alchemistsbow", EBF5ItemCategory.BOW, ItemClassification.useful, 15), # Shop
    create_new_item("Black Widow", "blackwidow", EBF5ItemCategory.BOW, ItemClassification.useful, 16),
    create_new_item("Angel Wing", "angelwing", EBF5ItemCategory.BOW, ItemClassification.useful, 17),
    create_new_item("Sharanga", "sharanga", EBF5ItemCategory.BOW, ItemClassification.useful, 18),
    create_new_item("Earth's Whisper", "earthswhisper", EBF5ItemCategory.BOW, ItemClassification.useful, 19),
    create_new_item("Heaven's Voice", "heavensvoice", EBF5ItemCategory.BOW, ItemClassification.useful, 20), # Seasonal

    # Toys
    create_new_item("Steel Buckler", "steelbuckler", EBF5ItemCategory.TOY, ItemClassification.useful, 0), # Starting Equipment
    create_new_item("Bandit Blade", "banditblade", EBF5ItemCategory.TOY, ItemClassification.useful, 1),
    create_new_item("Neon Lightbulb", "neonlightbulb", EBF5ItemCategory.TOY, ItemClassification.useful, 2),
    create_new_item("Honjo Masamune", "masamune", EBF5ItemCategory.TOY, ItemClassification.useful, 3),
    create_new_item("Riot Shield", "riotshield", EBF5ItemCategory.TOY, ItemClassification.useful, 4),
    create_new_item("Leaf Shield", "leafshield", EBF5ItemCategory.TOY, ItemClassification.useful, 5),
    create_new_item("Star Hammer", "starhammer", EBF5ItemCategory.TOY, ItemClassification.useful, 6),
    create_new_item("Dog Sausage", "dogsausage", EBF5ItemCategory.TOY, ItemClassification.useful, 7),
    create_new_item("Icecream Sandwich", "icecreamsandwich", EBF5ItemCategory.TOY, ItemClassification.useful, 8), # Shop
    create_new_item("Godly Book", "godlybook", EBF5ItemCategory.TOY, ItemClassification.useful, 9),
    create_new_item("Human Skull", "humanskull", EBF5ItemCategory.TOY, ItemClassification.useful, 10),
    create_new_item("Blood Bank", "bloodbank", EBF5ItemCategory.TOY, ItemClassification.useful, 11),
    create_new_item("Viking Buckler", "vikingbuckler", EBF5ItemCategory.TOY, ItemClassification.useful, 12), # Shop
    create_new_item("Turtle Shell", "turtleshell", EBF5ItemCategory.TOY, ItemClassification.useful, 13),
    create_new_item("Elven Shield", "elvenshield", EBF5ItemCategory.TOY, ItemClassification.useful, 14),
    create_new_item("Pixel Popper", "pixelpopper", EBF5ItemCategory.TOY, ItemClassification.useful, 15),
    create_new_item("Book of Spells", "bookofspells", EBF5ItemCategory.TOY, ItemClassification.useful, 16),
    create_new_item("Power Paw", "powerpaw", EBF5ItemCategory.TOY, ItemClassification.useful, 17),
    create_new_item("Devil's Sunrise", "devilssunrise", EBF5ItemCategory.TOY, ItemClassification.useful, 18),
    create_new_item("King's Guard", "kingsguard", EBF5ItemCategory.TOY, ItemClassification.useful, 19),
    create_new_item("Buster Sword", "bustersword", EBF5ItemCategory.TOY, ItemClassification.useful, 20),

    # Male Hats
    create_new_item("Captain's Hat", "captainshat", EBF5ItemCategory.MALE_HATS, ItemClassification.useful, 0), # Starting Equipment
    create_new_item("Knight's Helmet", "knightshelmet", EBF5ItemCategory.MALE_HATS, ItemClassification.useful, 1), # Starting Equipment
    create_new_item("Officer's Hat", "officershat", EBF5ItemCategory.MALE_HATS, ItemClassification.useful, 2), # Starting Equipment
    create_new_item("Horned Helmet", "hornedhelmet", EBF5ItemCategory.MALE_HATS, ItemClassification.useful, 3),
    create_new_item("Spartan Helmet", "spartanhelmet", EBF5ItemCategory.MALE_HATS, ItemClassification.useful, 4),
    create_new_item("Genji Helmet", "genjihelmet", EBF5ItemCategory.MALE_HATS, ItemClassification.useful, 5),
    create_new_item("Basket Hat", "baskethat", EBF5ItemCategory.MALE_HATS, ItemClassification.useful, 6),
    create_new_item("Dragon Helm", "dragonhelm", EBF5ItemCategory.MALE_HATS, ItemClassification.useful, 7),
    create_new_item("Army Helmet", "armyhelmet", EBF5ItemCategory.MALE_HATS, ItemClassification.useful, 8), # Shop
    create_new_item("Space Helmet", "spacehelmet", EBF5ItemCategory.MALE_HATS, ItemClassification.useful, 9),
    create_new_item("Scottish Cap", "scottishcap", EBF5ItemCategory.MALE_HATS, ItemClassification.useful, 10),
    create_new_item("Spelunking Hat", "spelunkinghat", EBF5ItemCategory.MALE_HATS, ItemClassification.useful, 11),
    create_new_item("Wizard Hat", "wizardhat", EBF5ItemCategory.MALE_HATS, ItemClassification.useful, 12),
    create_new_item("Headband", "headband", EBF5ItemCategory.MALE_HATS, ItemClassification.useful, 13),
    create_new_item("Necromancer's Helmet", "necromandershelmet", EBF5ItemCategory.MALE_HATS, ItemClassification.useful, 14),
    create_new_item("Cardboard Box", "cardboardbox", EBF5ItemCategory.MALE_HATS, ItemClassification.useful, 15),
    create_new_item("Gas Mask", "gasmask", EBF5ItemCategory.MALE_HATS, ItemClassification.useful, 16),
    create_new_item("Death Mask", "deathmask", EBF5ItemCategory.MALE_HATS, ItemClassification.useful, 17),
    create_new_item("Puppy Hat", "puppyhat", EBF5ItemCategory.MALE_HATS, ItemClassification.useful, 18),
    create_new_item("Pumpkin Head", "pumpkinhead", EBF5ItemCategory.MALE_HATS, ItemClassification.useful, 19), # Shop, Seasonal
    create_new_item("Santa Hat", "santahat", EBF5ItemCategory.MALE_HATS, ItemClassification.useful, 20), # Shop, Seasonal

    # Male Armor
    create_new_item("Hobo Clothes", "hoboclothes", EBF5ItemCategory.MALE_ARMOR, ItemClassification.useful, 0), # Starting Equipment
    create_new_item("Heroic Armor", "heroicarmor", EBF5ItemCategory.MALE_ARMOR, ItemClassification.useful, 1), # Starting Equipment
    create_new_item("Officer's Coat", "officerscoat", EBF5ItemCategory.MALE_ARMOR, ItemClassification.useful, 2), # Starting Equipment
    create_new_item("Captain's Coat", "captainscoat", EBF5ItemCategory.MALE_ARMOR, ItemClassification.useful, 3),
    create_new_item("Viking Fur", "vikingfur", EBF5ItemCategory.MALE_ARMOR, ItemClassification.useful, 4), # Shop
    create_new_item("Spartan Cuirass", "spartancuirass", EBF5ItemCategory.MALE_ARMOR, ItemClassification.useful, 5),
    create_new_item("Genji Armor", "genjiarmor", EBF5ItemCategory.MALE_ARMOR, ItemClassification.useful, 6), # Shop
    create_new_item("Ninja Gear", "ninjagear", EBF5ItemCategory.MALE_ARMOR, ItemClassification.useful, 7),
    create_new_item("Dragon Armor", "dragonarmor", EBF5ItemCategory.MALE_ARMOR, ItemClassification.useful, 8),
    create_new_item("Camo Jacket", "camojacket", EBF5ItemCategory.MALE_ARMOR, ItemClassification.useful, 9),
    create_new_item("Space Ace", "spaceace", EBF5ItemCategory.MALE_ARMOR, ItemClassification.useful, 10),
    create_new_item("Scottish Kilt", "scottishkilt", EBF5ItemCategory.MALE_ARMOR, ItemClassification.useful, 11),
    create_new_item("Explorer's Jacket", "explorersjacket", EBF5ItemCategory.MALE_ARMOR, ItemClassification.useful, 12),
    create_new_item("Wizard Robe", "wizardrobe", EBF5ItemCategory.MALE_ARMOR, ItemClassification.useful, 13),
    create_new_item("Turtle Gi", "turtlegi", EBF5ItemCategory.MALE_ARMOR, ItemClassification.useful, 14),
    create_new_item("Flame Suit", "flamesuit", EBF5ItemCategory.MALE_ARMOR, ItemClassification.useful, 15),
    create_new_item("Hipster Shirt", "hipstershirt", EBF5ItemCategory.MALE_ARMOR, ItemClassification.useful, 16),
    create_new_item("Shell Armor", "shellarmor", EBF5ItemCategory.MALE_ARMOR, ItemClassification.useful, 17),
    create_new_item("Priest's Tunic", "prieststunic", EBF5ItemCategory.MALE_ARMOR, ItemClassification.useful, 18),
    create_new_item("Coat of Teeth", "coatofteeth", EBF5ItemCategory.MALE_ARMOR, ItemClassification.useful, 19), # Seasonal
    create_new_item("Santa Outfit", "santaoutfit", EBF5ItemCategory.MALE_ARMOR, ItemClassification.useful, 20), # Seasonal

    # Female Hats
    create_new_item("Red Ribbon", "redribbon", EBF5ItemCategory.FEMALE_HATS, ItemClassification.useful, 0), # Starting Equipment
    create_new_item("Amber Bobble", "fierybobble", EBF5ItemCategory.FEMALE_HATS, ItemClassification.useful, 1), # Starting Equipment
    create_new_item("Nurse Hat", "nursehat", EBF5ItemCategory.FEMALE_HATS, ItemClassification.useful, 2), # Shop
    create_new_item("Fur Hat", "furhat", EBF5ItemCategory.FEMALE_HATS, ItemClassification.useful, 3),
    create_new_item("Pope Hat", "popehat", EBF5ItemCategory.FEMALE_HATS, ItemClassification.useful, 4),
    create_new_item("Leafy Hairclip", "leafyhairclip", EBF5ItemCategory.FEMALE_HATS, ItemClassification.useful, 5),
    create_new_item("Curly Horns", "curlyhorns", EBF5ItemCategory.FEMALE_HATS, ItemClassification.useful, 6),
    create_new_item("Cat Ears", "kittyears", EBF5ItemCategory.FEMALE_HATS, ItemClassification.useful, 7),
    create_new_item("Flower Bobble", "flowerbobble", EBF5ItemCategory.FEMALE_HATS, ItemClassification.useful, 8),
    create_new_item("Dark Bobble", "darkbobble", EBF5ItemCategory.FEMALE_HATS, ItemClassification.useful, 9),
    create_new_item("Slime Bunny", "slimebunny", EBF5ItemCategory.FEMALE_HATS, ItemClassification.useful, 10),
    create_new_item("Ninja Chopsticks", "ninjachopsticks", EBF5ItemCategory.FEMALE_HATS, ItemClassification.useful, 11),
    create_new_item("Robot Ears", "robotears", EBF5ItemCategory.FEMALE_HATS, ItemClassification.useful, 12),
    create_new_item("Drill Bits", "drillbits", EBF5ItemCategory.FEMALE_HATS, ItemClassification.useful, 13),
    create_new_item("Bunny Ears", "bunnyears", EBF5ItemCategory.FEMALE_HATS, ItemClassification.useful, 14),
    create_new_item("Ice Shards", "iceshards", EBF5ItemCategory.FEMALE_HATS, ItemClassification.useful, 15),
    create_new_item("Royal Crown", "royalcrown", EBF5ItemCategory.FEMALE_HATS, ItemClassification.useful, 16),
    create_new_item("Rubber Duck", "rubberduck", EBF5ItemCategory.FEMALE_HATS, ItemClassification.useful, 17),
    create_new_item("Blue Elephant", "blueelephant", EBF5ItemCategory.FEMALE_HATS, ItemClassification.useful, 18),
    create_new_item("Spider Bobble", "spiderbobble", EBF5ItemCategory.FEMALE_HATS, ItemClassification.useful, 19), # Shop, Seasonal
    create_new_item("Holly Hairpin", "hollyhairpin", EBF5ItemCategory.FEMALE_HATS, ItemClassification.useful, 20), # Shop, Seasonal

    # Female Armor
    create_new_item("Red Dress", "reddress", EBF5ItemCategory.FEMALE_ARMOR, ItemClassification.useful, 0), # Starting Equipment
    create_new_item("Ranger Skirt", "rangerskirt", EBF5ItemCategory.FEMALE_ARMOR, ItemClassification.useful, 1), # Starting Equipment
    create_new_item("Nurse Uniform", "nurseuniform", EBF5ItemCategory.FEMALE_ARMOR, ItemClassification.useful, 2), # Shop
    create_new_item("Fur Dress", "furdress", EBF5ItemCategory.FEMALE_ARMOR, ItemClassification.useful, 3),
    create_new_item("Pope Dress", "popedress", EBF5ItemCategory.FEMALE_ARMOR, ItemClassification.useful, 4),
    create_new_item("Cactus Dress", "cactusdress", EBF5ItemCategory.FEMALE_ARMOR, ItemClassification.useful, 5),
    create_new_item("Cow Costume", "cowcostume", EBF5ItemCategory.FEMALE_ARMOR, ItemClassification.useful, 6),
    create_new_item("Maid Outfit", "maidoutfit", EBF5ItemCategory.FEMALE_ARMOR, ItemClassification.useful, 7),
    create_new_item("Summer Kimono", "summerkimono", EBF5ItemCategory.FEMALE_ARMOR, ItemClassification.useful, 8),
    create_new_item("Dark Gown", "darkgown", EBF5ItemCategory.FEMALE_ARMOR, ItemClassification.useful, 9),
    create_new_item("Magical Skirt", "magicalskirt", EBF5ItemCategory.FEMALE_ARMOR, ItemClassification.useful, 10),
    create_new_item("Ninja Skirt", "ninjaskirt", EBF5ItemCategory.FEMALE_ARMOR, ItemClassification.useful, 11),
    create_new_item("Mecha Suit", "mechasuit", EBF5ItemCategory.FEMALE_ARMOR, ItemClassification.useful, 12),
    create_new_item("Obsidian Armor", "obsidianarmor", EBF5ItemCategory.FEMALE_ARMOR, ItemClassification.useful, 13),
    create_new_item("School Uniform", "schooluniform", EBF5ItemCategory.FEMALE_ARMOR, ItemClassification.useful, 14),
    create_new_item("Bubble Dress", "bubblydress", EBF5ItemCategory.FEMALE_ARMOR, ItemClassification.useful, 15), # Shop
    create_new_item("Camo Skirt", "camoskirt", EBF5ItemCategory.FEMALE_ARMOR, ItemClassification.useful, 16),
    create_new_item("Sami Dress", "samidress", EBF5ItemCategory.FEMALE_ARMOR, ItemClassification.useful, 17),
    create_new_item("Casual Skirt", "casualskirt", EBF5ItemCategory.FEMALE_ARMOR, ItemClassification.useful, 18),
    create_new_item("Spider Gown", "spidergown", EBF5ItemCategory.FEMALE_ARMOR, ItemClassification.useful, 19), # Seasonal
    create_new_item("Santa Skirt", "santaskirt", EBF5ItemCategory.FEMALE_ARMOR, ItemClassification.useful, 20), # Seasonal

    # Flairs
    create_new_item("Flame Badge", "flamebadge", EBF5ItemCategory.FLAIR, ItemClassification.useful, 0),
    create_new_item("Lightning Badge", "lightningbadge", EBF5ItemCategory.FLAIR, ItemClassification.useful, 1),
    create_new_item("Frost Badge", "frostbadge", EBF5ItemCategory.FLAIR, ItemClassification.useful, 2),
    create_new_item("Pearl Necklace", "pearlnecklace", EBF5ItemCategory.FLAIR, ItemClassification.useful, 3),
    create_new_item("Surgical Mask", "surgicalmask", EBF5ItemCategory.FLAIR, ItemClassification.useful, 4),
    create_new_item("Angel Pin", "angelpin", EBF5ItemCategory.FLAIR, ItemClassification.useful, 5),
    create_new_item("Bandage", "bandage", EBF5ItemCategory.FLAIR, ItemClassification.useful, 6),
    create_new_item("Iron Cross", "ironcross", EBF5ItemCategory.FLAIR, ItemClassification.useful, 7),
    create_new_item("Silver Cross", "silvercross", EBF5ItemCategory.FLAIR, ItemClassification.useful, 8),
    create_new_item("Golden Pendant", "goldenpentagram", EBF5ItemCategory.FLAIR, ItemClassification.useful, 9),
    create_new_item("Nano Machines", "nanomachines", EBF5ItemCategory.FLAIR, ItemClassification.useful, 10),
    create_new_item("Battle Paint", "battlepaint", EBF5ItemCategory.FLAIR, ItemClassification.useful, 11),
    create_new_item("Lucky Clover", "luckyclover", EBF5ItemCategory.FLAIR, ItemClassification.useful, 12),
    create_new_item("Hoop Earrings", "hoopearings", EBF5ItemCategory.FLAIR, ItemClassification.useful, 13),
    create_new_item("The Tr*force", "thetriforce", EBF5ItemCategory.FLAIR, ItemClassification.useful, 14),
    create_new_item("Green Cross", "greencross", EBF5ItemCategory.FLAIR, ItemClassification.useful, 15),
    create_new_item("Fairy", "fairy", EBF5ItemCategory.FLAIR, ItemClassification.useful, 16),
    create_new_item("Pocket Watch", "pocketwatch", EBF5ItemCategory.FLAIR, ItemClassification.useful, 17), # Shop
    create_new_item("Meow Meow Badge", "meowmeowbadge", EBF5ItemCategory.FLAIR, ItemClassification.useful, 18),
    create_new_item("Captain Viridian", "viridian", EBF5ItemCategory.FLAIR, ItemClassification.useful, 19),
    create_new_item("Agnry Faic", "angryfaic", EBF5ItemCategory.FLAIR, ItemClassification.useful, 20),
    create_new_item("Target Badge", "targetbadge", EBF5ItemCategory.FLAIR, ItemClassification.useful, 21),
    create_new_item("Tentacle", "tentacle", EBF5ItemCategory.FLAIR, ItemClassification.useful, 22),
    create_new_item("Peace Badge", "peacebadge", EBF5ItemCategory.FLAIR, ItemClassification.useful, 23),
    create_new_item("Crossbone Pin", "crossbonepin", EBF5ItemCategory.FLAIR, ItemClassification.useful, 24),
    create_new_item("Chrome Earrings", "chromeearings", EBF5ItemCategory.FLAIR, ItemClassification.useful, 25),
    create_new_item("Amethyst Earrings", "amethystearings", EBF5ItemCategory.FLAIR, ItemClassification.useful, 26),
    create_new_item("Emerald Earrings", "emeraldearings", EBF5ItemCategory.FLAIR, ItemClassification.useful, 27),
    create_new_item("Fat Fly", "fatfly", EBF5ItemCategory.FLAIR, ItemClassification.useful, 28),
    create_new_item("Bitey Badge", "biteybadge", EBF5ItemCategory.FLAIR, ItemClassification.useful, 29),
    create_new_item("Baby Penguin", "babypenguin", EBF5ItemCategory.FLAIR, ItemClassification.useful, 30),
    create_new_item("Pet Rock", "petrock", EBF5ItemCategory.FLAIR, ItemClassification.useful, 31),
    create_new_item("Tetromino", "tetromino", EBF5ItemCategory.FLAIR, ItemClassification.useful, 32),
    create_new_item("Pixel Glasses", "pixelglasses", EBF5ItemCategory.FLAIR, ItemClassification.useful, 33),
    create_new_item("Fake Mustache", "fakemustache", EBF5ItemCategory.FLAIR, ItemClassification.useful, 34),
    create_new_item("Big Eyebrows", "bigeyebrows", EBF5ItemCategory.FLAIR, ItemClassification.useful, 35),
    create_new_item("RAM Chip", "ramchip", EBF5ItemCategory.FLAIR, ItemClassification.useful, 36),
    create_new_item("Juicy Beast", "juicybeast", EBF5ItemCategory.FLAIR, ItemClassification.useful, 37),
    create_new_item("Small Cloud", "smallcloud", EBF5ItemCategory.FLAIR, ItemClassification.useful, 38),
    create_new_item("Dinosaur Egg", "dinoegg", EBF5ItemCategory.FLAIR, ItemClassification.useful, 39),
    create_new_item("Lucky Fish", "luckyfish", EBF5ItemCategory.FLAIR, ItemClassification.useful, 40), # Shop, Seasonal
    create_new_item("Coin Charm", "coincharm", EBF5ItemCategory.FLAIR, ItemClassification.useful, 41), # Seasonal
    create_new_item("Mini Drone", "minidrone", EBF5ItemCategory.FLAIR, ItemClassification.useful, 42),
    create_new_item("Heart Pendant", "heartpendant", EBF5ItemCategory.FLAIR, ItemClassification.useful, 43), # Shop, Seasonal
    create_new_item("The One R*ng", "onering", EBF5ItemCategory.FLAIR, ItemClassification.useful, 44),
    create_new_item("Companion C*be", "companioncube", EBF5ItemCategory.FLAIR, ItemClassification.useful, 45),
    create_new_item("Dog Tags", "dogtags", EBF5ItemCategory.FLAIR, ItemClassification.useful, 46),
    create_new_item("Narutomaki", "narutomaki", EBF5ItemCategory.FLAIR, ItemClassification.useful, 47),
    create_new_item("Cat Tail", "cattail", EBF5ItemCategory.FLAIR, ItemClassification.useful, 48),
    create_new_item("Tooth", "tooth", EBF5ItemCategory.FLAIR, ItemClassification.useful, 49),
    create_new_item("Balance Badge", "balancebadge", EBF5ItemCategory.FLAIR, ItemClassification.useful, 50),
    create_new_item("Sword Medal", "swordmedal", EBF5ItemCategory.FLAIR, ItemClassification.useful, 51),
    create_new_item("Shield Medal", "shieldmedal", EBF5ItemCategory.FLAIR, ItemClassification.useful, 52),
    create_new_item("Gold Star", "goldstar", EBF5ItemCategory.FLAIR, ItemClassification.useful, 53),
    create_new_item("Platinum Star", "platinumstar", EBF5ItemCategory.FLAIR, ItemClassification.useful, 54),

    # Cards
    create_new_item("Card 01 (Baby Bush)", "card1", EBF5ItemCategory.CARD, ItemClassification.useful, 0),
    create_new_item("Card 02 (Big Bush)", "card2", EBF5ItemCategory.CARD, ItemClassification.useful, 1),
    create_new_item("Card 03 (Bazooka Bush)", "card3", EBF5ItemCategory.CARD, ItemClassification.useful, 2),
    create_new_item("Card 04 (Creepy Idol)", "card4", EBF5ItemCategory.CARD, ItemClassification.useful, 3),
    create_new_item("Card 05 (Undead Boulder)", "card5", EBF5ItemCategory.CARD, ItemClassification.useful, 4),
    create_new_item("Card 06 (Snarky Radish)", "card6", EBF5ItemCategory.CARD, ItemClassification.useful, 5),
    create_new_item("Card 07 (Snarky Tree)", "card7", EBF5ItemCategory.CARD, ItemClassification.useful, 6),
    create_new_item("Card 08 (Eyeball Plant)", "card8", EBF5ItemCategory.CARD, ItemClassification.useful, 7),
    create_new_item("Card 09 (Beholding Bat)", "card9", EBF5ItemCategory.CARD, ItemClassification.useful, 8),
    create_new_item("Card 10 (Beholding Beast)", "card10", EBF5ItemCategory.CARD, ItemClassification.useful, 9),
    create_new_item("Card 11 (Potted Gloop)", "card11", EBF5ItemCategory.CARD, ItemClassification.useful, 10),
    create_new_item("Card 12 (Crystal Gloop)", "card12", EBF5ItemCategory.CARD, ItemClassification.useful, 11),
    create_new_item("Card 13 (Sandstone Gloop)", "card13", EBF5ItemCategory.CARD, ItemClassification.useful, 12),
    create_new_item("Card 14 (Famine Face)", "card14", EBF5ItemCategory.CARD, ItemClassification.useful, 13),
    create_new_item("Card 15 (Frosty Face)", "card15", EBF5ItemCategory.CARD, ItemClassification.useful, 14),
    create_new_item("Card 16 (Fire Face)", "card16", EBF5ItemCategory.CARD, ItemClassification.useful, 15),
    create_new_item("Card 17 (Cursed Medallion)", "card17", EBF5ItemCategory.CARD, ItemClassification.useful, 16),
    create_new_item("Card 18 (Cursed Chest)", "card18", EBF5ItemCategory.CARD, ItemClassification.useful, 17),
    create_new_item("Card 19 (Spy Satellite)", "card19", EBF5ItemCategory.CARD, ItemClassification.useful, 18),
    create_new_item("Card 20 (Flybot Drone)", "card20", EBF5ItemCategory.CARD, ItemClassification.useful, 19),
    create_new_item("Card 21 (Lava Slime)", "card21", EBF5ItemCategory.CARD, ItemClassification.useful, 20),
    create_new_item("Card 22 (Magma Slime)", "card22", EBF5ItemCategory.CARD, ItemClassification.useful, 21),
    create_new_item("Card 23 (Volcano Slime)", "card23", EBF5ItemCategory.CARD, ItemClassification.useful, 22),
    create_new_item("Card 24 (Touchy Octopus)", "card24", EBF5ItemCategory.CARD, ItemClassification.useful, 23),
    create_new_item("Card 25 (Angry Bee)", "card25", EBF5ItemCategory.CARD, ItemClassification.useful, 24),
    create_new_item("Card 26 (Fighter Bee)", "card26", EBF5ItemCategory.CARD, ItemClassification.useful, 25),
    create_new_item("Card 27 (Mountain Goat)", "card27", EBF5ItemCategory.CARD, ItemClassification.useful, 26),
    create_new_item("Card 28 (Chibi Robot)", "card28", EBF5ItemCategory.CARD, ItemClassification.useful, 27),
    create_new_item("Card 29 (Dai Robot)", "card29", EBF5ItemCategory.CARD, ItemClassification.useful, 28),
    create_new_item("Card 30 (Normal Turtle)", "card30", EBF5ItemCategory.CARD, ItemClassification.useful, 29),
    create_new_item("Card 31 (Derpy Turtle)", "card31", EBF5ItemCategory.CARD, ItemClassification.useful, 30),
    create_new_item("Card 32 (Titanic Turtle)", "card32", EBF5ItemCategory.CARD, ItemClassification.useful, 31),
    create_new_item("Card 33 (Sea Jelly)", "card33", EBF5ItemCategory.CARD, ItemClassification.useful, 32),
    create_new_item("Card 34 (Electron Child)", "card34", EBF5ItemCategory.CARD, ItemClassification.useful, 33),
    create_new_item("Card 35 (Electron Cloud)", "card35", EBF5ItemCategory.CARD, ItemClassification.useful, 34),
    create_new_item("Card 36 (Electron Knight)", "card36", EBF5ItemCategory.CARD, ItemClassification.useful, 35),
    create_new_item("Card 37 (Sacred Guardian)", "card37", EBF5ItemCategory.CARD, ItemClassification.useful, 36),
    create_new_item("Card 38 (Evil Fungus)", "card38", EBF5ItemCategory.CARD, ItemClassification.useful, 37),
    create_new_item("Card 39 (Ice Mite)", "card39", EBF5ItemCategory.CARD, ItemClassification.useful, 38),
    create_new_item("Card 40 (Ice Roach)", "card40", EBF5ItemCategory.CARD, ItemClassification.useful, 39),
    create_new_item("Card 41 (Pupper)", "card41", EBF5ItemCategory.CARD, ItemClassification.useful, 40),
    create_new_item("Card 42 (Doggo)", "card42", EBF5ItemCategory.CARD, ItemClassification.useful, 41),
    create_new_item("Card 43 (Specter)", "card43", EBF5ItemCategory.CARD, ItemClassification.useful, 42),
    create_new_item("Card 44 (Hollow Soldier)", "card44", EBF5ItemCategory.CARD, ItemClassification.useful, 43),
    create_new_item("Card 45 (Fire Elemental)", "card45", EBF5ItemCategory.CARD, ItemClassification.useful, 44),
    create_new_item("Card 46 (Donut Snake)", "card46", EBF5ItemCategory.CARD, ItemClassification.useful, 45),
    create_new_item("Card 47 (Toaster)", "card47", EBF5ItemCategory.CARD, ItemClassification.useful, 46),
    create_new_item("Card 48 (Baby Bacon)", "card48", EBF5ItemCategory.CARD, ItemClassification.useful, 47),
    create_new_item("Card 49 (Bacon Roll)", "card49", EBF5ItemCategory.CARD, ItemClassification.useful, 48),
    create_new_item("Card 50 (Adult Bacon)", "card50", EBF5ItemCategory.CARD, ItemClassification.useful, 49),

    # Skills
    create_new_item("Ivy", "ivy", EBF5ItemCategory.SKILL, ItemClassification.useful, 0),
    create_new_item("Acid", "acid3", EBF5ItemCategory.SKILL, ItemClassification.useful, 1),
    create_new_item("Gale", "gale", EBF5ItemCategory.SKILL, ItemClassification.useful, 2),
    create_new_item("Shock", "laserblade", EBF5ItemCategory.SKILL, ItemClassification.useful, 3),
    create_new_item("Sand", "sand", EBF5ItemCategory.SKILL, ItemClassification.useful, 4),
    create_new_item("Bullet Bob", "bulletbob", EBF5ItemCategory.SKILL, ItemClassification.useful, 5),
    create_new_item("Purging Flame", "purgingflame", EBF5ItemCategory.SKILL, ItemClassification.useful, 6),
    create_new_item("Giga Drill", "teradrill", EBF5ItemCategory.SKILL, ItemClassification.useful, 7),
    create_new_item("Electron Gun", "electrongun", EBF5ItemCategory.SKILL, ItemClassification.useful, 8),
    create_new_item("Bubble Ring", "bubblering", EBF5ItemCategory.SKILL, ItemClassification.useful, 9),
    create_new_item("Gaia Seed", "gaia", EBF5ItemCategory.SKILL, ItemClassification.useful, 10),
    create_new_item("Bubble", "bubbles", EBF5ItemCategory.SKILL, ItemClassification.useful, 11),
    create_new_item("Air", "air", EBF5ItemCategory.SKILL, ItemClassification.useful, 12),
    create_new_item("Energy", "energy", EBF5ItemCategory.SKILL, ItemClassification.useful, 13),
    create_new_item("Sawblade", "sawblade", EBF5ItemCategory.SKILL, ItemClassification.useful, 14),
    create_new_item("Snow Bunnies", "snowbunny", EBF5ItemCategory.SKILL, ItemClassification.useful, 15),
    create_new_item("Fire Spin", "firespin", EBF5ItemCategory.SKILL, ItemClassification.useful, 16),
    create_new_item("Fairy Bombs", "fairy2", EBF5ItemCategory.SKILL, ItemClassification.useful, 17),
    create_new_item("Demon Swords", "retroswords", EBF5ItemCategory.SKILL, ItemClassification.useful, 18),
    create_new_item("Geometry", "geometry", EBF5ItemCategory.SKILL, ItemClassification.useful, 19),
    create_new_item("Encore", "encore", EBF5ItemCategory.SKILL, ItemClassification.useful, 20),
    create_new_item("Power Metal", "powermetal", EBF5ItemCategory.SKILL, ItemClassification.useful, 21),
    create_new_item("Screamer", "screamer", EBF5ItemCategory.SKILL, ItemClassification.useful, 22),
    create_new_item("The Reaper", "death", EBF5ItemCategory.SKILL, ItemClassification.useful, 23),
    create_new_item("Lock On", "lockon", EBF5ItemCategory.SKILL, ItemClassification.useful, 24),
    create_new_item("Heavenly Shield", "guardian", EBF5ItemCategory.SKILL, ItemClassification.useful, 25),
    create_new_item("Reflex", "reflex", EBF5ItemCategory.SKILL, ItemClassification.useful, 26),
    create_new_item("Enfeeble", "enfeeble", EBF5ItemCategory.SKILL, ItemClassification.useful, 27),
    create_new_item("Sharpen", "sharpen", EBF5ItemCategory.SKILL, ItemClassification.useful, 28),
    create_new_item("Bind", "bind", EBF5ItemCategory.SKILL, ItemClassification.useful, 29),
    create_new_item("Flare", "flare", EBF5ItemCategory.SKILL, ItemClassification.useful, 30),
    create_new_item("Revive", "revive", EBF5ItemCategory.SKILL, ItemClassification.useful, 31),
    create_new_item("Purify", "purify", EBF5ItemCategory.SKILL, ItemClassification.useful, 32),
    create_new_item("Phyrnna's Blessing", "musicalblast", EBF5ItemCategory.SKILL, ItemClassification.useful, 33),
    create_new_item("Firecrackers", "firecrackers", EBF5ItemCategory.SKILL, ItemClassification.useful, 34), # Seasonal

    # Limit Breaks
    create_new_item("Annihilate", "annihilate", EBF5ItemCategory.LIMIT_BREAK, ItemClassification.useful, 0),
    create_new_item("Supernova", "supernova", EBF5ItemCategory.LIMIT_BREAK, ItemClassification.useful, 1),
    create_new_item("Absolute Zero", "abzero", EBF5ItemCategory.LIMIT_BREAK, ItemClassification.useful, 2),
    create_new_item("Tsunami", "tsunami", EBF5ItemCategory.LIMIT_BREAK, ItemClassification.useful, 3),
    create_new_item("Black Hole", "blackhole", EBF5ItemCategory.LIMIT_BREAK, ItemClassification.useful, 4),
    create_new_item("Seven Swords", "sevenswords", EBF5ItemCategory.LIMIT_BREAK, ItemClassification.useful, 5),
    create_new_item("Death Metal", "deathmetal", EBF5ItemCategory.LIMIT_BREAK, ItemClassification.useful, 6),
    create_new_item("Hidden Power", "rapture", EBF5ItemCategory.LIMIT_BREAK, ItemClassification.useful, 7),
    create_new_item("Art Attack", "artattack", EBF5ItemCategory.LIMIT_BREAK, ItemClassification.useful, 8),

    # Crafting Items
    create_new_item("Snowball", "snowball", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 0),
    create_new_item("Wool", "wool", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 1),
    create_new_item("Brick", "brick", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 2),
    create_new_item("Earth Ball", "earth", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 3),
    create_new_item("Sea Shell", "seashell", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 4),
    create_new_item("Cactus", "cactus", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 5),
    create_new_item("Iron Plate", "iron", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 6),
    create_new_item("Shuriken", "shuriken", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 7),
    create_new_item("White Feather", "feather", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 8),
    create_new_item("Jungle Flower", "flower", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 9),
    create_new_item("Spring", "spring", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 10),
    create_new_item("Soft Wood", "wood", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 11),
    create_new_item("Hand Bomb", "bomb", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 12),
    create_new_item("An Herb", "herb", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 13),
    create_new_item("Copper Pipe", "pipe", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 14),
    create_new_item("Super Tape", "tape", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 15),
    create_new_item("Geode", "geode", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 16),
    create_new_item("Gash Root", "root", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 17),
    create_new_item("Gunpowder", "powder", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 18),
    create_new_item("Glass Shards", "glass", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 19),
    create_new_item("Fine Fur", "fur", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 20),
    create_new_item("Butterfly Wing", "wing", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 21),
    create_new_item("Rainbow Ore", "gems", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 22),
    create_new_item("Liquid Ice", "ice", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 23),
    create_new_item("Solid Water", "water", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 24),
    create_new_item("Belt Buckle", "buckle", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 25),
    create_new_item("Steel Plate", "steel", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 26),
    create_new_item("Magma Chunk", "magma", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 27),
    create_new_item("Floppy", "floppy", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 28),
    create_new_item("Silk", "silk", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 29),
    create_new_item("Metal Gear", "gear", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 30),
    create_new_item("Plastic", "plastic", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 31),
    create_new_item("Amber", "amber", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 32),
    create_new_item("Leather", "leather", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 33),
    create_new_item("Bio Virus", "virus", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 34),
    create_new_item("Razor Claw", "claw", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 35),
    create_new_item("Sacred Rune", "rune2", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 36),
    create_new_item("Bone Spike", "spike", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 37),
    create_new_item("Silver Plate", "silver", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 38),
    create_new_item("Satin", "satin", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 39),
    create_new_item("Ruby", "ruby", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 40),
    create_new_item("Topaz", "topaz", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 41),
    create_new_item("Sapphire", "sapphire", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 42),
    create_new_item("Emerald", "emerald", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 43),
    create_new_item("Gold Plate", "gold", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 44),
    create_new_item("Dark Rune", "rune", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 45),
    create_new_item("P2 Processor", "cpu", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 46),
    create_new_item("Nano Fibre", "kevlar", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 47),
    create_new_item("Opal", "opal", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 48),
    create_new_item("Lecko Brick", "lego", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 49),
    create_new_item("Moon Pearl", "moonpearl", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 50),
    create_new_item("Dragon Scales", "scales", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 51),
    create_new_item("Game Child", "gamechild", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 52),
    create_new_item("Titanium", "titanium", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 53),
    create_new_item("Diamond", "diamond", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 54),
    create_new_item("Dark Matter", "darkmatter", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 55),
    create_new_item("Plutonium Core", "plutonium", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 56),
    create_new_item("The Holy Grail", "grail", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 57),
    create_new_item("Mythril Shards", "mythril", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 58),
    create_new_item("Star Fragment", "starfragment", EBF5ItemCategory.CRAFTING, ItemClassification.filler, 59),

    # Food
    create_new_item("Pumpkin", "pumpkin", EBF5ItemCategory.FOOD, ItemClassification.filler, 0),
    create_new_item("Pineapple", "pineapple", EBF5ItemCategory.FOOD, ItemClassification.filler, 1),
    create_new_item("Watermelon", "watermelon", EBF5ItemCategory.FOOD, ItemClassification.filler, 2),
    create_new_item("Dragon Fruit", "dragonfruit", EBF5ItemCategory.FOOD, ItemClassification.filler, 3),
    create_new_item("Raspberries", "raspberries", EBF5ItemCategory.FOOD, ItemClassification.filler, 4),
    create_new_item("Blueberries", "blueberries", EBF5ItemCategory.FOOD, ItemClassification.filler, 5),
    create_new_item("Cloudberries", "cloudberries", EBF5ItemCategory.FOOD, ItemClassification.filler, 6),
    create_new_item("Garlic", "garlic", EBF5ItemCategory.FOOD, ItemClassification.filler, 7),
    create_new_item("Banana", "banana", EBF5ItemCategory.FOOD, ItemClassification.filler, 8),
    create_new_item("Pretzel", "pretzel", EBF5ItemCategory.FOOD, ItemClassification.filler, 9),
    create_new_item("Apple", "apple", EBF5ItemCategory.FOOD, ItemClassification.filler, 10),
    create_new_item("Cupcake", "cupcake", EBF5ItemCategory.FOOD, ItemClassification.filler, 11),
    create_new_item("Beer", "beer", EBF5ItemCategory.FOOD, ItemClassification.filler, 12),
    create_new_item("Cola", "cola", EBF5ItemCategory.FOOD, ItemClassification.filler, 13),
    create_new_item("Iron Brew", "bru", EBF5ItemCategory.FOOD, ItemClassification.filler, 14),
    create_new_item("Energy Drink", "energy", EBF5ItemCategory.FOOD, ItemClassification.filler, 15),
    create_new_item("Coffee", "coffee", EBF5ItemCategory.FOOD, ItemClassification.filler, 16),
    create_new_item("Espresso", "espresso", EBF5ItemCategory.FOOD, ItemClassification.filler, 17),
    create_new_item("Chili Pepper", "chili", EBF5ItemCategory.FOOD, ItemClassification.filler, 18),
    create_new_item("Orange Juice", "oj", EBF5ItemCategory.FOOD, ItemClassification.filler, 19),
    create_new_item("Crisps", "crisps", EBF5ItemCategory.FOOD, ItemClassification.filler, 20),
    create_new_item("Chips", "chips", EBF5ItemCategory.FOOD, ItemClassification.filler, 21),
    create_new_item("Hamburger", "burger", EBF5ItemCategory.FOOD, ItemClassification.filler, 22),
    create_new_item("Pizza", "pizza", EBF5ItemCategory.FOOD, ItemClassification.filler, 23),

    # Boosters
    create_new_item("Crispy Bacon", "bacon", EBF5ItemCategory.BOOSTER, ItemClassification.filler, 0),
    create_new_item("Raw Beef", "beef", EBF5ItemCategory.BOOSTER, ItemClassification.filler, 1),
    create_new_item("Chicken Leg", "chicken", EBF5ItemCategory.BOOSTER, ItemClassification.filler, 2),
    create_new_item("Fried Egg", "egg", EBF5ItemCategory.BOOSTER, ItemClassification.filler, 3),
    create_new_item("Poptart", "poptart", EBF5ItemCategory.BOOSTER, ItemClassification.filler, 4),
    create_new_item("Donut", "donut", EBF5ItemCategory.BOOSTER, ItemClassification.filler, 5),
    create_new_item("Cake", "cake", EBF5ItemCategory.BOOSTER, ItemClassification.filler, 6),
    create_new_item("Lollipop", "lollipop", EBF5ItemCategory.BOOSTER, ItemClassification.filler, 7),
    create_new_item("Bread", "bread", EBF5ItemCategory.BOOSTER, ItemClassification.filler, 8),
    create_new_item("Potato", "potato", EBF5ItemCategory.BOOSTER, ItemClassification.filler, 9),
    create_new_item("Red Pill", "pill", EBF5ItemCategory.BOOSTER, ItemClassification.filler, 10),
    create_new_item("Mushroom", "mushroom", EBF5ItemCategory.BOOSTER, ItemClassification.filler, 11),
    create_new_item("Turnip", "turnip", EBF5ItemCategory.BOOSTER, ItemClassification.filler, 12),
    create_new_item("Grapes", "grapes", EBF5ItemCategory.BOOSTER, ItemClassification.filler, 13),
    create_new_item("Mint Leaf", "mint", EBF5ItemCategory.BOOSTER, ItemClassification.filler, 14),
    create_new_item("Hard Nut", "nut", EBF5ItemCategory.BOOSTER, ItemClassification.filler, 15),
    create_new_item("Sushi", "sushi", EBF5ItemCategory.BOOSTER, ItemClassification.filler, 16),
    create_new_item("Riceball", "riceball", EBF5ItemCategory.BOOSTER, ItemClassification.filler, 17),
    create_new_item("Yoghurt", "yoghurt", EBF5ItemCategory.BOOSTER, ItemClassification.filler, 18),
    create_new_item("Chocolate Milk", "milk", EBF5ItemCategory.BOOSTER, ItemClassification.filler, 19),

    # Key Items
    create_new_item("Scouter", "scouter", EBF5ItemCategory.KEY_ITEM, ItemClassification.filler, 0), # Starting Item
    create_new_item("Old Boots", "oldboots", EBF5ItemCategory.KEY_ITEM, ItemClassification.filler, 1), # Starting Item
    create_new_item("Magnetic Boots", "magneticboots", EBF5ItemCategory.KEY_ITEM, ItemClassification.progression, 2),
    create_new_item("Leafy Boots", "leafyboots", EBF5ItemCategory.KEY_ITEM, ItemClassification.progression, 3),
    create_new_item("Spiked Boots", "spikedboots", EBF5ItemCategory.KEY_ITEM, ItemClassification.progression, 4),
    create_new_item("Thermal Boots", "thermalboots", EBF5ItemCategory.KEY_ITEM, ItemClassification.progression, 5),
    create_new_item("Winged Boots", "wingedboots", EBF5ItemCategory.KEY_ITEM, ItemClassification.progression, 6),
    create_new_item("Rubber Boots", "rubberboots", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 7),
    create_new_item("The Hammer", "hammer", EBF5ItemCategory.KEY_ITEM, ItemClassification.progression, 8),
    create_new_item("The Big Hammer", "bighammer", EBF5ItemCategory.KEY_ITEM, ItemClassification.progression, 9),
    create_new_item("The Axe", "axe", EBF5ItemCategory.KEY_ITEM, ItemClassification.progression, 10),
    create_new_item("The Shovel", "shovel", EBF5ItemCategory.KEY_ITEM, ItemClassification.progression, 11),
    create_new_item("The Stepladder", "stepladder", EBF5ItemCategory.KEY_ITEM, ItemClassification.progression, 12),
    create_new_item("The Raft", "raft", EBF5ItemCategory.KEY_ITEM, ItemClassification.progression, 13),
    create_new_item("The Candle", "candle", EBF5ItemCategory.KEY_ITEM, ItemClassification.progression, 14),
    create_new_item("The Fishing Rod", "fishingrod", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 15),
    create_new_item("World Map", "map", EBF5ItemCategory.KEY_ITEM, ItemClassification.filler, 16), # Starting Item
    create_new_item("Red Envelope", "map2", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 17),
    create_new_item("Wooden Key", "woodenkey", EBF5ItemCategory.KEY_ITEM, ItemClassification.progression, 18, is_unique=False, max_amount=5),
    create_new_item("Coral Key", "coralkey", EBF5ItemCategory.KEY_ITEM, ItemClassification.progression, 19, is_unique=False, max_amount=6),
    create_new_item("Topaz Key", "topazkey", EBF5ItemCategory.KEY_ITEM, ItemClassification.progression, 20, is_unique=False, max_amount=4),
    create_new_item("Copper Key", "copperkey", EBF5ItemCategory.KEY_ITEM, ItemClassification.progression, 21, is_unique=False, max_amount=4),
    create_new_item("Gold Key", "goldkey", EBF5ItemCategory.KEY_ITEM, ItemClassification.progression, 22, is_unique=False, max_amount=6),
    create_new_item("Diamond Key", "diamondkey", EBF5ItemCategory.KEY_ITEM, ItemClassification.progression, 23, is_unique=False, max_amount=4),
    create_new_item("Flute", "flute", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 24),
    create_new_item("Ocarina", "ocarina", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 25),
    create_new_item("Star Ball", "starball", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 26, is_unique=False, max_amount=6),
    create_new_item("Music CD", "musicCD", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 27, is_unique=False, max_amount=6),
    create_new_item("Stick", "stick", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 28, is_unique=False, max_amount=6),
    # create_new_item("Wooden Plank", "plank", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 29, is_unique=False, max_amount=0), # NOT A CHECK, dropped by Enemy
    create_new_item("Panties", "panties", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 30, is_unique=False, max_amount=4),
    create_new_item("Stone Head", "stonehead", EBF5ItemCategory.KEY_ITEM, ItemClassification.progression, 31, is_unique=False, max_amount=6), # prog AND quest item
    create_new_item("Earthenware", "earthenware", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 32, is_unique=False, max_amount=5),
    create_new_item("Newspaper", "newspaper", EBF5ItemCategory.KEY_ITEM, ItemClassification.filler, 33),
    create_new_item("Meow Magazine", "magazine", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 34),
    create_new_item("Snail Mail", "mail", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 35),
    create_new_item("Popcorn", "popcorn", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 36, is_unique=False, max_amount=9),
    create_new_item("Golden Ticket", "keycard", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 37, is_unique=False, max_amount=12), # Golden Ticket
    # create_new_item("Green Keycard", "keycard2", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 38, is_unique=False, max_amount=0), # Green Keycard, NOT A CHECK, dropped by Enemy
    create_new_item("Empty Bottle", "emptybottle", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 39, is_unique=False, max_amount=4),
    create_new_item("Bottled Milk", "milkbottle", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 40, is_unique=False, max_amount=5),
    create_new_item("Lava Sample", "lavabottle", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 41, is_unique=False, max_amount=5),
    create_new_item("Holy Water", "waterbottle", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 42, is_unique=False, max_amount=4),
    create_new_item("Evil Essence", "darkbottle", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 43, is_unique=False, max_amount=4),
    create_new_item("Fairy Dust", "holybottle", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 44, is_unique=False, max_amount=4),
    create_new_item("Sunglasses", "sunglasses", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 45, is_unique=False, max_amount=2),
    create_new_item("Glasses", "glasses", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 46),
    create_new_item("Left Sock", "sock1", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 47, is_unique=False, max_amount=4),
    create_new_item("Right Sock", "sock2", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 48, is_unique=False, max_amount=4),
    create_new_item("Cool Headband", "coolheadband", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 49, is_unique=False, max_amount=5), # Custom SID change since this conflicted with the equip lol
    # create_new_item("Big Battery", "battery", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 50, is_unique=False, max_amount=0), # NOT A CHECK, dropped by Enemy
    create_new_item("Turd", "turd", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 51, is_unique=False, max_amount=4),
    create_new_item("Cookie", "cookie", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 52, is_unique=False, max_amount=9),
    create_new_item("Chocolate", "chocolate", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 53, is_unique=False, max_amount=5),
    create_new_item("Earth Orb", "earthorb", EBF5ItemCategory.KEY_ITEM, ItemClassification.progression, 54),
    create_new_item("Wind Orb", "windorb", EBF5ItemCategory.KEY_ITEM, ItemClassification.progression, 55),
    create_new_item("Fire Orb", "fireorb", EBF5ItemCategory.KEY_ITEM, ItemClassification.progression, 56),
    create_new_item("Water Orb", "waterorb", EBF5ItemCategory.KEY_ITEM, ItemClassification.progression, 57),
    create_new_item("Emerald of Life", "greenjewel", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 58),
    create_new_item("Sapphire of Dreams", "bluejewel", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 59),
    create_new_item("Ruby of Death", "redjewel", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 60),    
    # Seasonal items
    # create_new_item("Halloween Candy", "halloweencandy", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 61), # Seasonal, NOT A CHECK, dropped by Enemy
    # create_new_item("Candy Cane", "candycane", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 62), # Seasonal, NOT A CHECK, dropped by Enemy
    # create_new_item("Heart Chocolate", "valentine", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 63), # Seasonal, NOT A CHECK, dropped by Enemy
    # create_new_item("Easter Egg", "easteregg", EBF5ItemCategory.KEY_ITEM, ItemClassification.useful, 64), # Seasonal, NOT A CHECK, dropped by Enemy
}

def build_item_name_to_id_table():
    return {item.display_name: item.id for item in all_items}
