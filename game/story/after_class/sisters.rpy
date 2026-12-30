# IDs match the two speaking roles in last_bus/route.rpy.
define after_hours = {
    "riot": ("gym", 8, 19, _("Риот · У беговой дорожки")),
    "sylviel": ("academy_guild", 16, 22, _("Сильвиэль · Пока горит свеча")),
}

init 30 python:
    for key, (place, start, end, title) in after_hours.items():
        after_class_scenes[key] = (place, 6, title, lambda start=start, end=end: start <= game_calendar["hour"] < end)

label after_riot:
    show bus_riot playful at partner_position
    $ after_hello = after_cycle("riot_hello", (_("Думала, придётся бежать за тобой!"), _("Разомни запястья. У меня есть идея."), _("У меня целых семь минут до следующего старта.")))
    riot "[after_hello!t]"
    if bus_day > 9 and "chase" not in after_class_seen:
        $ after_class_seen.add("chase")
        if bus_flags.get("trust"):
            riot "Я вела нас по крыше и думала, как мама гордилась бы мной."
            nyra "Она бы заставила нас обеих отмыть крышу."
            riot "Поэтому и говорю — думала, пока бежала."
        else:
            show bus_riot worried
            riot "В следующий раз, когда решишь, что я маленькая, вспомни, кто держал твой конец верёвки."
            nyra "Я испугалась, что ты побежишь к ней. А я побегу следом."
    menu:
        "Куда делась мамина медаль?" if "medal" not in after_class_seen:
            $ after_class_seen.add("medal")
            riot "Помнишь, мы её в тесто уронили? Мама сказала, что так и задумано."
            nyra "Первенство города по прыжкам в пирог."
            riot "До сих пор на обороте отпечаток твоего клыка."
        "Зачем ты сломала секундомер?" if "watch" not in after_class_seen:
            $ after_class_seen.add("watch")
            riot "Я нажала стоп, когда ты пересекла черту. А ты побежала дальше."
            nyra "Там за финишем Момо уронила тарелку!"
            riot "Теперь у тебя рекорд на сто метров с ловлей блина."
        "Покажешь наш старый старт?" if "start" not in after_class_seen:
            $ after_class_seen.add("start")
            "Риот чертит мелом две линии. Одну на три шага впереди другой."
            nyra "Мне опять давать тебе фору?"
            riot "Нет, сестрёнка. На этот раз ты встаёшь впереди."
        "Поделиться хлебом с вареньем" if character_can_act("riot","gift") and inventory_has("bread_with_jam"):
            if inventory_take_portion("bread_with_jam"):
                $ character_change_friendship("riot","gift", 6)
                $ after_gift = renpy.translate_string(after_cycle("riot_gift", (_("Я оставила тебе уголок. Ой. Уже нет."), _("С корочкой! Ты помнишь."), _("Съедим пополам. Ты первая выбираешь."))))
                riot "[after_gift]"
        "Размяться вместе" if after_class_memory.get("race_day") != calendar_elapsed_days():
            $ after_class_memory["race_day"] = calendar_elapsed_days()
            riot "До фонаря? На три!"
            "Найра придерживает сестру за капюшон ровно до слова «три»."
        "До встречи":
            pass
    $ after_bye = after_cycle("riot_bye", (_("Финиш у ворот!"), _("Захвати мел в следующий раз."), _("Если что, свистни. Я услышу.")))
    riot "[after_bye!t]"
    return "later"

label after_sylviel:
    show bus_syl neutral at partner_position
    $ after_hello = after_cycle("syl_hello", (_("Найра? Дай проверю пульс. Привычка."), _("Придвинь стул. Этот свободен, я проверила."), _("Наконец-то голос без эха.")))
    sylviel "[after_hello!t]"
    if bus_day > 14 and "fare" not in after_class_seen:
        $ after_class_seen.add("fare")
        show bus_syl worried
        sylviel "Он столько раз спрашивал, все ли вышли. А сегодня в первый раз сказал «спасибо»."
        nyra "Ты ему ответила?"
        sylviel "Нет. Пусть хотя бы раз ему не придётся оборачиваться."
    menu:
        "Сколько стоит один вопрос?" if "voice" not in after_class_seen:
            $ after_class_seen.add("voice")
            sylviel "Один знакомый звук. За королеву я отдала скрип двери бабушкиного дома."
            nyra "Как же ты туда теперь вернёшься?"
            sylviel "Ты пойдёшь первой. Потом расскажешь, как скрипит."
        "Кто научил тебя слушать?" if "shell" not in after_class_seen:
            $ after_class_seen.add("shell")
            sylviel "Бабушка. Дала мне ракушку и велела слушать море."
            nyra "Услышала?"
            sylviel "Я услышала рыбака. Он очень сердился, что в лодке опять течь."
        "Что делать, если позовут во сне?" if "sleep" not in after_class_seen:
            $ after_class_seen.add("sleep")
            sylviel "Спроси, что у тебя завтра на завтрак. Мёртвые не умеют придумывать будущее."
            nyra "Момо тоже каждый день отвечает «хлеб с вареньем»."
            sylviel "Твою соседку узнаешь по тому, что она придёт с тарелкой."
        "Угостить грушей" if character_can_act("sylviel","gift") and inventory_has("spiced_pear"):
            if inventory_take_portion("spiced_pear"):
                $ character_change_friendship("sylviel","gift", 6)
                $ after_gift = renpy.translate_string(after_cycle("syl_gift", (_("Корицу я ещё помню."), _("Хрустит! Дай послушать ещё раз."), _("Горячая. Как раз отогрею пальцы."))))
                sylviel "[after_gift]"
        "Посидеть рядом" if after_class_memory.get("quiet_day") != calendar_elapsed_days():
            $ after_class_memory["quiet_day"] = calendar_elapsed_days()
            "Найра прикрывает ладонью свечу от сквозняка."
            sylviel "Ещё минуточку. Сейчас станет тихо."
        "Уйти":
            pass
    $ after_bye = after_cycle("syl_bye", (_("Уходи тихо. Тут один заснул."), _("На обратном пути не считай шаги."), _("Спасибо, что не спрашиваешь, с кем я прощаюсь.")))
    sylviel "[after_bye!t]"
    return "later"
