init python:
    def starter_cave_room_background(room_id, room):
        if starter_cave_room_finding(room_id) in ("ore_vein", "tin_vein"):
            return "images/locations/starter_cave_ore_corridor.webp"
        return room["background"]

    def starter_cave_background_variants(background, files):
        stem, extension = background.rsplit(".", 1)
        suffixes = {suffix for group in location_period_suffixes.values() for suffix in group if suffix}
        period = "(?:" + "|".join(sorted(suffixes)) + ")?"
        formats = r"(?:png|webp)" if extension in ("png", "webp") else re.escape(extension)
        pattern = re.compile(re.escape(stem) + r"(_[0-9]+)?" + period + r"\." + formats)
        matches = {match.group(1) or "" for filename in files
                   for match in (pattern.fullmatch(filename),) if match}
        return tuple(stem + suffix + "." + extension for suffix in sorted(matches))

    def starter_cave_choose_background(choices, previous, period):
        alternatives = tuple(choice for choice in choices if location_background_file(choice, period) != previous)
        candidates = alternatives or choices
        return renpy.random.choice(candidates) if len(candidates) > 1 else candidates[0]

    def starter_cave_roll_room_background(room_id, previous=None):
        room = starter_cave_current_rooms()[room_id]
        background = starter_cave_room_background(room_id, room)
        choices = starter_cave_background_variants(background, renpy.list_files()) or (background,)
        period = game_calendar["time_of_day"]
        chosen = starter_cave_choose_background(choices, previous, period)
        starter_cave_state.setdefault("backgrounds", {})[room_id] = chosen
        return chosen

    def starter_cave_background_path(room_id):
        room = starter_cave_current_rooms()[room_id]
        background = starter_cave_room_background(room_id, room)
        chosen = starter_cave_state.get("backgrounds", {}).get(room_id)
        if chosen is None:
            chosen = starter_cave_roll_room_background(room_id)
        period = game_calendar["time_of_day"]
        return location_background_file(chosen, period) or location_background_file(background, period)

    def starter_cave_backdrop(room_id):
        room = starter_cave_current_rooms()[room_id]
        path = starter_cave_background_path(room_id)
        return Transform(path, xysize=(config.screen_width, config.screen_height)) if path else Solid(room["color"])
