init python:
    import math
    def shop_pay(action, *args):
        before = inventory["gold"]
        bx, by, w, h = renpy.display.focus.focus_coordinates()
        x, y = (bx + w//2, by + h//2) if bx is not None else renpy.get_mouse_pos()
        action(*args)
        if inventory["gold"] < before:
            shop_burst(x, y)

    def shop_burst(x, y, rarity=None):
        game_fx("shop_spot" if rarity else "shop_buy")
        renpy.show_screen("shop_sparks", x=int(x), y=int(y), rarity=rarity,
                          _tag="shop_sparks_" + str(renpy.get_game_runtime()))

    def shop_initial_category(forge_vendor, morvel):
        if forge_vendor:
            rows = market_stock.get("morvel" if morvel else "forge", {}).get("rows", {})
            for key, entry in rows.items():
                if entry["left"] and item_database[key].get("rarity") in ("legendary", "epic"):
                    if morvel or (key in forge_supply_ids and market_supply(key, ("forge",))):
                        return "materials"
        return "all"

    def shop_spotlight(screen_name, stock, scroll, left, top, height, touch):
        rows = renpy.get_displayable(screen_name, "shop_rows")
        if not rows:
            return
        for rank in ("legendary", "epic"):
            for i, (key, _) in enumerate(stock):
                if item_database.get(key, {}).get("rarity") != rank or i >= len(rows.offsets):
                    continue
                # Descriptions and affixes make every row a different height.
                y = rows.offsets[i][1]
                end = rows.offsets[i+1][1] - 14 if i+1 < len(rows.offsets) else scroll.range + height
                center = (y + end) // 2
                scroll.change(max(0, min(scroll.range, center - height // 2)))
                shop_burst(left + 18 + (78 if touch else 62), top + center - scroll.value, rank)
                return

transform shop_flash:
    alpha .78
    linear .35 alpha 0.0

transform shop_flick:
    subpixel True
    linear .035 xoffset -6 zoom .89
    ease .065 xoffset 5 zoom 1.16
    ease .06 xoffset -3 zoom .98
    ease .09 xoffset 0 zoom 1.
    linear .18 alpha 0.0

transform shop_particle(dx, dy, delay):
    subpixel True
    alpha 0.0
    pause delay
    alpha 1.0
    parallel:
        easeout .48 xoffset dx
    parallel:
        easeout .23 yoffset (dy - 40)
        easein .25 yoffset (dy + 42)
    parallel:
        linear .48 rotate 145
    parallel:
        pause .16
        linear .32 alpha 0.0 zoom .22

screen shop_sparks(x, y, rarity):
    zorder 186
    timer .74 action Hide()
    $ tint = "#ca78ff" if rarity == "epic" else "#ffbd39"
    $ radius = 156 if rarity else 104
    add Transform("images/ui/treasure/glow.svg", xysize=(radius*2, radius*2), matrixcolor=TintMatrix(tint)) anchor (.5,.5) pos (x,y) at shop_flash
    if not rarity:
        add "images/ui/treasure/coin.svg" xysize (56,56) anchor (.5,.5) pos (x,y) at shop_flick
    for i in range(24 if rarity else 16):
        $ angle = i * 2.4
        $ distance = radius * (.65 + (i % 5) * .13)
        $ size = 15 + i % 4 * 6
        $ sprite = "coin" if not rarity and i % 5 == 0 else "star"
        add Transform("images/ui/treasure/" + sprite + ".svg", xysize=(size,size), matrixcolor=TintMatrix(tint if i%2 else "#ffffff")) anchor (.5,.5) pos (x,y) at shop_particle(int(math.cos(angle)*distance), int(math.sin(angle)*distance)-35, .018*(i%6))
