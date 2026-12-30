# Недостающая графика

## Приоритет первой главы

Риот и Лирисса уже доступны для найма. Для каждой нужны 26 боевых WebP с прозрачностью. Взять имена из `game/images/characters/nyra/sprites/combat/`, заменить префикс nyra_ на riot_ или lirissa_ и положить в соответствующий каталог sprites/combat. Сохранить масштаб и опорную точку Найры. Сейчас в обоих каталогах нет кадров.

В наличии 26 кадров Эмбертейл и 22 кадра Вишапа. Все 70 файлов из прежнего календаря персонажей найдены. Визуальную приёмку поз, прозрачности, кадрирования, аватаров и сюжетного реквизита провести в игре. Вызовы 12 иллюстраций и восемь боевых площадок подключены.

## Ранее проверенные ресурсы

Список ниже составлен на c65aa2bb. Резерв не включён в текущую очередь.

Все четыре изображения обысканных объектов добавлены.

## Враги и энциклопедия

У всех 24 видов есть полноразмерный кадр и портрет. У летучей мыши используется цикл полёта. При поиске спрайтов жука ключ `beetle` преобразуется в `cave_beetle`.

### Сначала проверить подключение готовых изображений

У мыши и жука рисунки атаки лежат в `sprites/cave_bat_attack.png` и `sprites/cave_beetle_attack.png` внутри папки соответствующего существа. [Боевой экран](../../game/features/combat/squad_battle_screen.rpy#L31) запрашивает `sprites/combat/<id>_combat_attack.webp`. При отсутствии такого файла видна обычная стойка. Перед повторной отрисовкой стоит подключить существующие PNG. Для защиты жука также есть `cave_beetle_guard.png`.

### Резерв для будущих способностей

Эти файлы отсутствуют, но их не следует генерировать автоматически. Сначала подтвердите действие в [логике боя](../../game/features/combat/squad_combat.rpy) и выбор кадра в [combat_pose](../../game/features/combat/squad_battle_screen.rpy). Наличие файла само по себе не даёт монстру способности. Сохраняйте прозрачность, размер холста и точку опоры базовой стойки. Новые боевые кадры направлены вправо. Дымку и фоновые эффекты храните отдельно.

#### `game/images/characters/acid_centipede/sprites/combat/`

| Файл | Поза |
| --- | --- |
| `acid_centipede_combat_fast_attack.webp` | Быстрая атака |
| `acid_centipede_combat_critical.webp` | Критическое попадание |
| `acid_centipede_combat_defend.webp` | Блок |
| `acid_centipede_combat_entangled.webp` | Захват щупальцами |
| `acid_centipede_combat_buff.webp` | Усиление |
| `acid_centipede_combat_cast_magic.webp` | Заклинание |
| `acid_centipede_combat_heal.webp` | Лечение |

#### `game/images/characters/basalt_construct/sprites/combat/`

| Файл | Поза |
| --- | --- |
| `basalt_construct_combat_fast_attack.webp` | Быстрая атака |
| `basalt_construct_combat_critical.webp` | Критическое попадание |
| `basalt_construct_combat_defend.webp` | Блок |
| `basalt_construct_combat_entangled.webp` | Захват щупальцами |
| `basalt_construct_combat_buff.webp` | Усиление |
| `basalt_construct_combat_cast_magic.webp` | Заклинание |
| `basalt_construct_combat_heal.webp` | Лечение |

#### `game/images/characters/cave_moth/sprites/combat/`

| Файл | Поза |
| --- | --- |
| `cave_moth_combat_fast_attack.webp` | Быстрая атака |
| `cave_moth_combat_heavy_attack.webp` | Тяжёлый удар |
| `cave_moth_combat_critical.webp` | Критическое попадание |
| `cave_moth_combat_defend.webp` | Блок |
| `cave_moth_combat_entangled.webp` | Захват щупальцами |
| `cave_moth_combat_buff.webp` | Усиление |
| `cave_moth_combat_skill.webp` | Особый приём |
| `cave_moth_combat_heal.webp` | Лечение |

#### `game/images/characters/ember_lizard/sprites/combat/`

| Файл | Поза |
| --- | --- |
| `ember_lizard_combat_fast_attack.webp` | Быстрая атака |
| `ember_lizard_combat_heavy_attack.webp` | Тяжёлый удар |
| `ember_lizard_combat_critical.webp` | Критическое попадание |
| `ember_lizard_combat_defend.webp` | Блок |
| `ember_lizard_combat_entangled.webp` | Захват щупальцами |
| `ember_lizard_combat_buff.webp` | Усиление |
| `ember_lizard_combat_skill.webp` | Особый приём |
| `ember_lizard_combat_cast_magic.webp` | Заклинание |
| `ember_lizard_combat_heal.webp` | Лечение |

#### `game/images/characters/forest_queen/sprites/combat/`

| Файл | Поза |
| --- | --- |
| `forest_queen_combat_fast_attack.webp` | Быстрая атака |
| `forest_queen_combat_heavy_attack.webp` | Тяжёлый удар |
| `forest_queen_combat_critical.webp` | Критическое попадание |
| `forest_queen_combat_defend.webp` | Блок |
| `forest_queen_combat_entangled.webp` | Захват щупальцами |
| `forest_queen_combat_skill.webp` | Особый приём |
| `forest_queen_combat_cast_magic.webp` | Заклинание |
| `forest_queen_combat_heal.webp` | Лечение |

#### `game/images/characters/sewer_weaver/sprites/combat/`

| Файл | Поза |
| --- | --- |
| `sewer_weaver_combat_fast_attack.webp` | Быстрая атака |
| `sewer_weaver_combat_critical.webp` | Критическое попадание |
| `sewer_weaver_combat_defend.webp` | Блок |
| `sewer_weaver_combat_entangled.webp` | Захват щупальцами |
| `sewer_weaver_combat_buff.webp` | Усиление |
| `sewer_weaver_combat_cast_magic.webp` | Заклинание |
| `sewer_weaver_combat_heal.webp` | Лечение |

#### `game/images/characters/silk_spider/sprites/combat/`

| Файл | Поза |
| --- | --- |
| `silk_spider_combat_fast_attack.webp` | Быстрая атака |
| `silk_spider_combat_heavy_attack.webp` | Тяжёлый удар |
| `silk_spider_combat_critical.webp` | Критическое попадание |
| `silk_spider_combat_defend.webp` | Блок |
| `silk_spider_combat_entangled.webp` | Захват щупальцами |
| `silk_spider_combat_buff.webp` | Усиление |
| `silk_spider_combat_skill.webp` | Особый приём |
| `silk_spider_combat_cast_magic.webp` | Заклинание |
| `silk_spider_combat_heal.webp` | Лечение |

#### `game/images/characters/venom_spider/sprites/combat/`

| Файл | Поза |
| --- | --- |
| `venom_spider_combat_fast_attack.webp` | Быстрая атака |
| `venom_spider_combat_heavy_attack.webp` | Тяжёлый удар |
| `venom_spider_combat_critical.webp` | Критическое попадание |
| `venom_spider_combat_defend.webp` | Блок |
| `venom_spider_combat_entangled.webp` | Захват щупальцами |
| `venom_spider_combat_buff.webp` | Усиление |
| `venom_spider_combat_skill.webp` | Особый приём |
| `venom_spider_combat_cast_magic.webp` | Заклинание |
| `venom_spider_combat_heal.webp` | Лечение |

## Что исключено из очереди

- Заморозка от [экипировки](../../game/features/equipment/power.rpy#L388) исключает боссов и роль `guardian`. В резерв не включены кадры заморозки Каменного стража, Вишапа, базальтового голема, Ткачихи стоков и королевы пауков. У Аурелии иммунитет к паутине и щупальцам.
- В [главном меню](../../game/screens.rpy#L604) используется `game/gui/main_menu/background.webp`. Старая настройка `gui/main_menu.png` не требует заказа нового фона. Для подтверждения доступен `game/gui/frame.webp`.
- [Фоны локаций](../../game/world/academy.rpy#L31) допускают PNG и WebP, а также варианты времени суток. Компас Момо подключён через существующий PNG. Дубли в других форматах не нужны.
- Все явно обязательные позы реестра найдены. У Лириэль есть семь поз. Телевизионные кадры, рамка телефона, компас и изображения из прежнего списка эмоций уже есть в проекте.
- В каталогах ингредиентов, блюд, материалов, снаряжения и тоников не обнаружено пропущенных иконок по проверенным именам. Общие значки для свитков и эссенций не требуют отдельных файлов.
