# Каэль · neutral (спокойствие), map (карта переправы), smile (улыбка)
define -10 cael_name = _("Каэль")
define cael = Character(cael_name, image="cael", color="#BEDAFF")

define 5 cael_data = character_data(
    key="cael", name=cael_name, speaker=cael, role="npc",
    short_name=None, avatars={},
    profile={"name": cael_name, "description": _("Белый лис, паладин Ордена Бездонного Света. Преподаёт историю академии. Бережёт старые карты и помнит имена тех, кто прокладывал тропы.")},
    relationships=False, required_poses="neutral map smile",
)

init python:
    def cael_available():
        return ("history" in academy_completed_subjects and not momo_morning_stage
                and 9 <= game_calendar["hour"] < 15 and academy_current_lesson() is None)
