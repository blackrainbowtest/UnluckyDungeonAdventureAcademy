# Недостающие ресурсы игры

## Фоны

Фоны загружаются из `game/images/locations/`. Для главной площади уже используется `academy_courtyard.png`. Игра автоматически подхватит любой из перечисленных ниже файлов при следующем запуске.

- `game/images/locations/academy_main_hall.png` — главный холл академии.
- `game/images/locations/academy_corridor.png` — коридор академии.
- `game/images/locations/director_office.png` — кабинет директора.
- `game/images/locations/dormitory_path.png` — дорога к общежитиям.
- `game/images/locations/dormitory_05_exterior.png` — общежитие №5.
- `game/images/locations/dormitory_05_lobby.png` — холл общежития №5.
- `game/images/locations/dormitory_05_corridor.png` — жилой коридор общежития №5.
- `game/images/locations/dormitory_05_lounge.png` — зона отдыха.
- `game/images/locations/dormitory_05_kitchen.png` — кухня.
- `game/images/locations/dormitory_05_bathroom.png` — душевые и туалеты.
- `game/images/locations/dormitory_05_laundry.png` — прачечная.
- `game/images/locations/nyra_room_day.png` — комната найры.
- `game/images/locations/nyra_room_evening.png` — комната найры. При наличии дневной версии используется она с затемнением.
- `game/images/locations/nyra_room_night.png` — комната найры. При наличии дневной версии используется она с затемнением.

Остальные отсутствующие фоны заменяет цветная панель с названием локации.

## Спрайты

Игра ищет `<персонаж>_<эмоция>.png` в `game/images/characters/<персонаж>/sprites/` и её подкаталогах. Для отсутствующей эмоции используется `neutral` того же персонажа. Если нейтрального спрайта нет, имя персонажа появляется на месте спрайта.

### Найра — `game/images/characters/nyra/sprites/`

- `nyra_annoyed.png`
- `nyra_awkward.png`
- `nyra_blushing.png`
- `nyra_deadpan.png`
- `nyra_embarrassed.png`
- `nyra_exhausted.png`
- `nyra_facepalm.png`
- `nyra_furious.png`
- `nyra_looking_left.png`
- `nyra_looking_right.png`
- `nyra_looking_up.png`
- `nyra_nervous.png`
- `nyra_shocked.png`
- `nyra_surprised.png`
- `nyra_teasing.png`
- `nyra_terrified.png`
- `nyra_worried.png`
- `nyra_yawning.png`

### Директор — `game/images/characters/director/sprites/`

- `director_amused.png`
- `director_curious.png`
- `director_deadpan.png`
- `director_explaining.png`
- `director_giving_key.png`
- `director_neutral.png`
- `director_reading.png`
- `director_serious.png`
- `director_strict.png`
- `director_warm_smile.png`

### Момо — `game/images/characters/momo/sprites/`

- `momo_affectionate.png`
- `momo_awkward.png`
- `momo_celebrating.png`
- `momo_confident.png`
- `momo_curious.png`
- `momo_excited.png`
- `momo_explaining.png`
- `momo_follow_me.png`
- `momo_giggling.png`
- `momo_happy.png`
- `momo_holding_cookie.png`
- `momo_holding_phone.png`
- `momo_laughing.png`
- `momo_neutral.png`
- `momo_offering_cookie.png`
- `momo_pointing.png`
- `momo_presenting.png`
- `momo_proud.png`
- `momo_showing_phone.png`
- `momo_smile.png`
- `momo_surprised.png`
- `momo_teasing.png`
- `momo_thinking.png`
- `momo_very_happy.png`
- `momo_waving.png`
- `momo_worried.png`

### Незнакомка — `game/images/characters/unknown_student/sprites/`

- `unknown_student_laughing.png`
- `unknown_student_neutral.png`

### Телеведущий — `game/images/characters/tv_presenter/sprites/`

- `tv_presenter_neutral.png`

## Звуки

- `game/audio/sfx/door_knock.ogg` — стук в дверь директора.
- `game/audio/sfx/phone_notification.ogg` — первое сообщение Момо.

До появления файлов эти моменты проходят без звукового эффекта.

## Компьютер Найры и энциклопедия монстров

Папка для файлов `game/images/ui/encyclopedia/`. Сайт уже рисует свои поля, карточки и кнопки. Для фона монитора оставь область сайта свободной от нарисованных элементов интерфейса. В координатах изображения она начинается в `(290, 160)` и занимает `1980 × 1120` пикселей.

| Файл | Размер PNG | Что нужно |
| --- | --- | --- |
| `monitor.png` | 2560 × 1440 | Фон монитора, который будет за панелью сайта. |
| `slime.png` | 384 × 384 | Портрет слизня по центру на прозрачном фоне. |
| `beetle.png` | 384 × 384 | Портрет пещерного жука по центру на прозрачном фоне. |
| `search.png` | 64 × 64 | Лупа на прозрачном фоне. |
| `star_filled.png` | 64 × 64 | Заполненная звезда знаний на прозрачном фоне. |
| `star_empty.png` | 64 × 64 | Контур звезды знаний на прозрачном фоне. |

При отсутствии файлов экран показывает встроенные обозначения. Портреты выводятся размером `146 × 146` на карточке и `235 × 235` в записи, лупа — `45 × 45`, звёзды — `40 × 40`.
