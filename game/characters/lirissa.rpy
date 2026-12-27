# Лирисса · neutral (скрещённые руки), ice (снежинка), light (огонёк)
# angry, worried, embarrassed, smile, thinking, laughing
define -10 lirissa_name = _("Лирисса")
define lirissa = Character(lirissa_name, image="lirissa", color="#90CBFF")

define 5 lirissa_data = character_data(
    key="lirissa", name=lirissa_name, speaker=lirissa, role="npc",
    short_name=None, avatars={},
    profile={"name": lirissa_name, "description": _("Белая лисица, хранительница Лунного равновесия. Преподаёт все школы магии. Терпеть не может семь из восьми.")},
    relationships=False, required_poses="neutral ice light angry worried embarrassed smile thinking laughing",
)

init python:
    def lirissa_available():
        return ("magic" in academy_completed_subjects and not momo_morning_stage
                and 9 <= game_calendar["hour"] < 15 and academy_current_lesson() is None)
