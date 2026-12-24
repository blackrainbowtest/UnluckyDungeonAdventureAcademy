label morvel_visit:
    $ nyra_meet_character("morvel")
    show morvel neutral at partner_position
    show screen character_relationship("morvel")
    window auto
    if "morvel" not in player_contacts:
        $ player_contacts["morvel"] = {"friendship": 0}
        morvel "Морвель. Я снимаю проклятия и варю зелья. Иногда в обратном порядке, если кто-то перепутал этикетки."
        nyra "А с чего мне начать?"
        morvel "Возьми ступку и котелок. Рецепты здоровья и маны уже лежат на столе. Остальным научу по два в день."
    menu:
        "Как пользоваться кругом?":
            morvel "Поставь палец на любую точку. Для треугольника пропускай по три метки и вернись к началу. Можно и от руки, одним движением."
        "Спросить о проклятиях":
            nyra "Если я трижды заблудилась по дороге в одну и ту же аудиторию, это проклятие?"
            morvel "Смотря кто рисовал карту."
            nyra "Момо."
            morvel "Тогда тебе нужна новая карта. Но на всякий случай я проверю и старую."
        "Попрощаться":
            hide screen character_relationship
            jump academy_location
    if character_can_act("morvel","talk"):
        $ character_change_friendship("morvel","talk",3)
        $ calendar_advance_hour()
    hide screen character_relationship
    jump academy_location
