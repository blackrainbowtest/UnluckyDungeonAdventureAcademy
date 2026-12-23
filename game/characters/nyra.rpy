define -10 nyra_name = _("Найра")

define nyra = Character("player['name']", dynamic=True, show_is_nyra=True)

define nyra_sprite_folder = "images/characters/nyra/sprites/"

# Доступные аватары Nyra.
define nyra_avatars = {
    "nyra_01": "images/characters/nyra/avatars/nyra_01.webp",
    "nyra_02": "images/characters/nyra/avatars/nyra_02.webp",
    "nyra_03": "images/characters/nyra/avatars/nyra_03.webp"
}

# Каталог персонажей.
define game_characters = {
    "nyra": {
        "name": nyra_name,
        "avatars": list(nyra_avatars),
        "sprite_folder": nyra_sprite_folder
    }
}

define nyra_sprites = {
    "confused": nyra_sprite_folder + "Basic/nyra_confused.webp",
    "curious": nyra_sprite_folder + "Basic/nyra_curious.webp",
    "explaining": nyra_sprite_folder + "Basic/nyra_explaining.webp",
    "listening": nyra_sprite_folder + "Basic/nyra_listening.webp",
    "neutral": nyra_sprite_folder + "Basic/nyra_neutral.webp",
    "serious": nyra_sprite_folder + "Basic/nyra_serious.webp",
    "smile": nyra_sprite_folder + "Basic/nyra_smile.webp",
    "talking": nyra_sprite_folder + "Basic/nyra_talking.webp",
    "thinking": nyra_sprite_folder + "Basic/nyra_thinking.webp",
    "waiting": nyra_sprite_folder + "Basic/nyra_waiting.webp",
    "awkward": nyra_sprite_folder + "Comedy/nyra_awkward.webp",
    "bored": nyra_sprite_folder + "Comedy/nyra_bored.webp",
    "deadpan": nyra_sprite_folder + "Comedy/nyra_deadpan.webp",
    "exhausted": nyra_sprite_folder + "Comedy/nyra_exhausted.webp",
    "facepalm": nyra_sprite_folder + "Comedy/nyra_facepalm.webp",
    "innocent": nyra_sprite_folder + "Comedy/nyra_innocent.webp",
    "nervous": nyra_sprite_folder + "Comedy/nyra_nervous.webp",
    "pouting": nyra_sprite_folder + "Comedy/nyra_pouting.webp",
    "shocked": nyra_sprite_folder + "Comedy/nyra_shocked.webp",
    "smug": nyra_sprite_folder + "Comedy/nyra_smug.webp",
    "surprised": nyra_sprite_folder + "Comedy/nyra_surprised.webp",
    "teasing": nyra_sprite_folder + "Comedy/nyra_teasing.webp",
    "angry": nyra_sprite_folder + "Negative/nyra_angry.webp",
    "annoyed": nyra_sprite_folder + "Negative/nyra_annoyed.webp",
    "crying": nyra_sprite_folder + "Negative/nyra_crying.webp",
    "disappointed": nyra_sprite_folder + "Negative/nyra_disappointed.webp",
    "disgusted": nyra_sprite_folder + "Negative/nyra_disgusted.webp",
    "furious": nyra_sprite_folder + "Negative/nyra_furious.webp",
    "guilty": nyra_sprite_folder + "Negative/nyra_guilty.webp",
    "sad": nyra_sprite_folder + "Negative/nyra_sad.webp",
    "scared": nyra_sprite_folder + "Negative/nyra_scared.webp",
    "suspicious": nyra_sprite_folder + "Negative/nyra_suspicious.webp",
    "terrified": nyra_sprite_folder + "Negative/nyra_terrified.webp",
    "worried": nyra_sprite_folder + "Negative/nyra_worried.webp",
    "confident": nyra_sprite_folder + "Positive/nyra_confident.webp",
    "excited": nyra_sprite_folder + "Positive/nyra_excited.webp",
    "grateful": nyra_sprite_folder + "Positive/nyra_grateful.webp",
    "happy": nyra_sprite_folder + "Positive/nyra_happy.webp",
    "laughing": nyra_sprite_folder + "Positive/nyra_laughing.webp",
    "proud": nyra_sprite_folder + "Positive/nyra_proud.webp",
    "relieved": nyra_sprite_folder + "Positive/nyra_relieved.webp",
    "victory": nyra_sprite_folder + "Positive/nyra_victory.webp",
    "affectionate": nyra_sprite_folder + "Romantic/nyra_affectionate.webp",
    "blushing": nyra_sprite_folder + "Romantic/nyra_blushing.webp",
    "embarrassed": nyra_sprite_folder + "Romantic/nyra_embarrassed.webp",
    "flirty": nyra_sprite_folder + "Romantic/nyra_flirty.webp",
    "jealous": nyra_sprite_folder + "Romantic/nyra_jealous.webp",
    "loving": nyra_sprite_folder + "Romantic/nyra_loving.webp",
    "shy": nyra_sprite_folder + "Romantic/nyra_shy.webp",
    "winking": nyra_sprite_folder + "Romantic/nyra_winking.webp",
    "arms_crossed": nyra_sprite_folder + "Special/nyra_arms_crossed.webp",
    "charmed": nyra_sprite_folder + "Special/nyra_charmed.webp",
    "flustered": nyra_sprite_folder + "Special/nyra_flustered.webp",
    "hands_on_hips": nyra_sprite_folder + "Special/nyra_hands_on_hips.webp",
    "holding_map": nyra_sprite_folder + "Special/nyra_holding_map.webp",
    "hungry": nyra_sprite_folder + "Special/nyra_hungry.webp",
    "looking_down": nyra_sprite_folder + "Special/nyra_looking_down.webp",
    "looking_left": nyra_sprite_folder + "Special/nyra_looking_left.webp",
    "looking_right": nyra_sprite_folder + "Special/nyra_looking_right.webp",
    "looking_up": nyra_sprite_folder + "Special/nyra_looking_up.webp",
    "love_potion": nyra_sprite_folder + "Special/nyra_love_potion.webp",
    "pointing": nyra_sprite_folder + "Special/nyra_pointing.webp",
    "reading": nyra_sprite_folder + "Special/nyra_reading.webp",
    "ready": nyra_sprite_folder + "Special/nyra_ready.webp",
    "shrug": nyra_sprite_folder + "Special/nyra_shrug.webp",
    "sneaking": nyra_sprite_folder + "Special/nyra_sneaking.webp",
    "stop": nyra_sprite_folder + "Special/nyra_stop.webp",
    "trapped": nyra_sprite_folder + "Special/nyra_trapped.webp",
    "waving": nyra_sprite_folder + "Special/nyra_waving.webp",
    "yawning": nyra_sprite_folder + "Special/nyra_yawning.webp",
}

