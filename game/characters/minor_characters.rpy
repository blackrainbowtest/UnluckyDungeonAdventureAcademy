define -10 unknown_student_name = _("Незнакомка")
define -10 tv_presenter_name = _("Телеведущий")
define -10 commercial_name = _("Реклама")
define -10 merchant_name = _("Торговец")
define -10 instructor_name = _("Инструктор")

define eileen_name = _("Эйлин")
define e = Character(eileen_name, color="#c8ffc8")

define unknown_student = Character(unknown_student_name, image="unknown_student")

define tv_presenter = Character(tv_presenter_name, image="tv_presenter")

define commercial = Character(commercial_name)

define instructor = Character(instructor_name, image="instructor")

define merchant = Character(merchant_name, image="merchant")

define 5 instructor_data = character_data(
    "instructor", instructor_name, instructor,
)

define 5 merchant_data = character_data(
    "merchant", merchant_name, merchant,
)

define 5 unknown_student_data = character_data(
    "unknown_student", unknown_student_name, unknown_student,
    poses="laughing neutral",
)

define 5 tv_presenter_data = character_data(
    "tv_presenter", tv_presenter_name, tv_presenter,
    poses="neutral",
)

define 5 commercial_data = character_data(
    "commercial", commercial_name, commercial,
    role="voice",
)

define 5 eileen_data = character_data(
    "eileen", eileen_name, e,
    role="voice",
)
