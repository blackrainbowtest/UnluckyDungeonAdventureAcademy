define quest_categories = {
    "main": _("Сюжетное"), "side": _("Побочное"), "daily": _("Ежедневное"),
    "weekly": _("Еженедельное"), "personal": _("Личное"), "lesson": _("Учебное"),
    "repeatable": _("Повторяемое"), "hidden": _("Скрытое"), "chain": _("Цепочка"),
}

define quest_objective_labels = {
    "kill": _("Победить"), "boss": _("Победить босса"), "obtain": _("Получить"),
    "gather": _("Добыть"), "possess": _("Иметь в сумке"), "deliver": _("Передать"),
    "use": _("Употребить"), "cook": _("Приготовить"), "mastery": _("Освоить рецепт"), "buy": _("Купить"),
    "sell": _("Продать"), "visit": _("Посетить"), "talk": _("Поговорить"),
    "lesson": _("Посетить занятие"), "level": _("Уровень Найры"),
    "friendship": _("Отношения"), "dungeon": _("Пройти подземелье"),
    "chest": _("Открыть сундук"), "lockpick": _("Взломать замок"), "quest": _("Выполнить задание"),
}

# Each objective is (event or live condition, subject ID or None, required amount).
define quest_definitions = {
    "momo_morning_wash": {
        "title": _("Утро с Момо"), "description": _("Найди душевые и выпей энергетик, который даст Момо."),
        "category": "main", "source": "story", "npc": "momo", "hidden": True,
        "objectives": (("visit", "dormitory_5_bathroom", 1), ("use", "energy_drink", 1)),
        "rewards": {},
    },
    "momo_morning_breakfast": {
        "title": _("Завтрак перед занятиями"), "description": _("На общей кухне приготовь и съешь хлеб с вареньем."),
        "category": "main", "source": "story", "npc": "momo", "hidden": True,
        "objectives": (("visit", "dormitory_5_kitchen", 1), ("cook", "bread_with_jam", 1), ("use", "bread_with_jam", 1)),
        "rewards": {},
    },
    "momo_morning_class": {
        "title": _("На занятия!"), "description": _("Через площадь и левый корпус доберись до класса."),
        "category": "main", "source": "story", "npc": "momo", "hidden": True,
        "objectives": (("visit", "academy_classroom", 1),),
        "rewards": {},
    },
    "academy_slime_order": {
        "title": _("Слизь для лазарета"),
        "description": _("Лазарет академии просит принести слизь для занятий по алхимии."),
        "category": "lesson", "source": "academy_board", "location": "quest_board", "waypoint": "training_grounds", "waypoint_button": "training_entry",
        "objectives": (("deliver", "slime", academy_order_slime),),
        "rewards": {"gold": academy_order_gold},
        "cancel": True,
    },
    "test_slimes": {
        "title": _("Победа над слизнем"), "description": _("Победи слизня в учебном подземелье."),
        "category": "daily", "source": "academy_board", "repeat": "daily", "waypoint": "training_grounds", "waypoint_button": "training_entry",
        "objectives": (("kill", "slime", 1),), "rewards": {"gold": 3},
        "test": True, "cancel": True,
    },
    "test_copper": {
        "title": _("Медная жила"), "description": _("Добудь медную руду и передай её на доске."),
        "category": "weekly", "source": "academy_board", "repeat": "weekly", "waypoint": "training_grounds", "waypoint_button": "starter_cave_entry",
        "objectives": (("gather", "copper_ore", 2), ("deliver", "copper_ore", 2)),
        "rewards": {"xp": 3, "items": {"lockpick": 1}}, "test": True, "cancel": True,
    },
    "test_cooking": {
        "title": _("Хлеб с вареньем"), "description": _("Приготовь блюдо после принятия задания."), "waypoint": "dormitory_5_kitchen", "waypoint_button": "kitchen_counter",
        "category": "side", "source": "academy_board",
        "objectives": (("cook", "bread_with_jam", 1),),
        "rewards": {"items": {"apple": 1}}, "test": True, "cancel": True,
    },
    "test_lesson": {
        "title": _("Учебный день"), "description": _("Заверши любое занятие академии."), "waypoint": "academy_classroom", "waypoint_button": "academy_visit_lesson",
        "category": "lesson", "source": "academy_board",
        "objectives": (("lesson", None, 1),), "rewards": {"xp": 3}, "test": True,
    },
    "test_visit": {
        "title": _("Путь к площадке"), "description": _("Отправляйся на тренировочную площадку."),
        "category": "chain", "source": "academy_board", "related": ("test_momo",),
        "objectives": (("visit", "training_grounds", 1),), "rewards": {"gold": 2}, "test": True,
    },
    "test_momo": {
        "title": _("Разговор с Момо"), "description": _("Поговори с Момо в свободное время."),
        "category": "personal", "source": "academy_board", "npc": "momo",
        "requires": ("test_visit",), "related": ("test_visit",),
        "objectives": (("talk", "momo", 1),), "rewards": {"xp": 3}, "test": True,
    },
    "test_chest": {
        "title": _("Сундук в пещере"), "description": _("Открой сундук с добычей в Начальной пещере."), "waypoint": "training_grounds", "waypoint_button": "starter_cave_entry",
        "category": "side", "source": "academy_board", "time_limit_hours": 48,
        "objectives": (("chest", None, 1),), "rewards": {"gold": 3},
        "test": True, "cancel": True,
    },
}
