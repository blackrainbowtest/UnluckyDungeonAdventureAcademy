label alive_momo_snack:
    window auto
    show day01_momo_sprite happy at day01_partner_position
    if character_current_room("momo") != world_state["current_location"]:
        "За спиной послышался знакомый топот. Момо остановилась рядом с Найрой, прижимая к груди свёрток."
        day01_momo "Вот ты где! Я сначала на кухне тебя искала."

    if "momo_snack" in alive_event_progress:
        day01_momo "На этот раз завернула хлеб в два слоя. В прошлый раз варенье оставило мою подпись прямо на кармане."
    else:
        day01_momo "Я намазала себе хлеб, а рука сама потянулась за вторым ломтем. Подумала, что ты опять ушла по делам без перекуса."
    day01_momo "Держи. У тебя край с корочкой, он самый хрустящий."
    menu:
        "Взять хлеб с вареньем":
            if inventory_add("bread_with_jam"):
                $ alive_event_progress["momo_snack"] = "accepted"
                $ renpy.notify(renpy.translate_string(_("Момо подарила хлеб с вареньем.")))
                nyra "Спасибо, Момо. Приятно, что ты меня искала."
                day01_momo "Угу. Только разверни над тарелкой, а то найдёшь варенье в рукаве завтра утром."
            else:
                nyra "У меня в сумке совсем нет места."
                day01_momo "Тогда в другой раз. А сегодня съем, пока корочка ещё хрустит."
        "Поблагодарить и отказаться":
            nyra "Спасибо, что вспомнила обо мне. Я сейчас сыта."
            day01_momo "Ладно, заберу к чаю. Я и себе-то намазала слишком тонко."

    hide day01_momo_sprite
    return

label alive_lounge_dispute:
    window auto
    show day01_momo_sprite explaining at nyra_courtyard_position
    show aurelia_dormitory_sprite neutral at day01_partner_position
    "На общем столе конспекты Аурелии упирались в раскрытую коробку Момо."
    day_02_aurelia "Я оставила тетрадь раскрытой, чтобы дописать схему. Мне нужна ещё четверть часа."
    day01_momo "А я всем сказала, что начнём, как только разложу карточки. Найра, ты бы где села?"
    menu (keep_question=True):
        "Начать игру у дивана, пока Аурелия дописывает":
            nyra "Карточки можно разложить на крышке коробки. Начните у дивана, а потом пересядете к столу."
            day01_momo "О! И за крышкой потянется даже тот, кому лень вставать с дивана."
            day_02_aurelia "Оставьте мне место. Допишу схему и сыграю с вами."
            $ alive_event_progress["lounge_dispute"] = "sofa"
        "Договориться о времени для стола":
            nyra "Момо, объяви начало через четверть часа. Аурелия, займёшь нам два места, когда закончишь?"
            day_02_aurelia "Займу. И страницы теперь прижму закладкой, чтобы можно было перенести тетрадь."
            day01_momo "Тогда успею поставить чайник. А потом покажу тебе, как играть."
            $ alive_event_progress["lounge_dispute"] = "later"
        "Оставить им самим договориться":
            nyra "У вас обеих уже есть план. Договоритесь, когда освобождается стол."
            day01_momo "А если пока я объясню правила шёпотом?"
            day_02_aurelia "Так даже лучше. Я услышу и смогу сыграть, когда закончу."
            $ alive_event_progress["lounge_dispute"] = "alone"

    hide day01_momo_sprite
    hide aurelia_dormitory_sprite
    return

label alive_ironclad_ore:
    window auto
    show ironclad neutral at day01_partner_position
    ironclad "Найра, ты в пещеру ещё собираешься? Принеси кусок медной руды, если попадётся."
    ironclad "Для урока нужен образец, который можно передать по рядам. Я обычно сразу отправляю руду в плавку, вот и не оставила ни куска."
    menu:
        "Пообещать принести медную руду":
            nyra "Если найду, отнесу тебе сюда, в кузню."
            ironclad "Достаточно одного куска. Заплачу восемь монет."
            $ alive_event_progress["ironclad_ore"] = "active"
            $ renpy.notify(renpy.translate_string(_("Просьба Айронклад · принести медную руду в кузню.")))
        "Отказаться":
            nyra "У меня пока другие планы."
            ironclad "Поняла. Возьму пару образцов со склада, когда туда пойду."
            $ alive_event_progress["ironclad_ore"] = "declined"
    hide ironclad
    return

