# Недостающая графика

Сверка ветки `refactor/character-registry` на `c65aa2bb`. В первую очередь нужны **5 изображений**. Ещё 4 заменяются средствами интерфейса. Ниже отдельно перечислены 64 резервных кадра, для которых сейчас нет соответствующих действий у конкретных противников.

Использованы файлы из индекса Git и статические ссылки в коде, включая каталоги предметов, шаблоны имён, варианты времени суток и запасные изображения. Игра не запускалась. Внешний вид и содержимое файлов здесь не оцениваются. Когда рисунок добавлен, удалите его строку из очереди.

## Текущие сцены и магазин

| Путь от корня проекта | Что нарисовать | Где видно отсутствие |
| --- | --- | --- |
| `game/images/ui/alchemy/mortar.webp` | Ступка с пестиком | Лавка Морвель |
| `game/images/ui/alchemy/cauldron.webp` | Медный котелок | Лавка Морвель |
| `game/images/ui/alchemy/retort.webp` | Стеклянная реторта | Лавка Морвель |
| `game/images/ui/alchemy/condenser.webp` | Лунный конденсатор | Лавка Морвель |
| `game/images/events/nyra_shower.webp` | Найра в душевой. Можно показать силуэт за матовым стеклом | Вставка на 3,4 секунды сейчас показывает чёрный экран, если файла нет |

Для [инструментов](../../game/features/crafting/masters.rpy#L3) подойдут прозрачные квадратные WebP 256 × 256 в стиле кузнечных инструментов, без рамки и текста. [Магазин](../../game/features/economy/shop_screen.rpy#L242) добавляет фон редкости сам. Для [вставки](../../game/world/rest_controller.rpy#L94) подойдёт 2560 × 1440. Она используется и для утренней сцены после логова пауков.

## Необязательные варианты после обыска

Папка `game/images/ui/dungeon_findings/`. [Поиск изображения](../../game/features/dungeons/cave_exploration.rpy#L134) при отсутствии отдельного файла обесцвечивает исходник и снижает непрозрачность. Значок обыска добавляет экран.

| Файл | Вид после обыска |
| --- | --- |
| `coin_purse_empty.webp` | Открытый пустой кошель |
| `travelers_skeleton_empty.webp` | Обысканный скелет путника |
| `trapped_bundle_empty.webp` | Развязанный свёрток |
| `niche_empty.webp` | Пустая ниша, общая для зелий здоровья и маны |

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
