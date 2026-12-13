define combat_icon_dir = "images/ui/combat/"
define combat_hold_duration = 0.45
define combat_nyra_xcenter = 655
define combat_enemy_xcenter = 1870
define combat_number_enemy_y = {"slime": 1000, "beetle": 940}
define combat_enemy_head_y = {
    "slime": 0.17, "beetle": 0.10, "cave_bat": 0.28, "stone_guardian": 0.12, "cave_mimic": 0.34,
}

default combat_number_serial = 0

init python:
    def dungeon_show_combat_number(amount, enemy_id=None):
        global combat_number_serial
        if not amount:
            return
        combat_number_serial += 1
        tag = "combat_number_{}".format(combat_number_serial)
        if enemy_id is None:
            x = combat_nyra_xcenter + (52 if amount > 0 else -52)
            y = 785
        else:
            x = combat_enemy_xcenter
            y = combat_number_enemy_y.get(enemy_id, 800)
        renpy.show_screen("dungeon_combat_number", amount, x, y, tag, _tag=tag, _layer="master", _zorder=100)

    def dungeon_inspect_enemy(monster_id):
        bounds = renpy.get_image_bounds(dungeon_enemy_sprite_tag(monster_id))
        if bounds is not None:
            renpy.hide_screen("dungeon_enemy_hp_labels", layer="master")
            renpy.show_screen("dungeon_enemy_hp_labels", monster_id, bounds, _layer="master", _zorder=105)

screen dungeon_enemy_hp_labels(monster_id, bounds):
    $ x, y, width, height = bounds
    $ arm_max_hp = combat_enemy.get("arm_hp", dungeon_enemies[monster_id].get("arm_hp", 0))
    text "{}/{}".format(combat_hp, combat_enemy["hp"]):
        id "combat_inspect_hp"
        style "combat_inspect_text"
        xcenter int(x + width * 0.5)
        ypos int(y + height * combat_enemy_head_y.get(monster_id, 0.05) - 10)
        yanchor 1.0
    if arm_max_hp:
        text "{}/{}".format(combat_arm_hp, arm_max_hp):
            id "combat_inspect_arm"
            style "combat_inspect_text"
            xcenter int(x + width * 0.84)
            ypos int(y + height * 0.43)
            yanchor 1.0
    timer 1.0 action Hide("dungeon_enemy_hp_labels", _layer="master")

style combat_inspect_text is default:
    font gui.interface_text_font
    size 48
    bold True
    color "#FFE38E"
    outlines [(1, "#000000", 0, 0)]

transform combat_number_rise(direction=-1):
    alpha 1.0
    yoffset 0
    easeout 0.12 yoffset (28 * direction)
    linear 0.53 yoffset (164 * direction) alpha 0.0

screen dungeon_combat_number(amount, x, y, tag):
    text "{:+d}".format(amount):
        id "combat_number_text"
        xcenter x
        ycenter y
        size 78
        font gui.interface_text_font
        bold True
        color ("#62F591" if amount > 0 else "#FF4B55")
        outlines [(1, "#000000", 0, 0)]
        at combat_number_rise
    timer 0.65 action Hide(tag, _layer="master")

init python:
    from time import monotonic as combat_input_time
    import renpy.pygame as combat_input_events

    class CombatPointerInput(renpy.Displayable):
        def __init__(self, state, buttons, left, top, size, spacing, touch):
            super(CombatPointerInput, self).__init__()
            self.state = state
            self.buttons = buttons
            self.left = left
            self.top = top
            self.size = size
            self.spacing = spacing
            self.touch = touch

        def render(self, width, height, st, at):
            return renpy.Render(width, height)

        def button_at(self, x, y):
            if not self.top <= y < self.top + self.size or x < self.left:
                return None
            index, offset = divmod(int(x - self.left), self.size + self.spacing)
            if index < len(self.buttons) and offset < self.size:
                return index
            return None

        def show_tip(self, index):
            if self.state["tip"] != index:
                self.state["tip"] = index
                renpy.restart_interaction()

        def event(self, ev, x, y, st):
            events = combat_input_events
            down = ev.type == events.MOUSEBUTTONDOWN and ev.button == 1
            up = ev.type == events.MOUSEBUTTONUP and ev.button == 1
            motion = ev.type == events.MOUSEMOTION
            index = self.button_at(x, y) if down or up or motion else None
            if not self.touch:
                # Enabled buttons use Ren'Py focus. Insensitive buttons need
                # a passive hover target so they can explain why they are locked.
                if motion:
                    self.show_tip(index if index is not None and not self.buttons[index][1] else None)
                elif ev.type == events.ACTIVEEVENT and (ev.state & 1) and not ev.gain:
                    self.show_tip(None)
                return None

            if down:
                if index is None and self.state["tip"] is None:
                    return None
                deadline = combat_input_time() + combat_hold_duration
                self.state["press"] = (index, deadline)
                if index != self.state["tip"]:
                    self.show_tip(None)
                if index is not None:
                    renpy.timeout(combat_hold_duration)
                raise renpy.IgnoreEvent()

            if self.state["press"] is None:
                return None

            pressed, deadline = self.state["press"]
            if pressed is not None and (up or motion) and index != pressed:
                # Leaving the original button cancels this whole gesture.
                pressed = None
                self.state["press"] = (None, None)
                self.show_tip(None)

            if pressed is not None and deadline is not None:
                remaining = deadline - combat_input_time()
                if remaining <= 0:
                    self.state["press"] = (pressed, None)
                    self.show_tip(pressed)
                    deadline = None
                elif not up:
                    renpy.timeout(remaining)

            if up:
                self.state["press"] = None
                if pressed is not None and deadline is not None:
                    self.show_tip(None)
                    button_id, enabled = self.buttons[pressed]
                    if enabled:
                        return button_id
                raise renpy.IgnoreEvent()
            if motion:
                raise renpy.IgnoreEvent()
            return None