label alive_ironclad_deliver_ore:
    if alive_event_progress.get("ironclad_ore") != "active":
        return
    if not inventory_remove("copper_ore"):
        ironclad "Подойдёт один кусок медной руды. Если пойдёшь в пещеру, прихвати кирку."
        return

    $ alive_event_progress["ironclad_ore"] = "complete"
    $ inventory_gain_gold(8)
    $ renpy.notify(renpy.translate_string(_("Просьба Айронклад выполнена. Получено 8 золота.")))
    ironclad "Вот этот срез покажу первокурсникам. Оставлю образец у двери, чтобы рука по привычке не кинула его в плавку. Держи свои восемь."
    return

label alive_aurelia_night_game:
    window auto
    show day01_momo_sprite awkward at nyra_courtyard_position
    show aurelia_dormitory_sprite neutral at day01_partner_position
    day_02_aurelia "Если я выиграю, ты громко прочитаешь своё приглашение на вечер игр. Глядя на меня, а не в листок."
    day01_momo "Там написано «Буду рада вас видеть». Это ведь просто приглашение."
    day_02_aurelia "Вот именно. А ты уже три раза его сложила, чтобы я не увидела. Найра, как думаешь, на что поставить мне?"
    menu (keep_question=True):
        "Пусть Аурелия первой позовёт кого-нибудь играть":
            nyra "Если проиграешь, сама пригласишь кого-нибудь. Одну фразу, вслух."
            day_02_aurelia "Хорошо. Найра, сыграешь со мной? Мне даже ждать проигрыша не пришлось."
            day01_momo "Ой. Так можно было?"
        "Предложить сыграть без заданий":
            nyra "Позвать кого-то можно и после игры, если захочется. Показывайте руки."
            day_02_aurelia "Хорошо. Момо, на счёт три. Ты улыбаешься, значит, опять выбрасываешь камень?"
            day01_momo "Теперь точно не камень!"
        "Оставить решение Момо":
            nyra "Спроси у Момо, чего она сама хочет."
            day01_momo "Я хочу просто сыграть. И потом прочитать приглашение, если ты послушаешь."
            day_02_aurelia "Договорились. Сначала выиграй у меня."
    $ alive_event_progress["aurelia_night_game"] = "complete"
    hide day01_momo_sprite
    hide aurelia_dormitory_sprite
    return

label alive_ironclad_quick_repair:
    window auto
    show ironclad neutral at day01_partner_position
    ironclad "Стой. Покажи, с чем собралась в следующий бой. Видишь, как кромка замялась? Дай сюда, поправлю за пару ударов."
    nyra "Сколько с меня?"
    ironclad "Нисколько. Серьёзный ремонт оплачивала бы по смете. Тут работы на два удара."
    menu:
        "Доверить оружие Айронклад":
            $ ironclad_weapon = ironclad_repair_candidate()
            if ironclad_weapon:
                $ ironclad_weapon_serial = ironclad_weapon[2]
                $ ironclad_restored = min(6, equipment_max_durability(ironclad_weapon) - equipment_durability(ironclad_weapon))
                $ equipment_condition[ironclad_weapon_serial] = equipment_durability(ironclad_weapon) + ironclad_restored
                $ player_sync_mana_capacity()
                $ alive_event_progress["ironclad_quick_repair"] = "complete"
                $ renpy.notify(renpy.translate_string(_("Айронклад восстановила {amount} прочности оружия.")).format(amount=ironclad_restored))
                ironclad "Проверь под светом. Вмятину сняла. Когда основательно износится, приноси на верстак."
        "Пока оставить оружие у себя":
            ironclad "Твоё решение. Только не тяни, если кромка снова загнётся."
    hide ironclad
    return
