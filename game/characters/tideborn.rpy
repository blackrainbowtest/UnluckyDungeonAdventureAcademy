# Капитан Тайдборн · neutral, command, approving
define -10 tideborn_name = _("Капитан Тайдборн")
define tideborn = Character(tideborn_name, image="tideborn", color="#A8DEFF")

define 5 tideborn_data = character_data(
    key="tideborn", name=tideborn_name, speaker=tideborn, role="npc",
    short_name=None, avatars={},
    profile={"name": tideborn_name, "description": _("Паладин королевства и преподаватель боя. Отец Серафины Тайдборн. Участвовал в войне тридцать лет назад.")},
    relationships=False, required_poses="neutral command approving",
)
