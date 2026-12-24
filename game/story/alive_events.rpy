label alive_momo_snack:
    window auto
    show momo happy at partner_position
    if character_current_room("momo") != world_state["current_location"]:
        "За спиной послышался знакомый топот. Момо остановилась рядом с Найрой, прижимая к груди свёрток."
        momo "Вот ты где! Я сначала на кухне тебя искала." id alive_momo_snack_48572f12

    if "momo_snack" in alive_event_progress:
        momo "На этот раз завернула хлеб в два слоя. В прошлый раз варенье оставило мою подпись прямо на кармане." id alive_momo_snack_706ddf82
    else:
        momo "Я намазала себе хлеб, а рука сама потянулась за вторым ломтем. Подумала, что ты опять ушла по делам без перекуса." id alive_momo_snack_fc09f916
    momo "Держи. У тебя край с корочкой, он самый хрустящий." id alive_momo_snack_341abba6
    menu:
        "Взять хлеб с вареньем":
            if inventory_add("bread_with_jam"):
                $ alive_event_progress["momo_snack"] = "accepted"
                $ renpy.notify(renpy.translate_string(_("Момо подарила хлеб с вареньем.")))
                nyra "Спасибо, Момо. Приятно, что ты меня искала."
                momo "Угу. Только разверни над тарелкой, а то найдёшь варенье в рукаве завтра утром." id alive_momo_snack_e6a658d2
            else:
                nyra "У меня в сумке совсем нет места."
                momo "Тогда в другой раз. А сегодня съем, пока корочка ещё хрустит." id alive_momo_snack_6b25a89a
        "Поблагодарить и отказаться":
            nyra "Спасибо, что вспомнила обо мне. Я сейчас сыта."
            momo "Ладно, заберу к чаю. Я и себе-то намазала слишком тонко." id alive_momo_snack_89868336

    hide momo
    return

label alive_lounge_dispute:
    window auto
    show momo explaining at nyra_courtyard_position
    show aurelia neutral at partner_position
    "На общем столе конспекты Аурелии упирались в раскрытую коробку Момо."
    aurelia "Я оставила тетрадь раскрытой, чтобы дописать схему. Мне нужна ещё четверть часа." id alive_lounge_dispute_e84aea7f
    momo "А я всем сказала, что начнём, как только разложу карточки. Найра, ты бы где села?" id alive_lounge_dispute_a1b041d8
    menu (keep_question=True):
        "Начать игру у дивана, пока Аурелия дописывает":
            nyra "Карточки можно разложить на крышке коробки. Начните у дивана, а потом пересядете к столу."
            momo "О! И за крышкой потянется даже тот, кому лень вставать с дивана." id alive_lounge_dispute_4042114d
            aurelia "Оставьте мне место. Допишу схему и сыграю с вами." id alive_lounge_dispute_3669e36e
            $ alive_event_progress["lounge_dispute"] = "sofa"
        "Договориться о времени для стола":
            nyra "Момо, объяви начало через четверть часа. Аурелия, займёшь нам два места, когда закончишь?"
            aurelia "Займу. И страницы теперь прижму закладкой, чтобы можно было перенести тетрадь." id alive_lounge_dispute_265f1154
            momo "Тогда успею поставить чайник. А потом покажу тебе, как играть." id alive_lounge_dispute_c6aedece
            $ alive_event_progress["lounge_dispute"] = "later"
        "Оставить им самим договориться":
            nyra "У вас обеих уже есть план. Договоритесь, когда освобождается стол."
            momo "А если пока я объясню правила шёпотом?" id alive_lounge_dispute_97caba88
            aurelia "Так даже лучше. Я услышу и смогу сыграть, когда закончу." id alive_lounge_dispute_5c0ce1a6
            $ alive_event_progress["lounge_dispute"] = "alone"

    hide momo
    hide aurelia
    return

label alive_ironclad_ore:
    window auto
    show ironclad neutral at partner_position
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
    show momo awkward at nyra_courtyard_position
    show aurelia neutral at partner_position
    aurelia "Если я выиграю, ты громко прочитаешь своё приглашение на вечер игр. Глядя на меня, а не в листок." id alive_aurelia_night_game_d5bc3e92
    momo "Там написано «Буду рада вас видеть». Это ведь просто приглашение." id alive_aurelia_night_game_a7d9eec3
    aurelia "Вот именно. А ты уже три раза его сложила, чтобы я не увидела. Найра, как думаешь, на что поставить мне?" id alive_aurelia_night_game_41cdbb90
    menu (keep_question=True):
        "Пусть Аурелия первой позовёт кого-нибудь играть":
            nyra "Если проиграешь, сама пригласишь кого-нибудь. Одну фразу, вслух."
            aurelia "Хорошо. Найра, сыграешь со мной? Мне даже ждать проигрыша не пришлось." id alive_aurelia_night_game_4dd00c00
            momo "Ой. Так можно было?" id alive_aurelia_night_game_2249a2fd
        "Предложить сыграть без заданий":
            nyra "Позвать кого-то можно и после игры, если захочется. Показывайте руки."
            aurelia "Хорошо. Момо, на счёт три. Ты улыбаешься, значит, опять выбрасываешь камень?" id alive_aurelia_night_game_e39015f1
            momo "Теперь точно не камень!" id alive_aurelia_night_game_26e669f1
        "Оставить решение Момо":
            nyra "Спроси у Момо, чего она сама хочет."
            momo "Я хочу просто сыграть. И потом прочитать приглашение, если ты послушаешь." id alive_aurelia_night_game_92f5d834
            aurelia "Договорились. Сначала выиграй у меня." id alive_aurelia_night_game_6a36ecc2
    $ alive_event_progress["aurelia_night_game"] = "complete"
    hide momo
    hide aurelia
    return

label alive_ironclad_quick_repair:
    window auto
    show ironclad neutral at partner_position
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
                if ironclad_weapon_serial in gear_instances:
                    $ gear_instances[ironclad_weapon_serial]["durability_current"] = equipment_condition[ironclad_weapon_serial]
                $ player_sync_mana_capacity()
                $ alive_event_progress["ironclad_quick_repair"] = "complete"
                $ renpy.notify(renpy.translate_string(_("Айронклад восстановила {amount} прочности оружия.")).format(amount=ironclad_restored))
                ironclad "Проверь под светом. Вмятину сняла. Когда основательно износится, приноси на верстак."
        "Пока оставить оружие у себя":
            ironclad "Твоё решение. Только не тяни, если кромка снова загнётся."
    hide ironclad
    return
