label academy_intro:
    $ exit_scene_sprites()
    scene expression location_backdrop(location_database["academy_courtyard"]["background"], location_database["academy_courtyard"]["name"])
    window hide

    with None
    show nyra neutral at nyra_enter_courtyard
    $ renpy.pause(1.25, hard=True)

    show nyra neutral at nyra_courtyard_position
    nyra "Ну вот... наконец-то добралась."

    show nyra curious
    nyra "Значит, это и есть знаменитая Академия приключений?"

    show nyra excited
    nyra "Ого... А она гораздо больше, чем я представляла!"

    show nyra confident
    nyra "Хм! Для профессиональной ассасинки найти нужное здание — пустяковое дело."

    show nyra thinking
    nyra "Так... учебный корпус должен быть где-то..."

    show nyra waiting
    nyra "..."
    nyra "Кажется, я заблудилась."

    show nyra confused
    nyra "И это спустя две минуты после прибытия?!"

    return
