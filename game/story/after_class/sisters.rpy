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
        "Поделиться хлебом с вареньем" if character_can_act("riot","gift") and inventory_has("bread_with_jam"):
            if inventory_take_portion("bread_with_jam"):
                $ character_change_friendship("riot","gift", 6)
                $ after_gift = renpy.translate_string(after_cycle("riot_gift", (_("Я оставила тебе уголок. Ой. Уже нет."), _("С корочкой! Ты помнишь."), _("Съедим пополам. Ты первая выбираешь."))))
                riot "[after_gift]"
        "Размяться вместе":
            riot "До фонаря? На три!"
            "Найра придерживает сестру за капюшон ровно до слова «три»."
        "До встречи":
            pass
    return "later"

label after_sylviel:
    show bus_syl neutral at partner_position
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
        "Угостить грушей" if character_can_act("sylviel","gift") and inventory_has("spiced_pear"):
            if inventory_take_portion("spiced_pear"):
                $ character_change_friendship("sylviel","gift", 6)
                $ after_gift = renpy.translate_string(after_cycle("syl_gift", (_("Корицу я ещё помню."), _("Хрустит! Дай послушать ещё раз."), _("Горячая. Как раз отогрею пальцы."))))
                sylviel "[after_gift]"
        "Посидеть рядом":
            "Найра прикрывает ладонью свечу от сквозняка."
            sylviel "Ещё минуточку. Сейчас станет тихо."
        "Уйти":
            pass
    return "later"