# Обычные изображения и масштабированные спрайты сюжетных сцен.
init 1 python hide:
    files = renpy.list_files()
    for emotion, path in nyra_sprites.items():
        renpy.image(("nyra", emotion), path)
        renpy.image(("day01_nyra_sprite", emotion), day01_sprite("nyra", emotion, nyra_name, files))

define nyra_equipment_portrait = nyra_sprite_folder + "Special/nyra_equipment.webp"
define nyra_hungry_portrait = nyra_sprites["hungry"]

image dungeon_nyra = day01_sprite("nyra", "combat", nyra_name, renpy.list_files(), mirror=False)
image starter_cave_nyra = day01_sprite("nyra", "holding_map", nyra_name, renpy.list_files())
define starter_cave_nyra_trap_art = nyra_sprites["trapped"]
image starter_cave_nyra trapped = (
    day01_sprite("nyra", "trapped", nyra_name, (starter_cave_nyra_trap_art,))
    if renpy.loadable(starter_cave_nyra_trap_art) else "day01_nyra_sprite shocked"
)
define starter_cave_nyra_potion_trap_art = nyra_sprites["love_potion"]
image starter_cave_nyra potion_trap = (
    day01_sprite("nyra", "love_potion", nyra_name, (starter_cave_nyra_potion_trap_art,))
    if renpy.loadable(starter_cave_nyra_potion_trap_art) else "day01_nyra_sprite shocked"
)
image starter_cave_nyra startled = "day01_nyra_sprite shocked"
