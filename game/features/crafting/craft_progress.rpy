default craft_mastery = {}

define craft_mastery_labels = (
    ("forge", _("Кузнечное дело")), ("alchemy", _("Алхимия")), ("cooking", _("Кулинария")),
)

init python:
    def craft_gain(skill, points=1):
        craft_mastery[skill] = craft_mastery.get(skill, 0) + points

    def craft_mastery_level(skill):
        return 1 + craft_mastery.get(skill, 0) // 5
