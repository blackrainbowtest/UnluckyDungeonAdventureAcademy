# Лирисса · neutral (скрещённые руки), ice (снежинка), light (огонёк)
# angry, worried, embarrassed, smile, thinking, laughing
# Боевые позы · 26 WebP в sprites/combat, combat_skill — «Ледяной заслон».
define -10 lirissa_name = _("Лирисса")
define lirissa = Character(lirissa_name, image="lirissa", color="#90CBFF")

define 5 lirissa_data = character_data(
    key="lirissa", name=lirissa_name, speaker=lirissa, role="npc",
    short_name=None, avatars={},
    profile=dict(name=lirissa_name, description=_("Хранительница Лунного равновесия. Преподаёт все школы магии. Терпеть не может семь из восьми."),
        details=_("Закончите историю синего конверта и заслужите 60% доверия, чтобы пригласить Лириссу на вылазку."), revealed_details="",
        likes=("mint_lemonade","spiced_pear"), dislikes=("pepper_chicken",), materials=(), extra_food_tastes={},
        replies=dict(liked=(_("Идеальная температура. Запиши её."),), neutral=(_("Спасибо. Перерыв всё равно пора было сделать."),), disliked=(_("Ты это на уроке огня приготовила?"),))),
    relationships=True, required_poses="neutral ice light angry worried embarrassed smile thinking laughing",
)

init python:
    def lirissa_available():
        return ("magic" in academy_completed_subjects and not momo_morning_stage
                and 9 <= game_calendar["hour"] < 15 and academy_current_lesson() is None)
