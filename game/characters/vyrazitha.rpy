# Виразита · neutral, hungry, embarrassed, teaching, wink, surprised
define -10 vyrazitha_name = _("Виразита")
define vyrazitha = Character(vyrazitha_name, image="vyrazitha", color="#FFAD67")
default vyrazitha_lesson_count = 0

define 5 vyrazitha_data = character_data(
    key="vyrazitha", name=vyrazitha_name, speaker=vyrazitha, role="npc",
    short_name=None, avatars={},
    profile={"name": vyrazitha_name, "description": _("Драконица, путешественница и преподавательница монстроведения. Ведёт два полевых дневника. Второй пахнет чесноком.")},
    relationships=False, required_poses="neutral hungry embarrassed teaching wink surprised",
)