screen dungeon_battle_controls(monster_id, feedback, mode="main"):
    default pointer_state = {"press": None, "tip": None}
    $ touch = renpy.variant("touch")
    $ size = 244 if touch else 184
    $ spacing = 20 if touch else 16
    $ top = config.screen_height - size - (140 if touch else 108)
    $ enough_mana = player["mp"] >= training_spell_cost
    $ enemy_tag = dungeon_enemy_sprite_tag(monster_id)
    $ enemy_bounds = renpy.get_image_bounds(enemy_tag)
    if enemy_bounds:
        $ enemy_x, enemy_y, enemy_width, enemy_height = map(int, enemy_bounds)
        $ enemy_sprite = " ".join((enemy_tag,) + (renpy.get_attributes(enemy_tag) or ()))
        button:
            id "combat_inspect_enemy"
            xpos enemy_x
            ypos enemy_y
            xysize (enemy_width, enemy_height)
            padding (0, 0)
            background None
            hover_background None
            focus_mask Transform(enemy_sprite, xysize=(enemy_width, enemy_height), fit="fill")
            alt _("Показать здоровье противника")
            action Function(dungeon_inspect_enemy, monster_id)

    if mode == "target":
        $ buttons = [
            ("body", _("Корпус"), _("Нанести урон по здоровью противника."), combat_icon_dir + "body.png", None, True, None),
            ("back", _("Назад"), _("Вернуться к действиям без расхода хода."), None, travel_arrows["exit"], True, None),
        ]
        if combat_arm_hp:
            $ part_icon = combat_icon_dir + ("leg.png" if combat_enemy.get("part") == "leg" else "arm.png")
            $ buttons.insert(1, ("arm", dungeon_part_name(combat_enemy), _("Сломанная часть тела лишает противника тяжёлого удара."), part_icon, None, True, None))
    elif mode == "attack":
        $ buttons = [
            ("quick", _("Быстрая"), _("Меньше урона, выше точность. Скорость и уклонение усиливают удар, следующий ход наступит раньше."), None, None, True, None),
            ("normal", _("Обычная"), _("Надёжный удар. Урон зависит от атаки Найры."), combat_icon_dir + "attack.png", None, True, None),
            ("heavy", _("Тяжёлая"), _("Высокий урон от атаки и выносливости. Ниже точность, следующий ход наступит позже."), None, None, True, None),
        ]
    elif mode == "magic":
        $ can_heal = player["mp"] >= combat_heal_cost and player["hp"] < player["max_hp"]
        $ buttons = [
            ("spell", _("Тьма"), _("Тёмная магия. Урон зависит от магической атаки. Цена: [training_spell_cost] MP."), "dark", None, enough_mana, _("Мало маны")),
            ("heal", _("Исцелить"), _("Восстановить здоровье с учётом магической атаки. Цена: [combat_heal_cost] MP."), "images/ui/hud/hud_hp_icon.png", None, can_heal, _("Мало маны") if player["mp"] < combat_heal_cost else _("Полное HP")),
            ("fire", _("Огонь"), _("Огненная магия пока недоступна."), None, None, False, _("Закрыто")),
            ("ice", _("Лёд"), _("Ледяная магия пока недоступна."), None, None, False, _("Закрыто")),
            ("lightning", _("Молния"), _("Электрическая магия пока недоступна."), None, None, False, _("Закрыто")),
        ]
    elif mode == "abilities":
        $ buttons = []
        for talent_id, title in talent_categories[1]["options"]:
            $ available = player_talent("physical") == talent_id and not combat_used_ability
            $ reason = _("Уже применён") if player_talent("physical") == talent_id else _("Не выбран")
            $ buttons.append(("talent" if available else talent_id, title, talent_descriptions[talent_id], None, None, available, reason))
    else:
        $ buttons = [
            ("attack", _("Атака"), _("Выбрать физическую атаку."), combat_icon_dir + "attack.png", None, True, None),
            ("magic", _("Магия"), _("Открыть список заклинаний."), "images/ui/hud/hud_mp_icon.png", None, True, None),
            ("guard", _("Защита{#combat}"), _("Блок снижает урон следующего удара. Эффект зависит от защиты и выносливости."), combat_icon_dir + "guard.png", None, True, None),
            ("evade", _("Уворот"), _("Повысить шанс уклониться от следующего удара."), None, None, True, None),
            ("abilities", _("Навыки"), _("Выбранные при создании боевые способности."), None, None, True, None),
            ("retreat", _("Уйти"), _("Выйти из боя с добычей."), None, travel_arrows["exit"], True, None),
        ]
    if mode in ("attack", "magic", "abilities"):
        $ buttons.append(("back", _("Назад"), _("Вернуться к действиям без расхода хода."), None, travel_arrows["exit"], True, None))

    $ left = (config.screen_width - (len(buttons) * size + (len(buttons) - 1) * spacing)) // 2
    $ hovered = None if touch else GetTooltip("dungeon_battle_controls")
    $ tip = hovered if hovered is not None else pointer_state["tip"]
    $ messages = []
    if hud_collapsed:
        $ combat_enemy_name = combat_enemy["name"]
        $ messages.append(renpy.translate_string(_("[combat_enemy_name!t] · [combat_hp] HP. У Найры [player['hp']] HP и [player['mp']] MP.")))
    if combat_charging:
        $ warning = _("Страж готовит тяжёлый удар!") if monster_id == "stone_guardian" else _("Противник готовит тяжёлый удар!")
        $ messages.append(renpy.translate_string(warning))
    if feedback:
        $ messages.append(" ".join(renpy.translate_string(line) for line in feedback))
    if combat_player_effects:
        $ messages.append(" · ".join("{} ×{}".format(renpy.translate_string(dungeon_effect_specs[effect][0]), turns) for effect, turns in combat_player_effects.items()))

    if messages:
        frame:
            id ("combat_warning" if combat_charging else "combat_feedback")
            xalign 0.5
            ypos (top - 122)
            yanchor 1.0
            xmaximum 1120
            padding (24, 12)
            background Solid("#211229F2")
            text "\n".join(messages):
                size (38 if touch else 33)
                color ("#FFD891" if combat_charging else "#FFF1C1")
                text_align 0.5
                xalign 0.5

    if mode == "target":
        text _("Выбери цель."):
            xalign 0.5
            ypos (top + size + 8)
            size (36 if touch else 30)
            color "#FFF1C1"
            outlines [(2, "#211229", 0, 0)]

    for index, (button_id, title, description, icon, arrow, enabled, unavailable) in enumerate(buttons):
        $ icon_ready = icon and renpy.loadable(icon)
        button:
            id ("combat_" + button_id)
            style "inventory_action_button"
            padding (12, 8)
            xpos (left + index * (size + spacing))
            ypos top
            xysize (size, size)
            alt renpy.translate_string(title)
            sensitive enabled
            tooltip (index if not touch else None)
            action Return(button_id)

            vbox:
                align (0.5, 0.5)
                spacing 4
                if icon == "dark" and enabled:
                    text "●" size (80 if touch else 60) color "#050407" outlines [(3, "#D1A4ED", 0, 0)] xalign 0.5
                elif icon_ready and enabled:
                    add Transform(icon, xysize=(size // 3, size // 3), fit="contain") xalign 0.5
                elif arrow:
                    text arrow size (52 if touch else 38) color "#FFD891" xalign 0.5
                elif not enabled:
                    add Transform("images/ui/hud/ui_lock.png", xysize=(size // 6, size // 6), fit="contain") xalign 0.5

                add Transform(
                    Text(title, size=(46 if touch else 31), color=("#FFF1C1" if enabled else "#DBCDDF"), layout="nobreak"),
                    xysize=(size - 24, 58 if touch else 40), fit="scale-down",
                ):
                    xalign 0.5
                if not enabled:
                    text unavailable size (34 if touch else 22) color "#DBCDDF" xalign 0.5

    if tip is not None and 0 <= tip < len(buttons):
        frame:
            id "combat_tooltip"
            xcenter (left + tip * (size + spacing) + size // 2)
            ypos (top - 12)
            yanchor 1.0
            xmaximum 610
            padding (20, 12)
            background Solid("#211229FA")
            text buttons[tip][2]:
                size (35 if touch else 30)
                color "#FFF1C1"
                text_align 0.5
                xalign 0.5

    add CombatPointerInput(pointer_state, [(button[0], button[5]) for button in buttons], left, top, size, spacing, touch)
