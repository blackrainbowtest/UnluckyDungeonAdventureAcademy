label bus_supper:
    scene expression location_backdrop("images/locations/dining_hall.webp", _("Столовая"), period="evening")
    "В пустой столовой на нашем столе горят четыре огарка. На каждом блюдце лежит по ломтику хлеба с вареньем."
    show momo worried at partner_position
    momo "Завтра все уезжают. Я взяла с кухни самое ценное."
    nyra "Ключ от кладовой?"
    momo "Закваску. Ей восемьдесят лет. Подержи, у меня руки трясутся."
    "Банка тихо булькает. Найра укутывает её шарфом."
    hide momo
    show aurelia warm_smile at partner_position
    aurelia "В приюте есть печь. К нашему возвращению как раз подойдёт тесто."
    if bus_flags.get("hound"):
        aurelia "Вожак лёг поперёк порога. Разрешил выйти только после того, как я пообещала ему горбушку."
    hide aurelia
    if embertail_joined and "embertail" in squad_members:
        show embertail neutral at partner_position
        embertail "Я всегда хотела узнать, каково это — стоять перед драконом."
        nyra "А теперь?"
        embertail "Хочу, чтобы завтра вечером ты спросила меня ещё раз."
        hide embertail
    if "ironclad" in squad_members:
        ironclad "Завтра на завтрак ничего твёрдого. Я только что об твою корку зуб погнула."
    if "morvel" in squad_members:
        morvel "С банкой поосторожнее. Я ей дала понюхать зелье роста."
    show bus_riot neutral at partner_position
    riot "Утром встречаемся у ворот. Я за тобой зайду."
    nyra "Знаешь, я ведь и сама могу спуститься по ступенькам."
    riot "Знаю. Просто теперь моя очередь подать руку."
    hide bus_riot
    "Момо снимает с запястья резинку и стягивает ею рукава Найры и свой."
    momo "Пять минут посидим так? А то я моргну, и ты уже на остановке."
    return
