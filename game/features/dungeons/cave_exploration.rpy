init 2 python:
    import time as cave_clock

    # Отдельные ключи позволяют забирать остатки из каждого тайника независимо.
    for _vault in range(4):
        for _source in ("common_chest","health_stash","mana_stash","coin_purse"):
            _entry = dict(starter_cave_findings[_source],art_name=_source,chance=0)
            _entry.pop("lock",None)
            starter_cave_findings["vault%d_%s"%(_vault,_source)] = _entry

    starter_cave_findings["passage_chest"] = dict(starter_cave_findings["common_chest"],art_name="common_chest",chance=25)
    starter_cave_findings["passage_chest"].pop("lock",None)
    for _hall in ("guardian_hall","basalt_hall"):
        for _source in ("common_chest","health_stash","mana_stash","coin_purse"):
            _entry = dict(starter_cave_findings[_source],art_name=_source,chance=0)
            _entry.pop("lock",None)
            starter_cave_findings[_hall+"_"+_source] = _entry

    def cave_reveal_bonus(room_id):
        room = starter_cave_current_rooms()[room_id]
        if "rooms" not in starter_cave_state or not room.get("boss") or "extras" in room or starter_cave_room_enemy(room_id):
            return
        sources = [renpy.random.choice(("coin_purse","health_stash","mana_stash"))]
        if gear_roll(35):
            sources.append("common_chest")
        room["extras"] = [room_id+"_"+k for k in sources]
        for key in room["extras"]:
            starter_cave_state["findings"][key] = "found"

    def cave_check_ambush(dest):
        state = starter_cave_state
        room = starter_cave_current_rooms()[dest]
        if (dest=="entrance" or room.get("boss") or room.get("vault") or starter_cave_room_enemy(dest)
                or state.get("sneak",{}).get(dest) or state.get("ambush")):
            return
        seen = state.setdefault("ambush_rooms",[])
        if len(seen)<2 and dest not in seen and gear_roll(8):
            seen.append(dest)
            state["ambush"] = renpy.random.choice(("cave_rat","cave_bat","beetle"))

    def cave_door_locked(dest):
        room = starter_cave_current_rooms()[dest]
        return ((room.get("vault") or room.get("locked_door")) and
                lockpicking_is_locked(starter_cave_state["locks"],dest))

    def cave_roll_door(room, difficulty, mandatory=False):
        base = 6 + 4 * difficulty
        maximum = renpy.random.randint(base, base * (2 if mandatory else 4))
        room["door_hp"] = maximum
        room["door_atk"] = 1 if mandatory else (maximum + 3) // 4

    def cave_door_requirement(dest):
        return starter_cave_current_rooms()[dest].get("door_atk", 1)

    def cave_door_hp(dest):
        maximum = starter_cave_current_rooms()[dest].get("door_hp", 6 + 4 * starter_cave_difficulty())
        return max(0, maximum - starter_cave_state.get("door_damage", {}).get(dest, 0)), maximum

    def cave_door_recoil(damage, remaining):
        return (damage + 1) // 2 if damage < remaining else 0

    def cave_force_door(dest):
        state = starter_cave_state
        here = state["room"]
        if (dest not in starter_cave_current_rooms()[here]["links"].values()
                or starter_cave_room_enemy(here) or not cave_door_locked(dest)):
            return False
        strength = max(1, player_stat_value("atk"))
        if strength < cave_door_requirement(dest):
            return False
        recoil = cave_door_recoil(strength, cave_door_hp(dest)[0])
        damage = state.setdefault("door_damage",{})
        damage[dest] = damage.get(dest,0) + strength
        if recoil:
            change_player_hp(-recoil)
            event_fx("door_hit")
            return False
        event_fx("door_break")
        lockpicking_unlock(state["locks"],dest)
        return True

    def cave_search_door():
        state = starter_cave_state
        here = state["room"]
        rooms = state.get("rooms")
        if not rooms or here in state.setdefault("door_checks",[]) or rooms[here].get("boss") or rooms[here].get("vault"):
            return False
        state["door_checks"].append(here)
        index = sum(1 for r in rooms.values() if r.get("vault"))
        if index>=4 or not gear_roll(12):
            return False
        x,y = rooms[here]["map_pos"]
        if rooms[here].get("treasure"):
            return False
        if "depth" in rooms[here] and rooms[here]["depth"] >= rooms["guardian_hall"]["depth"]:
            return False
        sides = [("left",-150,0),("right",150,0),("forward",0,-150),("back",0,150)]
        renpy.random.shuffle(sides)
        for direction,dx,dy in sides:
            if direction in rooms[here]["links"] or any(abs(r["map_pos"][0]-x-dx)<120 and abs(r["map_pos"][1]-y-dy)<120 for r in rooms.values()):
                continue
            if any(abs(r["map_pos"][0]-x-dx)+abs(r["map_pos"][1]-y-dy)<=150
                   for k,r in rooms.items() if k!=here):
                continue
            key = "vault%d"%index
            extras = ["health_stash","mana_stash","coin_purse"]
            renpy.random.shuffle(extras)
            finds = [key+"_"+k for k in ["common_chest"]+extras[:renpy.random.randint(1,3)]]
            rooms[key] = dict(name=_("Потайная кладовая"),vault=finds,links={starter_cave_opposite[direction]:here},
                map_pos=(x+dx,y+dy),color="#261b32",background="images/locations/dungeons/plain_forward.webp")
            cave_roll_door(rooms[key], starter_cave_difficulty())
            rooms[here]["links"][direction] = key
            for finding in finds:
                state["findings"][finding] = "found"
            return True
        return False

    def cave_path(dest):
        rooms = starter_cave_current_rooms()
        start = starter_cave_state["room"]
        queue = [(start,[])]
        seen = {start}
        for room,path in queue:
            if room==dest:
                return path
            if starter_cave_room_enemy(room):
                continue
            for direction,key in rooms[room]["links"].items():
                if key not in seen and starter_cave_can_move(room,direction):
                    seen.add(key)
                    queue.append((key,path+[key]))
        return None

    def cave_double_tap(dest):
        now = cave_clock.monotonic()
        last,stamp = renpy.get_screen_variable("last_tap",screen="dungeon_floor_plan")
        if last==dest and 0<=now-stamp<=.45:
            renpy.set_screen_variable("last_tap",(None,0),screen="dungeon_floor_plan")
            renpy.hide_screen("dungeon_floor_plan")
            return ("route",dest)
        renpy.set_screen_variable("last_tap",(dest,now),screen="dungeon_floor_plan")

    def cave_route(dest):
        path = cave_path(dest)
        if path is None:
            renpy.notify(_("Путь преграждает противник или закрытая дверь."))
            return
        for room in path:
            starter_cave_move(room)
            if starter_cave_state["room"]!=room or starter_cave_room_enemy(room) or starter_cave_state.get("ambush"):
                break

    def cave_empty_art(finding_id):
        finding = starter_cave_findings[finding_id]
        key = finding.get("art_name",finding_id)
        folder = "images/ui/dungeon_findings/"
        if finding.get("tool"):
            return folder+"ore_vein_empty.svg"
        empty = folder+("niche" if finding.get("map_icon")=="potion.webp" else key)+"_empty.webp"
        if renpy.loadable(empty):
            return empty
        return Transform(game_art(folder+key+".webp"),matrixcolor=SaturationMatrix(0.),alpha=.5)

    def cave_mine_hit(critical):
        game_fx("mine")
        hits = renpy.get_screen_variable("hits")+1
        score = renpy.get_screen_variable("score")+int(critical)
        if hits==3:
            return score
        renpy.set_screen_variable("hits",hits)
        renpy.set_screen_variable("score",score)

