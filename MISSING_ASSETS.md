# Недостающие ресурсы игры

## Фоны

Папка назначения — `game/images/locations/`. Рекомендуемый размер фона — `1672 × 941` пикселей, как у комнаты Найры.

### Локации, доступные сейчас

- `main_gate.png` — главные ворота.
- `training_grounds.png` — тренировочная площадка.
- `training_dungeon.png` — учебное подземелье.

### Закрытые локации карты

- `dormitory_1.png`, `dormitory_2.png`, `dormitory_3.png`, `dormitory_4.png` — общежития № 1–4.
- `library.png` — библиотека.
- `greenhouse.png` — оранжерея.
- `dining_hall.png` — столовая.
- `quest_board.png` — доска заданий.
- `bathhouse_spa.png` — баня и спа.
- `observatory.png` — обсерватория.
- `harbor.png` — гавань.
- `beach.png` — пляж.
- `bus_stop.png` — автобусная остановка.

Варианты освещения кладутся в ту же папку с суффиксами `_morning`, `_day`, `_noon`, `_evening` и `_night` перед `.png`. Подойдёт и один базовый фон. Если картинки нет, игра показывает название локации и сообщение о разработке.

## Спрайты

Игра ищет `<персонаж>_<эмоция>.png` в `game/images/characters/<персонаж>/sprites/` и её подкаталогах. Для отсутствующей эмоции используется `neutral` того же персонажа. Если нейтрального спрайта нет, имя персонажа появляется на месте спрайта.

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

### Момо — `game/images/characters/momo/sprites/basic/`

- `momo_confident.png`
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

### Монстры учебного подземелья

| Папка назначения | Файл |
| --- | --- |
| `game/images/characters/slime/sprites/` | `slime_neutral.png` |
| `game/images/characters/cave_beetle/sprites/` | `cave_beetle_neutral.png` |

## Портреты NPC для диалогов

Квадратные PNG на прозрачном фоне. Диалоговое окно вписывает их в область `250 × 250` справа.

При запуске игра находит портреты по шаблону `game/images/characters/<id>/avatars/<id>.png`. Для NPC с заданным тегом изображения (`image="<id>"`) используется этот тег. Если тег не задан, имя переменной персонажа служит ID, например `define librarian = Character("Библиотекарь")` подхватит `game/images/characters/librarian/avatars/librarian.png`.

| Папка назначения | Файл |
| --- | --- |
| `game/images/characters/momo/avatars/` | `momo.png` |
| `game/images/characters/director/avatars/` | `director.png` |
| `game/images/characters/tv_presenter/avatars/` | `tv_presenter.png` |
| `game/images/characters/instructor/avatars/` | `instructor.png` |
| `game/images/characters/merchant/avatars/` | `merchant.png` |

## Звуки

- `game/audio/sfx/door_knock.ogg` — стук в дверь директора.
- `game/audio/sfx/phone_notification.ogg` — первое сообщение Момо.

До появления файлов эти моменты проходят без звукового эффекта.

## Иконки предметов и готовки

Папка назначения — `game/images/items/small/`. Формат — PNG на прозрачном фоне, `256 × 256` пикселей, как у имеющихся иконок предметов. В ячейке инвентаря и при выборе ингредиента картинка выводится в пределах `135 × 135` пикселей.

| Файл | Предмет | Подключение |
| --- | --- | --- |
| `slime.png` | Слизь из учебного подземелья | Путь задан в каталоге предметов. |
| `energy_drink.png` | Энергетик | После добавления PNG указать путь в каталоге предметов. |

Без иконки в ячейке отображается название предмета.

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

## Уже есть в проекте

- Фоны главной площади, корпуса академии, кабинета директора, дороги к общежитиям и всех помещений общежития № 5. Для комнаты Найры есть дневной, вечерний и ночной варианты в `game/images/locations/`.
- Все эмоции Найры из сюжетного списка в `game/images/characters/nyra/sprites/`.
- `momo_affectionate.png`, `momo_awkward.png`, `momo_celebrating.png` и `momo_curious.png` в `game/images/characters/momo/sprites/basic/`.
- Спрайты незнакомки `unknown_student_laughing.png` и `unknown_student_neutral.png` в `game/images/characters/unknown_student/sprites/` и портрет `game/images/characters/unknown_student/avatars/unknown_student.png`.
- Спрайт ведущей `game/images/characters/tv_presenter/sprites/tv_presenter_neutral.png`.
- Замок карты `game/images/ui/hud/ui_lock.png` уже используется для закрытых локаций.
- Иконки хлеба, варенья и готового блюда подключены из `game/images/items/small/`: `bread.png`, `strawberry_jam.png` и `bread_with_jam.png`.
