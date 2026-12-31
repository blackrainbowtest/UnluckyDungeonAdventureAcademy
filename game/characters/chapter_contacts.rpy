# Риот — neutral happy playful stern warning worried.
# Боевые позы Риот — combat и 14 вариантов в sprites/combat, загружаются из имён WebP.
# Сильвиэль — neutral smirk playful surprised explaining worried.
init python:
    def chapter_contact(key, name, speaker, description, details, likes, dislikes, replies):
        profile = dict(name=name, description=description, details=details, revealed_details="",
                       likes=likes, dislikes=dislikes, materials=(), extra_food_tastes={},
                       replies={a:(line,) for a,line in zip(("liked","neutral","disliked"),replies)})
        return character_data(key,name,speaker,"npc",None,{},profile,True,"neutral")

define 5 riot_data = chapter_contact("riot", _("Риот"), riot,
    _("Младшая сестра Найры. Бегает быстрее, чем успевает придумать оправдание."),
    _("После совместной тренировки в спортзале её можно позвать в отряд. Метким выстрелом открывает слабые места в броне."),
    ("bread_with_jam", "hunter_pita"), ("mushroom_stew",),
    (_("Давай наперегонки за добавкой!"), _("Сойдёт. Половинку тебе?"), _("Можно я это обменяю на лишний круг?")))

define 5 sylviel_data = chapter_contact("sylviel", _("Сильвиэль"), sylviel,
    _("Некромантка. Умеет выслушать даже тех, кого уже давно никто не слышит."),
    _("У каждого воспоминания свой голос. Сильвиэль носит блокнот, чтобы не перепутать чужие слова со своими."),
    ("spiced_pear", "mushroom_stew"), ("pepper_chicken",),
    (_("На минутку даже голоса стихли. Рецепт записать хотят."), _("Спасибо. Я как раз забыла поужинать."), _("Кажется, я снова чувствую пульс. В ушах.")))

# Один сюжетный ID при историческом написании имени каталога sylvelle.
init 6 python hide:
    for path in character_sprite_files:
        if path.startswith("images/characters/sylvelle/sprites/sylvelle_"):
            sylviel_data["sprites"][path.rsplit("/",1)[1][9:].rsplit(".",1)[0]] = path
    sylviel_data["poses"] = tuple(sylviel_data["sprites"])
    sylviel_data["sprite_folder"] = "images/characters/sylvelle/sprites/"

init 31 python hide:
    social_topics.setdefault("riot", (
        (_("Дорожка"), _("На финише у меня развязался шнурок. Что сделаешь?"), _("Подожду за чертой."), _("Отпраздную победу."), _("Ну тогда беги!"), _("Сначала догони.")),
        (_("Сигнал"), _("Если шумно, как подать знак?"), _("Дважды стукни по перилам."), _("Крикни громче."), _("Как у нас дома."), _("Мне ещё голос нужен!"))))
    social_topics.setdefault("sylviel", (
        (_("Голоса"), _("Что спросить у старого дома?"), _("Кого он ждёт."), _("Сколько стоит."), _("Слышишь, как скрипнула дверь?"), _("Риелтор из тебя выйдет.")),
        (_("Память"), _("Как запомнить голос?"), _("Записать любимую шутку."), _("Выучить дату рождения."), _("Я тоже начинаю со смеха."), _("Даты молчат."))))
    social_topics.setdefault("lirissa", (
        (_("Экзамен"), _("Преимущество огня перед льдом?"), _("Сушит мокрые конспекты."), _("Красиво горит."), _("Наконец-то практический ответ."), _("Вместе с твоей зачёткой.")),
        (_("Барьер"), _("Где поставишь ледяную стену?"), _("Между лучником и лекарем."), _("У двери класса."), _("Садись. Отлично."), _("Опять контрольная?"))))