screen cave_mine(finding, spots):
    on "show" action SetField(config, "skipping", None)
    key "skip" action NullAction()
    key "toggle_skip" action NullAction()
    key "fast_skip" action NullAction()
    modal True
    zorder 180
    default hits = 0
    default score = 0
    key "game_menu" action NullAction()
    add Solid("#10091ee6")
    vbox:
        align (.5,.5)
        spacing 24
        text (renpy.translate_string(_("Добыча руды   ·   %d / 3"))%hits) xalign .5 size 52 color "#ffe6b0"
        bar value StaticValue(score,3) xsize 780 ysize 24 xalign .5 left_bar Solid("#ffce58") right_bar Solid("#453254")
        text (renpy.translate_string(_("Точность  %d%%   ·   +%d руды"))%(round(score*100/3),score)) xalign .5 size 35
        fixed:
            xysize (780,690)
            imagebutton:
                id "vein_hit"
                idle Transform(game_art("images/ui/dungeon_findings/"+finding+".webp"),xysize=(780,690),fit="contain")
                action Function(cave_mine_hit,False)
            button:
                id "vein_critical"
                pos spots[hits]
                anchor (.5,.5)
                xysize (136,136)
                padding (0,0)
                background ForgeCircle(136,"#ffc13a9c")
                action Function(cave_mine_hit,True)
                add Transform("images/items/small/pickaxe.webp",xysize=(104,104),fit="contain") align (.5,.5)
        text "Бей по золотой метке, чтобы получить больше руды." size 32 xalign .5

transform cave_drop(x,y,delay):
    anchor (.5,.5)
    pos (1280,440)
    alpha 0.
    pause delay
    alpha 1.
    parallel:
        easeout .36 xpos x
    parallel:
        easeout .12 ypos 352
        easein .24 ypos (y+28)
        easeout .1 ypos (y-42)
        easein .1 ypos y

screen cave_finds(items):
    modal True
    zorder 205
    add Solid("#10091ea6")
    for i,(key,n,x,y,size) in enumerate(prize_layout(items)):
        fixed:
            xysize (size,size)
            at cave_drop(x,y,i*.04)
            add Transform(prize_icon(key),xysize=(size-26,size-26),fit="contain") align (.5,.5)
            text ("×%d"%n) align (1.,1.) size 38 outlines [(3,"#150c20",0,0)]
    timer (.82+.04*len(items)) action Return(True)
