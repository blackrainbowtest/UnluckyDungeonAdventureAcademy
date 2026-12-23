# Аурелия Фоксблейд
# Эмоции и позы с собственным изображением
# combat, confused, curious, explaining, farewell, greeting, listening, neutral, talking,
# thinking, warm_smile, worried
# Позы с заменой
# devout → explaining, healing → worried, holding_food_basket → talking, praying → thinking,
# relieved → warm_smile, sad → worried

define -10 aurelia_name = _("Аурелия Фоксблейд")
define -10 aurelia_short_name = _("Аурелия")

define aurelia = Character(aurelia_name, image="aurelia")

define aurelia_avatars = {}

define -5 aurelia_profile = {
    "name": aurelia_name,
    "description": _("Лиса-зверолюд из рода Фоксблейд, святая рыцарь Священного Света. Помогает раненым и остаётся после занятий, если кому-то нужна практика."),
    "details": _("Дома Аурелию учили молитвам, магии Света и владению клинком Foxblade. В академии она просит звать её по имени и любит перечитывать конспекты в тишине."),
    "revealed_details": _("С 18:00 до рассвета в Аурелии пробуждается Тёмная Аурелия. Она говорит прямо, ищет острых ощущений и открыто спорит с тем, чего от неё ждут. В академии Аурелия надеется понять, как жить с этой частью себя."),
    "likes": ("vegetable_soup", "chicken_broth", "garden_salad", "chickpea_salad"),
    "dislikes": ("jam", "honey_oatmeal", "berry_dessert", "strawberry_pancakes"),
    "materials": (),
    "extra_food_tastes": {"mushroom_stew": "liked", "berry_preserves": "disliked"},
    "replies": {
        "liked": (
            _("Спасибо. У нас дома по воскресеньям готовили именно так."),
            _("Можно узнать рецепт? Я бы приготовила это для сестёр в лазарете."),
            _("Я собиралась съесть половину. Кажется, тарелка уже пуста."),
        ),
        "neutral": (
            _("Спасибо, Найра. Это очень мило с твоей стороны."),
            _("Присядешь со мной? У нас ещё есть время до звонка."),
            _("Сначала вымою руки. Я только что из лазарета."),
        ),
        "disliked": (
            _("Для меня слишком сладко. Спасибо, что угостила."),
            _("Я попробую кусочек. От сладкого у меня быстро начинают болеть зубы."),
            _("Боюсь, к сладкому я так и не привыкла."),
        ),
    },
    "night_replies": {
        "liked": (
            _("Ладно, ты нашла мою слабость. Садись поближе."),
            _("За вторую порцию я даже расскажу, куда пропал ключ."),
            _("Давай договоримся. Ты готовишь, я отвлекаю желающих попробовать."),
        ),
        "neutral": (
            _("Так просто отдаёшь? А я уже придумала, как тебя уговорить."),
            _("На этот раз обойдёмся без торжественной молитвы."),
            _("Подвинься. Будем ужинать вдвоём."),
        ),
        "disliked": (
            _("Слишком сладко. Забери себе, пока я не придумала, кого этим угостить."),
            _("Сахара здесь хватит на всю академию."),
            _("Ты пытаешься подсластить мне характер? Бесполезно."),
        ),
    },
    "new_food_replies": {
        "liked": (
            _("Как вкусно, Найра. Если ещё будешь готовить, позови меня."),
            _("Какой аромат! Можно я запишу, что ты добавила?"),
            _("Мне хочется есть медленно, чтобы подольше чувствовать этот вкус."),
        ),
        "neutral": (),
        "disliked": (
            _("Спасибо, что предложила. Мне этот вкус не по душе."),
            _("Даже к чаю мне хватит четверти ложки."),
            _("Оставь остальное себе, пожалуйста. Мне уже сладко."),
        ),
    },
}

define 5 aurelia_data = character_data(
    key="aurelia",
    name=aurelia_name,
    speaker=aurelia,
    role="npc",
    short_name=aurelia_short_name,
    avatars=aurelia_avatars,
    profile=aurelia_profile,
    relationships=True,
    required_poses="neutral greeting warm_smile thinking talking listening explaining curious confused worried farewell",
    fallbacks={"healing": "worried", "praying": "thinking", "devout": "explaining", "holding_food_basket": "talking", "sad": "worried", "relieved": "warm_smile"},
)
