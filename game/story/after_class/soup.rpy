init 30 python:
    after_class_scenes["soup"] = ("academy_alchemy", 5, _("Морвель · Суп с характером"), lambda: True)

label after_soup:
    show morvel laughing at partner_position
    morvel "Виразита! Твой обед только что попросил политического убежища."
    hide morvel
    show vyrazitha surprised at partner_position
    vyrazitha "Я положила туда одну шляпку грибника. Им положено размножаться в сырости."
    nyra "А говорить?"
    morvel "Это я уронила туда настой красноречия."
    show vyrazitha hungry
    vyrazitha "Тогда передай ему, что до ужина у него есть время убедить меня стать вегетарианкой."
    "Из кастрюли доносится робкое «Я тоже гриб»."
    vyrazitha "Ладно. Ты принят на кафедру."
    return

