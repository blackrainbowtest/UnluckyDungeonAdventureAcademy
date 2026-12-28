# Codex 1 — Персонажи, боевые фоны и кузница

Создай недостающие ресурсы из своей таблицы (98 файлов). Работай от корня репозитория. У трёх других агентов свои списки.

1. Проверь путь и соседние файлы с тем же именем в других форматах. Готовое пропускай. Если загрузчик явно требует другое расширение, отметь расхождение в отчёте. Не создавай дубль.
2. Используй генератор изображений и стиль готовой графики игры. Ссылки в таблице ведут к исходным описаниям. При нескольких форматах выбран один экспорт. Пометки о подключении относятся к дальнейшей интеграции.
3. Добавляй только файлы из своей таблицы. Не меняй код, документы и чужие ресурсы. Работай сериями, возобновляй с первого отсутствующего файла. Не оставляй заглушек.
4. Проверь декодирование, формат, размер, прозрачность и края каждого результата. В конце сообщи количество созданных и пропущенных файлов, оставшиеся пути и вопросы по интеграции.

## Требования

- Начни с действующих спрайтов. Для персонажей используй общий промпт, описание героя и правила экспорта из [календаря](../CHARACTER_ART_DAILY_PLAN.md). Сохраняй лицо, костюм, масштаб и линию стоп. Для Найры следуй отдельному описанию в таблице.
- Боевые фоны делай непрозрачными, 2560 × 1440, со свободным центром и ровным полом. Сохраняй камеру во всей серии одной арены.
- Иконки экипировки рисуй на прозрачном холсте 256 × 256, без рамок и текста. Соблюдай цвет редкости. Для девяти заготовок кузницы, которые пока заменяют иконки предметов, используй прозрачный WebP 512 × 512 по образцу sword_blank.webp. Имена предложены по шаблону forge_blank_art. В отчёте укажи для каждой несколько точек удара (x, y) от верхнего левого угла. Подключение в forge_blank_kind остаётся отдельной задачей.
- Для обложек книг используй прозрачные PNG 384 × 512, для мисок — 512 × 512. Для кнопок журнала нужны прозрачные PNG 256 × 256.
- Монстры и их портреты относятся к [Codex 4](CODEX_4.md). Для союзников используй шаблоны боевых поз из [строк 446–451](../MISSING_ASSETS.md#L446). Сверь недостающие сочетания с required_poses и combat_pose и перечисли дополнительные пути в отчёте. Не размножай все позы на всех героев автоматически.

## Список файлов


### `game/images/characters/aurelia/sprites/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `aurelia_cafeteria_seated.webp` | **Путь.** Сидит в столовой, расслабленная поза, руки у края стола. Это прозрачный слой на холсте 2560 × 1440. Выстави положение по действующему фону столовой, оставь стол и мебель на фоне игры. | [CHARACTER_ART_DAILY_PLAN](../CHARACTER_ART_DAILY_PLAN.md#L124), [ACADEMY_INSTRUCTORS](../ACADEMY_INSTRUCTORS.md#L16) ✅ Готово |
| `aurelia_dark_neutral.webp` | **Подключить.** Тёмная Аурелия в ночной встрече. Те же лицо и броня, плечи свободнее, взгляд прямой и вызывающий, мягкий холодный свет по краю. | [CHARACTER_ART_DAILY_PLAN](../CHARACTER_ART_DAILY_PLAN.md#L126) ✅ Готово |
| `aurelia_dark_smile.webp` | **Подключить.** Ночной разговор после знакомства. Та же поза и свет, односторонняя уверенная улыбка, чуть наклонённая голова. | [CHARACTER_ART_DAILY_PLAN](../CHARACTER_ART_DAILY_PLAN.md#L127) ✅ Готово |
| `aurelia_devout.webp` | Говорит о долге паладина, ладонь лежит поверх нагрудника, взгляд прямой, выражение убеждённое. Воодушевлённый рассказ о Свете. | [CHARACTER_ART_DAILY_PLAN](../CHARACTER_ART_DAILY_PLAN.md#L115), [MISSING_ASSETS](../MISSING_ASSETS.md#L417) ✅ Готово |
| `aurelia_healing.webp` | Исцеляет Найру, обе ладони направлены вперёд и чуть вниз, небольшой тёплый свет между пальцами, серьёзное сосредоточенное лицо. Бесплатное исцеление Найры. | [CHARACTER_ART_DAILY_PLAN](../CHARACTER_ART_DAILY_PLAN.md#L113), [MISSING_ASSETS](../MISSING_ASSETS.md#L415) ✅ Готово |
| `aurelia_holding_food_basket.webp` | Держит плетёную корзину с едой обеими руками перед собой, видно ручку и край ткани. Взгляд доброжелательный. Сбор еды для приюта. | [CHARACTER_ART_DAILY_PLAN](../CHARACTER_ART_DAILY_PLAN.md#L116), [MISSING_ASSETS](../MISSING_ASSETS.md#L418) ✅ Готово |
| `aurelia_praying.webp` | Молится Священному Свету, ладони соединены у груди, глаза прикрыты, поза ровная и спокойная. Молитва и разговор о вере. | [CHARACTER_ART_DAILY_PLAN](../CHARACTER_ART_DAILY_PLAN.md#L114), [MISSING_ASSETS](../MISSING_ASSETS.md#L416) ✅ Готово |
| `aurelia_relieved.webp` | Выдыхает с облегчением, плечи опускаются, ладонь у груди, небольшая улыбка после тревоги. Возвращение игрушки, когда девочка в безопасности. | [CHARACTER_ART_DAILY_PLAN](../CHARACTER_ART_DAILY_PLAN.md#L118), [MISSING_ASSETS](../MISSING_ASSETS.md#L420) ✅ Готово |
| `aurelia_sad.webp` | Сдержанная печаль, взгляд опущен, плечи чуть расслаблены, руки неподвижны. Известие об исчезновении девочки и возвращение после поисков. | [CHARACTER_ART_DAILY_PLAN](../CHARACTER_ART_DAILY_PLAN.md#L117), [MISSING_ASSETS](../MISSING_ASSETS.md#L419) ✅ Готово |

### `game/images/characters/ironclad/sprites/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `ironclad_inspecting_weapon.webp` | **Подключить.** Осматривает повреждённый клинок Найры перед починкой, держит за рукоять, взгляд следит за кромкой, оружие без следов огня. | [CHARACTER_ART_DAILY_PLAN](../CHARACTER_ART_DAILY_PLAN.md#L146) ✅ Готово |

### `game/images/characters/nyra/sprites/special/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `nyra_equipment.png` | Найра в полный рост, стоит прямо лицом к игроку. Прозрачный PNG без рамки и фона. Нужен запас над ушами и под ступнями. Игра вписывает рисунок в центральную область 372 × 482 px на вкладке экипировки. | [MISSING_ASSETS](../MISSING_ASSETS.md#L69) ⏭ Пропущено. Уже есть `Basic/nyra_equipment.webp` |

### `game/images/items/small/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `gear_arachnid_boots.webp` | gear arachnid boots | [MISSING_ASSETS](../MISSING_ASSETS.md#L449) ✅ Готово |
| `gear_arachnid_buckler.webp` | gear arachnid buckler | [MISSING_ASSETS](../MISSING_ASSETS.md#L449) ✅ Готово |
| `gear_arachnid_vest.webp` | gear arachnid vest | [MISSING_ASSETS](../MISSING_ASSETS.md#L449) ✅ Готово |
| `gear_azure_rapier.webp` | Тонкая рапира с синей эмалью на гарде. Синяя редкость. | [MISSING_ASSETS](../MISSING_ASSETS.md#L158) ✅ Готово |
| `gear_basalt_vest.webp` | Жилет с тёмными базальтовыми пластинами. Фиолетовая редкость. | [MISSING_ASSETS](../MISSING_ASSETS.md#L162) ✅ Готово |
| `gear_blue_legs.webp` | Поножи со вставками из синей стали. | [MISSING_ASSETS](../MISSING_ASSETS.md#L185) ✅ Готово |
| `gear_blue_shoulders.webp` | Стальные наплечники с кристаллическими накладками. | [MISSING_ASSETS](../MISSING_ASSETS.md#L186) ✅ Готово |
| `gear_blue_vest.webp` | Жилет с синими стальными пластинами. | [MISSING_ASSETS](../MISSING_ASSETS.md#L184) ✅ Готово |
| `gear_bronze_charm.webp` | Янтарный оберег в бронзовой оправе. | [MISSING_ASSETS](../MISSING_ASSETS.md#L176) ✅ Готово |
| `gear_bronze_helm.webp` | Бронзовый шлем с узкой прорезью. Зелёная редкость. | [MISSING_ASSETS](../MISSING_ASSETS.md#L154) ✅ Готово |
| `gear_bronze_ring.webp` | Широкое бронзовое кольцо с янтарём. | [MISSING_ASSETS](../MISSING_ASSETS.md#L177) ✅ Готово |
| `gear_bronze_shoulders.webp` | Пара широких наплечников на кожаных ремнях. | [MISSING_ASSETS](../MISSING_ASSETS.md#L182) ✅ Готово |
| `gear_bronze_sword.webp` | Бронзовый меч с широкой гардой. | [MISSING_ASSETS](../MISSING_ASSETS.md#L175) ✅ Готово |
| `gear_bronze_vest.webp` | Льняной жилет с бронзовыми пластинами. | [MISSING_ASSETS](../MISSING_ASSETS.md#L180) ✅ Готово |
| `gear_darksteel_rapier.webp` | Тёмная рапира со светлой мифриловой кромкой. | [MISSING_ASSETS](../MISSING_ASSETS.md#L187) ✅ Готово |
| `gear_echo_ring.webp` | Тёмное кольцо со светящейся зелёной полосой внутри. Золотая редкость. | [MISSING_ASSETS](../MISSING_ASSETS.md#L169) ✅ Готово |
| `gear_ember_amulet.webp` | Амулет с тлеющим углём в металлической клетке. Фиолетовая редкость. | [MISSING_ASSETS](../MISSING_ASSETS.md#L163) ✅ Готово |
| `gear_ember_ring.webp` | Мифриловое кольцо с рубином, светящимся как уголёк. | [MISSING_ASSETS](../MISSING_ASSETS.md#L189) ✅ Готово |
| `gear_guild_fists.webp` | gear guild fists | [MISSING_ASSETS](../MISSING_ASSETS.md#L449) ✅ Готово |
| `gear_guild_guard.webp` | gear guild guard | [MISSING_ASSETS](../MISSING_ASSETS.md#L449) ✅ Готово |
| `gear_guild_torch.webp` | gear guild torch | [MISSING_ASSETS](../MISSING_ASSETS.md#L449) ✅ Готово |
| `gear_hunters_gloves.webp` | Перчатки из мягкой кожи с широкими манжетами. Зелёная редкость. | [MISSING_ASSETS](../MISSING_ASSETS.md#L157) ✅ Готово |
| `gear_leather_legs.webp` | Кожаные поножи с усиленными коленями. | [MISSING_ASSETS](../MISSING_ASSETS.md#L181) ✅ Готово |
| `gear_leather_pack.webp` | Кожаный рюкзак на прочных ремнях. | [MISSING_ASSETS](../MISSING_ASSETS.md#L179) ✅ Готово |
| `gear_moonweave_cloak.webp` | Сложенный плащ с серебряной тесьмой и лунным отливом. | [MISSING_ASSETS](../MISSING_ASSETS.md#L188) ✅ Готово |
| `gear_moonweave_legs.webp` | Поножи из переливающейся ткани с гибкими вставками. Фиолетовая редкость. | [MISSING_ASSETS](../MISSING_ASSETS.md#L164) ✅ Готово |
| `gear_nightmantle.webp` | Сложенная полупрозрачная мантия с дымчатым краем. Золотая редкость. | [MISSING_ASSETS](../MISSING_ASSETS.md#L168) ✅ Готово |
| `gear_obsidian_shoulders.webp` | Пара чёрных обсидиановых наплечников с гранёной кромкой. Фиолетовая редкость. | [MISSING_ASSETS](../MISSING_ASSETS.md#L165) ✅ Готово |
| `gear_prospectors_pack.webp` | Рюкзак старателя с мягкими ремнями и наружными карманами. Синяя редкость. | [MISSING_ASSETS](../MISSING_ASSETS.md#L161) ✅ Готово |
| `gear_quartz_charm.webp` | Оберег с ледяным кварцем в серебряной проволоке. | [MISSING_ASSETS](../MISSING_ASSETS.md#L183) ✅ Готово |
| `gear_quiet_prayer.png` | Иконка Венца тихой молитвы. | [MISSING_ASSETS](../MISSING_ASSETS.md#L424) ✅ Готово |
| `gear_ranger_boots.webp` | Кожаные сапоги следопыта с цепкой подошвой. Зелёная редкость. | [MISSING_ASSETS](../MISSING_ASSETS.md#L155) ✅ Готово |
| `gear_ranger_cloak.webp` | Сложенный плащ следопыта с плотной тихой подкладкой. | [MISSING_ASSETS](../MISSING_ASSETS.md#L178) ✅ Готово |
| `gear_sapphire_ring.webp` | Серебряное кольцо с крупным синим сапфиром. Синяя редкость. | [MISSING_ASSETS](../MISSING_ASSETS.md#L159) ✅ Готово |
| `gear_silver_buckler.webp` | Круглый щит с серебряной накладкой. Зелёная редкость. | [MISSING_ASSETS](../MISSING_ASSETS.md#L156) ✅ Готово |
| `gear_starblade.webp` | Светлый клинок со светящейся линией вдоль лезвия. Золотая редкость. | [MISSING_ASSETS](../MISSING_ASSETS.md#L166) ✅ Готово |
| `gear_suncrest_amulet.webp` | Золотой круглый амулет в форме солнечного венца. Золотая редкость. | [MISSING_ASSETS](../MISSING_ASSETS.md#L167) ✅ Готово |
| `gear_watch_cloak.webp` | Сложенный плащ дозорного с двойной подкладкой. Синяя редкость. | [MISSING_ASSETS](../MISSING_ASSETS.md#L160) ✅ Готово |

### `game/images/locations/battle/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `academy_arena.png` | Арена. Песчаная площадка и дальние трибуны без фигур. · Низкий | [MISSING_ASSETS](../MISSING_ASSETS.md#L324) ✅ Готово |

### `game/images/locations/battle/academy_arena/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `academy_arena_day.webp` | Боевая площадка — арена академии, свободный центр под бойцов · день | — ✅ Готово |
| `academy_arena_evening.webp` | Боевая площадка — арена академии, свободный центр под бойцов · вечер | — ✅ Готово |
| `academy_arena_morning.webp` | Боевая площадка — арена академии, свободный центр под бойцов · рассвет | — ✅ Готово |
| `academy_arena_night.webp` | Боевая площадка — арена академии, свободный центр под бойцов · ночь | — ✅ Готово |

### `game/images/locations/battle/beginner_forest_edge/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `beginner_forest_edge_day.webp` | Боевая площадка — опушка Леса новичков, свободный центр под бойцов · день | — ✅ Готово |
| `beginner_forest_edge_evening.webp` | Боевая площадка — опушка Леса новичков, свободный центр под бойцов · вечер | — ✅ Готово |
| `beginner_forest_edge_morning.webp` | Боевая площадка — опушка Леса новичков, свободный центр под бойцов · рассвет | — ✅ Готово |
| `beginner_forest_edge_night.webp` | Боевая площадка — опушка Леса новичков, свободный центр под бойцов · ночь | — ✅ Готово |

### `game/images/locations/battle/beginner_forest_stream/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `beginner_forest_stream_day.webp` | Боевая площадка — берег ручья, свободный центр под бойцов · день | — ✅ Готово |
| `beginner_forest_stream_evening.webp` | Боевая площадка — берег ручья, свободный центр под бойцов · вечер | — ✅ Готово |
| `beginner_forest_stream_morning.webp` | Боевая площадка — берег ручья, свободный центр под бойцов · рассвет | — ✅ Готово |
| `beginner_forest_stream_night.webp` | Боевая площадка — берег ручья, свободный центр под бойцов · ночь | — ✅ Готово |

### `game/images/locations/battle/beginner_spider_hollow/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `beginner_spider_hollow.webp` | Боевая площадка — Паучья ложбина, свободный центр под бойцов | — ✅ Готово |

### `game/images/locations/battle/beginner_watchpost/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `beginner_watchpost_day.webp` | Боевая площадка — лесная сторожка, свободный центр под бойцов · день | — ✅ Готово |
| `beginner_watchpost_evening.webp` | Боевая площадка — лесная сторожка, свободный центр под бойцов · вечер | — ✅ Готово |
| `beginner_watchpost_morning.webp` | Боевая площадка — лесная сторожка, свободный центр под бойцов · рассвет | — ✅ Готово |
| `beginner_watchpost_night.webp` | Боевая площадка — лесная сторожка, свободный центр под бойцов · ночь | — ✅ Готово |

### `game/images/locations/battle/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `boss_room.png` | Зал босса. Просторная площадка, дальний свод и акцентный свет. · Высокий | [MISSING_ASSETS](../MISSING_ASSETS.md#L322) ✅ Готово |

### `game/images/locations/battle/boss_room/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `boss_room.webp` | Боевая площадка — зал босса, свободный центр под бойцов | — ✅ Готово |

### `game/images/locations/battle/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `cave.png` | Начальная пещера. Каменное дно, своды и кристаллы вдоль стен. · Высокий | [MISSING_ASSETS](../MISSING_ASSETS.md#L321) ✅ Готово |

### `game/images/locations/battle/cave/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `cave.webp` | Боевая площадка — пещера, свободный центр под бойцов | — ✅ Готово |

### `game/images/locations/battle/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `forest.png` | Лесные бои. Поляна с деревьями по дальнему и боковым краям. · Низкий | [MISSING_ASSETS](../MISSING_ASSETS.md#L323) ✅ Готово |

### `game/images/locations/battle/forest/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `forest_day.webp` | Боевая площадка — лесная поляна, свободный центр под бойцов · день | — ✅ Готово |
| `forest_evening.webp` | Боевая площадка — лесная поляна, свободный центр под бойцов · вечер | — ✅ Готово |
| `forest_morning.webp` | Боевая площадка — лесная поляна, свободный центр под бойцов · рассвет | — ✅ Готово |
| `forest_night.webp` | Боевая площадка — лесная поляна, свободный центр под бойцов · ночь | — ✅ Готово |

### `game/images/locations/battle/sewer_corridor/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `sewer_corridor.webp` | Боевая площадка — канализация, свободный центр под бойцов | — ✅ Готово |

### `game/images/locations/battle/sewer_weaver_nest/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `sewer_weaver_nest.webp` | Боевая площадка — гнездо Ткачихи, свободный центр под бойцов | — ✅ Готово |

### `game/images/locations/battle/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `stone_dungeon.png` | Учебное подземелье. Ровный каменный пол, стены и факелы по краям. · Высокий | [MISSING_ASSETS](../MISSING_ASSETS.md#L320) ✅ Готово |

### `game/images/locations/battle/stone_dungeon/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `stone_dungeon.webp` | Боевая площадка — учебное подземелье, свободный центр под бойцов | — ✅ Готово |

### `game/images/ui/books/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `book_01.png` | Обложка первой стартовой книги. · Название выводит интерфейс. Четыре книги должны различаться в списке. | [MISSING_ASSETS](../MISSING_ASSETS.md#L394) ✅ Готово |
| `book_02.png` | Обложка второй стартовой книги. · Тот же формат и ракурс, что у первой. | [MISSING_ASSETS](../MISSING_ASSETS.md#L395) ✅ Готово |
| `book_03.png` | Обложка третьей стартовой книги. · Тот же формат и ракурс, что у первой. | [MISSING_ASSETS](../MISSING_ASSETS.md#L396) ✅ Готово |
| `book_04.png` | Обложка четвёртой стартовой книги. · Тот же формат и ракурс, что у первой. | [MISSING_ASSETS](../MISSING_ASSETS.md#L397) ✅ Готово |

### `game/images/ui/forge/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `amulet_blank.webp` | Заготовка для кузницы, амулет (предложенное имя) · Точки удара от верхнего левого угла (180,285), (260,310), (320,260) | — ✅ Готово |
| `bag_blank.webp` | Заготовка для кузницы, сумка (предложенное имя) · Точки удара от верхнего левого угла (130,190), (256,270), (380,340) | — ✅ Готово |
| `boots_blank.webp` | Заготовка для кузницы, обувь (предложенное имя) · Точки удара от верхнего левого угла (130,300), (315,200), (327,380) | — ✅ Готово |
| `cloak_blank.webp` | Заготовка для кузницы, плащ (предложенное имя) · Точки удара от верхнего левого угла (115,295), (251,230), (355,345) | — ✅ Готово |
| `gloves_blank.webp` | Заготовка для кузницы, перчатки (предложенное имя) · Точки удара от верхнего левого угла (125,195), (350,190), (342,340) | — ✅ Готово |
| `greaves_blank.webp` | Заготовка для кузницы, поножи (предложенное имя) · Точки удара от верхнего левого угла (150,118), (360,142), (142,310) | — ✅ Готово |
| `ring_blank.webp` | Заготовка для кузницы, кольцо (предложенное имя) · Точки удара от верхнего левого угла (135,175), (245,120), (355,145) | — ✅ Готово |
| `shield_blank.webp` | Заготовка для кузницы, щит (предложенное имя) · Точки удара от верхнего левого угла (135,160), (255,240), (330,305) | — ✅ Готово |
| `shoulders_blank.webp` | Заготовка для кузницы, наплечники (предложенное имя) · Точки удара от верхнего левого угла (121,231), (355,180), (392,268) | — ✅ Готово |

### `game/images/ui/hud/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `hud_quests.png` | Журнал или свиток заданий для верхней панели. | [MISSING_ASSETS](../MISSING_ASSETS.md#L93) ✅ Готово |
| `hud_quests_hover.png` | Подсвеченный кадр той же иконки. | [MISSING_ASSETS](../MISSING_ASSETS.md#L94) ✅ Готово |

### `game/images/ui/minigames/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `cookie_bowl_covered.png` | Перевёрнутая миска, скрывающая место под ней. · Один PNG с прозрачным фоном для всех трёх кликабельных позиций. До выбора позиции выглядят одинаково. | [MISSING_ASSETS](../MISSING_ASSETS.md#L405) ✅ Готово |
| `cookie_bowl_empty.png` | Поднятая миска, под которой пусто. · Прозрачный PNG. Тот же холст и якорь, что у закрытого состояния. | [MISSING_ASSETS](../MISSING_ASSETS.md#L406) ✅ Готово |
| `cookie_bowl_revealed.png` | Поднятая миска с видимым печеньем под ней. · Прозрачный PNG. Тот же холст и якорь, что у закрытого состояния. | [MISSING_ASSETS](../MISSING_ASSETS.md#L407) ✅ Готово |
