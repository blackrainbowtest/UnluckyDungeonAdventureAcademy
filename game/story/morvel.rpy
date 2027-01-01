label morvel_visit:
    $ nyra_meet_character("morvel")
    show morvel neutral at partner_position
    show screen character_relationship("morvel")
    window auto
    if "morvel" not in player_contacts:
        $ player_contacts["morvel"] = {"friendship": 0}
        if "alchemy" not in academy_completed_subjects:
            morvel "Морвель. Я снимаю проклятия и варю зелья. Иногда в обратном порядке, если кто-то перепутал этикетки." id morvel_visit_86559afa
        else:
            morvel "Серебролист ты уже умеешь отличать. Теперь покажу, что с ним делать." id morvel_lab_after_silverleaf
        nyra "А с чего мне начать?"
        morvel "Возьми ступку и котелок. Рецепты здоровья и маны уже лежат на столе. Остальным научу по два в день."
label morvel_topics:
    menu:
        "Выбрать тему разговора" if room_can_chat("morvel"):
            call room_conversation("morvel") from room_topics_morvel
            if not _return:
                jump morvel_topics
            hide screen character_relationship
            $ calendar_advance_hour()
            jump academy_location
        "Зачем на флаконах отпечаток лапы?" if "morvel0" not in personal_stories_heard:
            $ personal_stories_heard.add("morvel0")
            call morvel_seal from morvel_visit_seal
        "Что в розовом флаконе? (Кабинет закроется до завтра)" if morvel_spill_day is None:
            call morvel_spill from morvel_visit_spill
        "Как пользоваться кругом?":
            show morvel casting at partner_position
            morvel "Поставь палец на любую точку. Для треугольника пропускай по три метки и вернись к началу. Можно и от руки, одним движением."
        "Спросить о проклятиях" if "morvel1" not in personal_stories_heard:
            $ personal_stories_heard.add("morvel1")
            show morvel thinking at partner_position
            nyra "Если я трижды заблудилась по дороге в одну и ту же аудиторию, это проклятие?"
            morvel "Смотря кто рисовал карту."
            nyra "Момо."
            show morvel laughing at partner_position
            morvel "Тогда тебе нужна новая карта. Но на всякий случай я проверю и старую."
        "Попрощаться":
            hide screen character_relationship
            jump academy_location
    if character_can_act("morvel","talk"):
        $ character_change_friendship("morvel","talk",3)
        $ calendar_advance_hour()
    hide screen character_relationship
    jump academy_location

default morvel_spill_day = None
default morvel_apologized = False

init python:
    def morvel_lab_closed():
        return morvel_spill_day == calendar_elapsed_days()

label morvel_seal:
    show morvel casting at partner_position
    morvel "Видишь лапку на воске? Проведи по ней пальцем." id morvel_seal_line_1
    nyra "Она тёплая. А на этой бутылочке холодная." id morvel_seal_line_2
    show morvel serious at partner_position
    morvel "Значит, кто-то уже открывал флакон. Даже если пробка на месте, пить из него нельзя." id morvel_seal_line_4
    nyra "Тогда у вас тут целая полка подозрительных зелий." id morvel_seal_line_5
    show morvel thinking at partner_position
    morvel "На какой полке?" id morvel_seal_line_7
    nyra "Там, где написано «Малиновое варенье»." id morvel_seal_line_8
    show morvel teasing at partner_position
    morvel "Найра, мы обе прекрасно знаем, кто туда лазил. У тебя на носу улика." id morvel_seal_line_10
    return

label morvel_spill:
    show nyra curious at nyra_courtyard_position
    show morvel smile at partner_position
    morvel "А это моё последнее изобретение. Любовное зелье с очень коротким сроком действия." id morvel_spill_line_1
    nyra "Насколько коротким?" id morvel_spill_line_2
    show morvel thinking at partner_position
    morvel "Сейчас посмотрим. Подай мне песочные…" id morvel_spill_line_4
    window hide None
    hide screen character_relationship
    show expression "images/cg/morvel/slip.webp" as potion_closeup zorder 50
    play sound "audio/sfx/morvel_slip.ogg"
    pause 1.0
    show expression "images/cg/morvel/shatter.webp" as potion_closeup zorder 50
    play sound "audio/sfx/morvel_shatter.ogg"
    pause 0.65
    window auto
    "Кисточка на конце рукава цепляется за горлышко. Флакон со звоном разбивается у ног Морвель." id morvel_spill_line_5
    hide potion_closeup
    show nyra shocked at nyra_courtyard_position
    show morvel angry at partner_position
    with Dissolve(0.2)
    morvel "Да чтоб тебя! Я же вчера подшила этот рукав!" id morvel_spill_line_7
    show morvel casting at partner_position
    "Морвель распахивает окна взмахом руки. Розовый дымок успевает лизнуть её нос." id morvel_spill_line_9
    show morvel lovestruck at partner_position
    show nyra confused at nyra_courtyard_position
    with Dissolve(0.2)
    morvel "Найра… А у тебя глаза всегда были такие красивые? Можно я…" id morvel_spill_line_11
    show morvel pounce at partner_position:
        zoom 1.0
        easein 0.28 xcenter 1340 zoom 1.37
    show nyra stop at nyra_courtyard_position
    nyra "Воу-воу! Знаете, я, пожалуй, сегодня оставлю вас одну." id morvel_spill_line_12
    $ morvel_spill_day = calendar_elapsed_days()
    $ world_state["current_location"] = "academy_workshop_hall"
    $ workshop = location_database["academy_workshop_hall"]
    scene expression location_backdrop(workshop["background"], workshop["name"])
    with Dissolve(0.25)
    morvel "Хорошая мысль. Прикрой за собой дверь. Я повешу табличку." id morvel_spill_line_14
    "За спиной щёлкает замок. На двери проступают слова «Проветривание. До завтра»." id morvel_spill_line_15
    return

label morvel_apology:
    window auto
    show morvel serious at partner_position
    show nyra listening at nyra_courtyard_position
    morvel "Найра, прости меня за тот случай. Я должна была убрать флакон под вытяжку. Надеюсь, я тебя не напугала?" id morvel_apology_line_1
    nyra "Я больше переживала за того, кто первым зайдёт после меня." id morvel_apology_line_2
    show morvel thinking at partner_position
    morvel "Никого не впустила. Сидела у окна и ждала, пока перестану писать тебе стихи." id morvel_apology_line_4
    show nyra curious at nyra_courtyard_position
    nyra "И долго ждали?" id morvel_apology_line_5
    show morvel smile at partner_position
    morvel "Четырнадцать строф." id morvel_apology_line_7
    nyra "Хорошо, что я ушла. А то вы бы ещё позвали меня на свидание." id morvel_apology_line_8
    show morvel teasing at partner_position
    morvel "Хотя я бы не против…" id morvel_apology_line_10
    show nyra confused at nyra_courtyard_position
    nyra "Что?!" id morvel_apology_line_11
    show morvel thinking at partner_position
    morvel "Ой. Кажется, зелье ещё не выветрилось. Не обращай внимания." id morvel_apology_line_13
    show nyra suspicious at nyra_courtyard_position
    nyra "А стихи вы выбросили?" id morvel_apology_line_14
    show morvel laughing at partner_position
    morvel "С чего бы? Там впервые за десять лет нашлась рифма к слову «алхимия»!" id morvel_apology_line_16
    hide nyra
    $ morvel_apologized = True
    show morvel neutral at partner_position
    return

