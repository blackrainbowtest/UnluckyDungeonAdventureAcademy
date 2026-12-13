define academy_instructor = Character(_("Инструктор"), image="instructor")
define academy_merchant = Character(_("Торговец"), image="merchant")

# Keep the former introductory entry point for saves and rollback.
label academy_first_classes:
label academy_daily_lesson:
    $ orientation_slot = academy_classroom_lesson("orientation")
    if not orientation_slot:
        jump academy_location

    $ classroom = location_database["academy_classroom"]
    scene expression location_backdrop(classroom["background"], classroom["name"], fallback=classroom["fallback_background"])
    show day01_nyra_sprite thinking at nyra_courtyard_position
    window auto
    if academy_orientation_completed:
        academy_instructor "Снова карта учебной пещеры. Найдите себя по белой метке у развилки и проложите путь к выходу."
        "Найра сверила повороты на карте с отметками и начертила обратный маршрут."
    else:
        academy_instructor "На карте подземелья белые кружки с номерами обозначают метки на стенах. По ним можно понять, где вы находитесь."
        academy_instructor "Представь, что стоишь у развилки. Рядом белая метка, а на карте таких развилок две. Как понять, какая из них твоя?"
        menu:
            "Сверить номер метки и число проходов с картой.":
                academy_instructor "Верно."
            "Выбрать развилку, которая на карте ближе к выходу.":
                academy_instructor "Близость к выходу сама по себе не подскажет, где ты стоишь."
        academy_instructor "Сверь номер метки и число проходов со схемой. Когда найдёшь свою развилку, отметь от неё повороты до выхода."
        nyra "Сначала найду себя на карте. Потом буду искать дорогу."

    if "training_grounds" not in world_state["unlocked_locations"]:
        academy_instructor "В пещерах водятся слизни. Запишите их основные характеристики. Ледяная магия наносит им вдвое больше урона."
        $ encyclopedia_learn("slime", "basic")
        $ encyclopedia_learn("slime", "ice")
        "После занятия можно получить допуск к практике на тренировочной площадке."
        $ training_open_practice()

    $ academy_finish_lesson(orientation_slot)
    jump academy_location

label academy_practice_briefing:
    window auto
    academy_instructor "В учебной пещере держись белых меток. На карте увидишь, где ты сейчас и куда ведут проходы."
    academy_instructor "Если понадобится отступить, возвращайся с тем, что успела собрать. Добычу, которая не влезет в сумку, оставишь у меня."
    academy_instructor "Ещё одна подсказка про слизней. Молния наносит им втрое больше урона."
    $ encyclopedia_learn("slime", "lightning")
    $ training_permit = True
    "Найра получила допуск в учебное подземелье."
    jump academy_location

label academy_after_breakfast:
label academy_wait_until_noon:
    call academy_time_skip(calendar_set_period, "day") from academy_after_wait_until_noon
    jump academy_location

label academy_room_rest:
    call screen nyra_bed_menu
    if _return == "nap":
        call academy_time_skip(calendar_advance_hour) from academy_after_room_nap
    elif _return == "sleep":
        jump academy_room_sleep
    jump academy_location

label academy_room_sleep:
    window auto
    menu:
        "Лечь спать до следующего утра?"

        "Спать" if calendar_can_sleep():
            call academy_time_skip(calendar_sleep_next_day) from academy_after_room_sleep
        "Остаться в комнате":
            pass
    jump academy_location

label academy_time_skip(advance_time, *args):
    window hide None
    show screen academy_time_cover
    with Dissolve(0.35)
    $ renpy.pause(0.25, modal=False)
    $ advance_time(*args)
    return

screen academy_time_cover():
    modal True
    zorder 1000
    add Solid("#000")

screen nyra_bed_menu():
    modal True
    zorder 150
    key "game_menu" action Return("back")

    add "gui/overlay/confirm.png"

    frame:
        align (0.5, 0.5)
        padding (28, 28)
        background Solid("#21152B")

        vbox:
            xsize 500
            spacing 14

            textbutton _("Вздремнуть"):
                id "bed_nap"
                style "nyra_bed_button"
                action Return("nap")

            textbutton _("Спать"):
                id "bed_sleep"
                style "nyra_bed_button"
                action Return("sleep")
                sensitive calendar_can_sleep()

            textbutton _("Действие"):
                id "bed_action"
                style "nyra_bed_button"
                action NullAction()
                sensitive False

            textbutton _("Назад"):
                id "bed_back"
                style "nyra_bed_button"
                action Return("back")

style nyra_bed_button is academy_activity_button:
    xfill True
    insensitive_background Solid("#31243A")

style nyra_bed_button_text is academy_activity_button_text:
    insensitive_color "#B6A5BF"

default academy_trader_intro_seen = False

label academy_trader:
    if not academy_trader_intro_seen:
        window auto
        academy_merchant "Есть зелья, продукты и инструменты. Покажи, что лежит в сумке, и я скажу, что могу выкупить." id academy_trader_94d68ede
        $ academy_trader_intro_seen = True

# Both labels are entry points in older saves.
label academy_trader_menu:
label academy_trader_supplies:
    window hide
    call screen academy_shop
    jump academy_location

label expedition_trader:
    window hide
    call screen academy_shop(expedition=True)
    jump academy_location

label academy_slime_order:
    window auto
    if academy_slime_order_done:
        "Этот заказ уже выполнен."
        jump academy_location
    "Лазарет академии просит принести слизь для занятий по алхимии."
    menu:
        "Сдать слизь: [academy_order_slime] шт. за [academy_order_gold] золота":
            $ order_result = academy_turn_in_slime_order()
            "[order_result!t]"
        "Уйти":
            pass
    jump academy_location
