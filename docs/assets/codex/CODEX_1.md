# Codex 1 — Персонажи, противники, боевые фоны и кузница

Создай недостающие ресурсы из своей таблицы (122 файлов). Работай от корня репозитория. У двух других агентов свои списки.

1. Проверь путь и соседние файлы с тем же именем в других форматах. Готовое пропускай. Если загрузчик явно требует другое расширение, отметь расхождение в отчёте. Не создавай дубль.
2. Используй генератор изображений и стиль готовой графики игры. Ссылки в таблице ведут к исходным описаниям. При нескольких форматах выбран один экспорт. Пометки о подключении относятся к дальнейшей интеграции.
3. Добавляй только файлы из своей таблицы. Не меняй код, документы и чужие ресурсы. Работай сериями, возобновляй с первого отсутствующего файла. Не оставляй заглушек.
4. Проверь декодирование, формат, размер, прозрачность и края каждого результата. В конце сообщи количество созданных и пропущенных файлов, оставшиеся пути и вопросы по интеграции.

## Требования

- Начни с действующих спрайтов. Для персонажей используй общий промпт, описание героя и правила экспорта из [календаря](../CHARACTER_ART_DAILY_PLAN.md). Сохраняй лицо, костюм, масштаб и линию стоп. Для инструкторов нужен полный рост на прозрачном холсте 1024 × 1536. Для Найры следуй отдельному описанию в таблице.
- Сверь боевые позы и портреты с [требованиями к врагам](../MISSING_ASSETS.md#L9). Для портрета сохрани детали боевого образа. Боевые фоны делай непрозрачными, 2560 × 1440, со свободным центром и ровным полом. Сохраняй камеру во всей серии одной арены.
- Иконки экипировки рисуй на прозрачном холсте 256 × 256, без рамок и текста. Соблюдай цвет редкости. Для девяти заготовок кузницы используй прозрачный WebP 512 × 512 по образцу sword_blank.webp. Имена предложены по шаблону forge_blank_art. В отчёте укажи для каждой несколько точек удара (x, y) от верхнего левого угла. Подключение в forge_blank_kind остаётся отдельной задачей.
- Для обложек книг используй прозрачные PNG 384 × 512, для мисок — 512 × 512. Для кнопок журнала нужны прозрачные PNG 256 × 256.
- Тебе также принадлежат шаблоны боевых поз из [строк 446–451](../MISSING_ASSETS.md#L446). Сверь недостающие сочетания с required_poses и combat_pose и перечисли дополнительные пути в отчёте. Не размножай все позы на всех героев автоматически.

## Список файлов


### `game/images/characters/acid_centipede/sprites/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `acid_centipede_part_broken.png` | Крупная передняя ходильная нога обломана у сустава, передняя часть тела наклонена вниз. | [MISSING_ASSETS](../MISSING_ASSETS.md#L46) |

### `game/images/characters/ash_salamander/sprites/combat/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `ash_salamander_combat.png` | Весь противник в боевой стойке. | [MISSING_ASSETS](../MISSING_ASSETS.md#L29) |

### `game/images/characters/aurelia/sprites/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `aurelia_cafeteria_seated.webp` | **Путь.** Сидит в столовой, расслабленная поза, руки у края стола. Это прозрачный слой на холсте 2560 × 1440. Выстави положение по действующему фону столовой, оставь стол и мебель на фоне игры. | [CHARACTER_ART_DAILY_PLAN](../CHARACTER_ART_DAILY_PLAN.md#L124), [ACADEMY_INSTRUCTORS](../ACADEMY_INSTRUCTORS.md#L16) |
| `aurelia_dark_neutral.webp` | **Подключить.** Тёмная Аурелия в ночной встрече. Те же лицо и броня, плечи свободнее, взгляд прямой и вызывающий, мягкий холодный свет по краю. | [CHARACTER_ART_DAILY_PLAN](../CHARACTER_ART_DAILY_PLAN.md#L126) |
| `aurelia_dark_smile.webp` | **Подключить.** Ночной разговор после знакомства. Та же поза и свет, односторонняя уверенная улыбка, чуть наклонённая голова. | [CHARACTER_ART_DAILY_PLAN](../CHARACTER_ART_DAILY_PLAN.md#L127) |
| `aurelia_devout.webp` | Говорит о долге паладина, ладонь лежит поверх нагрудника, взгляд прямой, выражение убеждённое. Воодушевлённый рассказ о Свете. | [CHARACTER_ART_DAILY_PLAN](../CHARACTER_ART_DAILY_PLAN.md#L115), [MISSING_ASSETS](../MISSING_ASSETS.md#L417) |
| `aurelia_healing.webp` | Исцеляет Найру, обе ладони направлены вперёд и чуть вниз, небольшой тёплый свет между пальцами, серьёзное сосредоточенное лицо. Бесплатное исцеление Найры. | [CHARACTER_ART_DAILY_PLAN](../CHARACTER_ART_DAILY_PLAN.md#L113), [MISSING_ASSETS](../MISSING_ASSETS.md#L415) |
| `aurelia_holding_food_basket.webp` | Держит плетёную корзину с едой обеими руками перед собой, видно ручку и край ткани. Взгляд доброжелательный. Сбор еды для приюта. | [CHARACTER_ART_DAILY_PLAN](../CHARACTER_ART_DAILY_PLAN.md#L116), [MISSING_ASSETS](../MISSING_ASSETS.md#L418) |
| `aurelia_praying.webp` | Молится Священному Свету, ладони соединены у груди, глаза прикрыты, поза ровная и спокойная. Молитва и разговор о вере. | [CHARACTER_ART_DAILY_PLAN](../CHARACTER_ART_DAILY_PLAN.md#L114), [MISSING_ASSETS](../MISSING_ASSETS.md#L416) |
| `aurelia_relieved.webp` | Выдыхает с облегчением, плечи опускаются, ладонь у груди, небольшая улыбка после тревоги. Возвращение игрушки, когда девочка в безопасности. | [CHARACTER_ART_DAILY_PLAN](../CHARACTER_ART_DAILY_PLAN.md#L118), [MISSING_ASSETS](../MISSING_ASSETS.md#L420) |
| `aurelia_sad.webp` | Сдержанная печаль, взгляд опущен, плечи чуть расслаблены, руки неподвижны. Известие об исчезновении девочки и возвращение после поисков. | [CHARACTER_ART_DAILY_PLAN](../CHARACTER_ART_DAILY_PLAN.md#L117), [MISSING_ASSETS](../MISSING_ASSETS.md#L419) |

### `game/images/characters/basalt_construct/sprites/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `basalt_construct_part_broken.png` | Одна нога с расколотой пластиной у колена, голем переносит вес на целую ногу. | [MISSING_ASSETS](../MISSING_ASSETS.md#L45) |

### `game/images/characters/basalt_construct/sprites/combat/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `basalt_construct_combat.png` | Весь противник в боевой стойке. | [MISSING_ASSETS](../MISSING_ASSETS.md#L20) |

### `game/images/characters/cave_bat/sprites/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `cave_bat_attack.png` | Мышь подаёт морду и лапы вперёд, чуть складывает крылья для броска. | [MISSING_ASSETS](../MISSING_ASSETS.md#L39) |

### `game/images/characters/cave_beetle/sprites/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `cave_beetle_attack.png` | Жук выдвигает голову вперёд, разводит челюсти, передние лапы согнуты для выпада. | [MISSING_ASSETS](../MISSING_ASSETS.md#L41) |
| `cave_beetle_guard.png` | Жук слегка поджимает лапы и закрывает голову передним краем синего панциря. Кадр рассчитан на будущую механику защиты. | [MISSING_ASSETS](../MISSING_ASSETS.md#L42) |

### `game/images/characters/cave_mimic/sprites/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `cave_mimic_reveal.png` | Крышка резко откидывается, из тёмного сундука выступают зубы и кончик языка. Положение основания сундука сохраняется. | [MISSING_ASSETS](../MISSING_ASSETS.md#L43) |

### `game/images/characters/crystal_crab/sprites/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `crystal_crab_part_broken.png` | Крупная клешня повреждена, на месте облома кварцевые осколки. Малая клешня и корпус сохраняют вид нейтрального спрайта. | [MISSING_ASSETS](../MISSING_ASSETS.md#L44) |

### `game/images/characters/forest_queen/sprites/combat/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `forest_queen_combat.webp` | Боевой спрайт forest_queen | [MISSING_ASSETS](../MISSING_ASSETS.md#L451) |

### `game/images/characters/instructors/alchemy/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `neutral.png` | Алхимия · Тавин, заяц, мужчина. Закатанные рукава, закрытый фартук, гербарный лист и складная лупа. | [ACADEMY_INSTRUCTORS](../ACADEMY_INSTRUCTORS.md#L10) |

### `game/images/characters/instructors/combat/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `neutral.png` | Боевая подготовка · Мира, человек, женщина. Короткая куртка, наручи, деревянная учебная сабля в ножнах. | [ACADEMY_INSTRUCTORS](../ACADEMY_INSTRUCTORS.md#L11) |

### `game/images/characters/instructors/history/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `neutral.png` | История академии · Леон, рысь, мужчина. Круглые очки, тёмно-зелёный пиджак, папка со старыми картами. | [ACADEMY_INSTRUCTORS](../ACADEMY_INSTRUCTORS.md#L12) |

### `game/images/characters/instructors/magic/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `neutral.png` | Основы магии · Селена, человек, женщина. Мантия цвета индиго, собранные волосы, маленький белый огонёк над ладонью. | [ACADEMY_INSTRUCTORS](../ACADEMY_INSTRUCTORS.md#L8) |

### `game/images/characters/instructors/monsters/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `neutral.png` | Монстроведение · Рута, барсучиха, женщина. Рабочий жилет, лупа на шнуре, альбом с зарисовками следов. | [ACADEMY_INSTRUCTORS](../ACADEMY_INSTRUCTORS.md#L9) |

### `game/images/characters/instructors/orientation/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `neutral.png` | Ориентирование · Ивар, человек, мужчина. Короткий дорожный плащ, планшет с картой, мел и жетоны меток на поясе. | [ACADEMY_INSTRUCTORS](../ACADEMY_INSTRUCTORS.md#L7) |

### `game/images/characters/ironclad/sprites/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `ironclad_inspecting_weapon.webp` | **Подключить.** Осматривает повреждённый клинок Найры перед починкой, держит за рукоять, взгляд следит за кромкой, оружие без следов огня. | [CHARACTER_ART_DAILY_PLAN](../CHARACTER_ART_DAILY_PLAN.md#L146) |

### `game/images/characters/nyra/sprites/special/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `nyra_equipment.png` | Найра в полный рост, стоит прямо лицом к игроку. Прозрачный PNG без рамки и фона. Нужен запас над ушами и под ступнями. Игра вписывает рисунок в центральную область 372 × 482 px на вкладке экипировки. | [MISSING_ASSETS](../MISSING_ASSETS.md#L69) |

### `game/images/characters/sewer_weaver/sprites/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `sewer_weaver_neutral.png` | Облик босса с человеческим торсом и паучьими лапами. | [MISSING_ASSETS](../MISSING_ASSETS.md#L421) |

### `game/images/characters/silk_spider/sprites/combat/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `silk_spider_combat.webp` | Боевой спрайт silk_spider | [MISSING_ASSETS](../MISSING_ASSETS.md#L451) |

### `game/images/characters/slime/sprites/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `slime_windup.png` | Бирюзовое тело сплющено и собрано к центру перед прыжком, глаза напряжённо прищурены. | [MISSING_ASSETS](../MISSING_ASSETS.md#L40) |

### `game/images/characters/stone_guardian/sprites/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `stone_guardian_windup.png` | Страж поднимает целый кулак над плечом перед тяжёлым ударом. Каменные стопы остаются на тех же местах. | [MISSING_ASSETS](../MISSING_ASSETS.md#L38) |

### `game/images/items/small/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `gear_arachnid_boots.webp` | gear arachnid boots | [MISSING_ASSETS](../MISSING_ASSETS.md#L449) |
| `gear_arachnid_buckler.webp` | gear arachnid buckler | [MISSING_ASSETS](../MISSING_ASSETS.md#L449) |
| `gear_arachnid_vest.webp` | gear arachnid vest | [MISSING_ASSETS](../MISSING_ASSETS.md#L449) |
| `gear_azure_rapier.webp` | Тонкая рапира с синей эмалью на гарде. Синяя редкость. | [MISSING_ICONS](../MISSING_ICONS.md#L54), [MISSING_ASSETS](../MISSING_ASSETS.md#L158) |
| `gear_basalt_vest.webp` | Жилет с тёмными базальтовыми пластинами. Фиолетовая редкость. | [MISSING_ICONS](../MISSING_ICONS.md#L55), [MISSING_ASSETS](../MISSING_ASSETS.md#L162) |
| `gear_blue_legs.webp` | Поножи со вставками из синей стали. | [MISSING_ICONS](../MISSING_ICONS.md#L56), [MISSING_ASSETS](../MISSING_ASSETS.md#L185) |
| `gear_blue_shoulders.webp` | Стальные наплечники с кристаллическими накладками. | [MISSING_ICONS](../MISSING_ICONS.md#L57), [MISSING_ASSETS](../MISSING_ASSETS.md#L186) |
| `gear_blue_vest.webp` | Жилет с синими стальными пластинами. | [MISSING_ICONS](../MISSING_ICONS.md#L58), [MISSING_ASSETS](../MISSING_ASSETS.md#L184) |
| `gear_bronze_charm.webp` | Янтарный оберег в бронзовой оправе. | [MISSING_ICONS](../MISSING_ICONS.md#L59), [MISSING_ASSETS](../MISSING_ASSETS.md#L176) |
| `gear_bronze_helm.webp` | Бронзовый шлем с узкой прорезью. Зелёная редкость. | [MISSING_ICONS](../MISSING_ICONS.md#L60), [MISSING_ASSETS](../MISSING_ASSETS.md#L154) |
| `gear_bronze_ring.webp` | Широкое бронзовое кольцо с янтарём. | [MISSING_ICONS](../MISSING_ICONS.md#L61), [MISSING_ASSETS](../MISSING_ASSETS.md#L177) |
| `gear_bronze_shoulders.webp` | Пара широких наплечников на кожаных ремнях. | [MISSING_ICONS](../MISSING_ICONS.md#L62), [MISSING_ASSETS](../MISSING_ASSETS.md#L182) |
| `gear_bronze_sword.webp` | Бронзовый меч с широкой гардой. | [MISSING_ICONS](../MISSING_ICONS.md#L63), [MISSING_ASSETS](../MISSING_ASSETS.md#L175) |
| `gear_bronze_vest.webp` | Льняной жилет с бронзовыми пластинами. | [MISSING_ICONS](../MISSING_ICONS.md#L64), [MISSING_ASSETS](../MISSING_ASSETS.md#L180) |
| `gear_darksteel_rapier.webp` | Тёмная рапира со светлой мифриловой кромкой. | [MISSING_ICONS](../MISSING_ICONS.md#L65), [MISSING_ASSETS](../MISSING_ASSETS.md#L187) |
| `gear_echo_ring.webp` | Тёмное кольцо со светящейся зелёной полосой внутри. Золотая редкость. | [MISSING_ICONS](../MISSING_ICONS.md#L66), [MISSING_ASSETS](../MISSING_ASSETS.md#L169) |
| `gear_ember_amulet.webp` | Амулет с тлеющим углём в металлической клетке. Фиолетовая редкость. | [MISSING_ICONS](../MISSING_ICONS.md#L67), [MISSING_ASSETS](../MISSING_ASSETS.md#L163) |
| `gear_ember_ring.webp` | Мифриловое кольцо с рубином, светящимся как уголёк. | [MISSING_ICONS](../MISSING_ICONS.md#L68), [MISSING_ASSETS](../MISSING_ASSETS.md#L189) |
| `gear_guild_fists.webp` | gear guild fists | [MISSING_ASSETS](../MISSING_ASSETS.md#L449) |
| `gear_guild_guard.webp` | gear guild guard | [MISSING_ASSETS](../MISSING_ASSETS.md#L449) |
| `gear_guild_torch.webp` | gear guild torch | [MISSING_ASSETS](../MISSING_ASSETS.md#L449) |
| `gear_hunters_gloves.webp` | Перчатки из мягкой кожи с широкими манжетами. Зелёная редкость. | [MISSING_ICONS](../MISSING_ICONS.md#L69), [MISSING_ASSETS](../MISSING_ASSETS.md#L157) |
| `gear_leather_legs.webp` | Кожаные поножи с усиленными коленями. | [MISSING_ICONS](../MISSING_ICONS.md#L70), [MISSING_ASSETS](../MISSING_ASSETS.md#L181) |
| `gear_leather_pack.webp` | Кожаный рюкзак на прочных ремнях. | [MISSING_ICONS](../MISSING_ICONS.md#L71), [MISSING_ASSETS](../MISSING_ASSETS.md#L179) |
| `gear_moonweave_cloak.webp` | Сложенный плащ с серебряной тесьмой и лунным отливом. | [MISSING_ICONS](../MISSING_ICONS.md#L72), [MISSING_ASSETS](../MISSING_ASSETS.md#L188) |
| `gear_moonweave_legs.webp` | Поножи из переливающейся ткани с гибкими вставками. Фиолетовая редкость. | [MISSING_ICONS](../MISSING_ICONS.md#L73), [MISSING_ASSETS](../MISSING_ASSETS.md#L164) |
| `gear_nightmantle.webp` | Сложенная полупрозрачная мантия с дымчатым краем. Золотая редкость. | [MISSING_ICONS](../MISSING_ICONS.md#L74), [MISSING_ASSETS](../MISSING_ASSETS.md#L168) |
| `gear_obsidian_shoulders.webp` | Пара чёрных обсидиановых наплечников с гранёной кромкой. Фиолетовая редкость. | [MISSING_ICONS](../MISSING_ICONS.md#L75), [MISSING_ASSETS](../MISSING_ASSETS.md#L165) |
| `gear_prospectors_pack.webp` | Рюкзак старателя с мягкими ремнями и наружными карманами. Синяя редкость. | [MISSING_ICONS](../MISSING_ICONS.md#L76), [MISSING_ASSETS](../MISSING_ASSETS.md#L161) |
| `gear_quartz_charm.webp` | Оберег с ледяным кварцем в серебряной проволоке. | [MISSING_ICONS](../MISSING_ICONS.md#L77), [MISSING_ASSETS](../MISSING_ASSETS.md#L183) |
| `gear_quiet_prayer.png` | Иконка Венца тихой молитвы. | [MISSING_ICONS](../MISSING_ICONS.md#L78), [MISSING_ASSETS](../MISSING_ASSETS.md#L424) |
| `gear_ranger_boots.webp` | Кожаные сапоги следопыта с цепкой подошвой. Зелёная редкость. | [MISSING_ICONS](../MISSING_ICONS.md#L79), [MISSING_ASSETS](../MISSING_ASSETS.md#L155) |
| `gear_ranger_cloak.webp` | Сложенный плащ следопыта с плотной тихой подкладкой. | [MISSING_ICONS](../MISSING_ICONS.md#L80), [MISSING_ASSETS](../MISSING_ASSETS.md#L178) |
| `gear_sapphire_ring.webp` | Серебряное кольцо с крупным синим сапфиром. Синяя редкость. | [MISSING_ICONS](../MISSING_ICONS.md#L81), [MISSING_ASSETS](../MISSING_ASSETS.md#L159) |
| `gear_silver_buckler.webp` | Круглый щит с серебряной накладкой. Зелёная редкость. | [MISSING_ICONS](../MISSING_ICONS.md#L82), [MISSING_ASSETS](../MISSING_ASSETS.md#L156) |
| `gear_starblade.webp` | Светлый клинок со светящейся линией вдоль лезвия. Золотая редкость. | [MISSING_ICONS](../MISSING_ICONS.md#L83), [MISSING_ASSETS](../MISSING_ASSETS.md#L166) |
| `gear_suncrest_amulet.webp` | Золотой круглый амулет в форме солнечного венца. Золотая редкость. | [MISSING_ICONS](../MISSING_ICONS.md#L84), [MISSING_ASSETS](../MISSING_ASSETS.md#L167) |
| `gear_watch_cloak.webp` | Сложенный плащ дозорного с двойной подкладкой. Синяя редкость. | [MISSING_ICONS](../MISSING_ICONS.md#L85), [MISSING_ASSETS](../MISSING_ASSETS.md#L160) |

### `game/images/locations/battle/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `academy_arena.png` | Арена. Песчаная площадка и дальние трибуны без фигур. · Низкий | [MISSING_ASSETS](../MISSING_ASSETS.md#L324) |

### `game/images/locations/battle/academy_arena/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `academy_arena_day.webp` | Боевая площадка — арена академии, свободный центр под бойцов · день | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L8) |
| `academy_arena_evening.webp` | Боевая площадка — арена академии, свободный центр под бойцов · вечер | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L9) |
| `academy_arena_morning.webp` | Боевая площадка — арена академии, свободный центр под бойцов · рассвет | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L7) |
| `academy_arena_night.webp` | Боевая площадка — арена академии, свободный центр под бойцов · ночь | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L10) |

### `game/images/locations/battle/beginner_forest_edge/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `beginner_forest_edge_day.webp` | Боевая площадка — опушка Леса новичков, свободный центр под бойцов · день | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L12) |
| `beginner_forest_edge_evening.webp` | Боевая площадка — опушка Леса новичков, свободный центр под бойцов · вечер | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L13) |
| `beginner_forest_edge_morning.webp` | Боевая площадка — опушка Леса новичков, свободный центр под бойцов · рассвет | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L11) |
| `beginner_forest_edge_night.webp` | Боевая площадка — опушка Леса новичков, свободный центр под бойцов · ночь | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L14) |

### `game/images/locations/battle/beginner_forest_stream/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `beginner_forest_stream_day.webp` | Боевая площадка — берег ручья, свободный центр под бойцов · день | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L16) |
| `beginner_forest_stream_evening.webp` | Боевая площадка — берег ручья, свободный центр под бойцов · вечер | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L17) |
| `beginner_forest_stream_morning.webp` | Боевая площадка — берег ручья, свободный центр под бойцов · рассвет | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L15) |
| `beginner_forest_stream_night.webp` | Боевая площадка — берег ручья, свободный центр под бойцов · ночь | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L18) |

### `game/images/locations/battle/beginner_spider_hollow/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `beginner_spider_hollow.webp` | Боевая площадка — Паучья ложбина, свободный центр под бойцов | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L19) |

### `game/images/locations/battle/beginner_watchpost/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `beginner_watchpost_day.webp` | Боевая площадка — лесная сторожка, свободный центр под бойцов · день | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L21) |
| `beginner_watchpost_evening.webp` | Боевая площадка — лесная сторожка, свободный центр под бойцов · вечер | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L22) |
| `beginner_watchpost_morning.webp` | Боевая площадка — лесная сторожка, свободный центр под бойцов · рассвет | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L20) |
| `beginner_watchpost_night.webp` | Боевая площадка — лесная сторожка, свободный центр под бойцов · ночь | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L23) |

### `game/images/locations/battle/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `boss_room.png` | Зал босса. Просторная площадка, дальний свод и акцентный свет. · Высокий | [MISSING_ASSETS](../MISSING_ASSETS.md#L322) |

### `game/images/locations/battle/boss_room/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `boss_room.webp` | Боевая площадка — зал босса, свободный центр под бойцов | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L24) |

### `game/images/locations/battle/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `cave.png` | Начальная пещера. Каменное дно, своды и кристаллы вдоль стен. · Высокий | [MISSING_ASSETS](../MISSING_ASSETS.md#L321) |

### `game/images/locations/battle/cave/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `cave.webp` | Боевая площадка — пещера, свободный центр под бойцов | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L25) |

### `game/images/locations/battle/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `forest.png` | Лесные бои. Поляна с деревьями по дальнему и боковым краям. · Низкий | [MISSING_ASSETS](../MISSING_ASSETS.md#L323) |

### `game/images/locations/battle/forest/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `forest_day.webp` | Боевая площадка — лесная поляна, свободный центр под бойцов · день | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L27) |
| `forest_evening.webp` | Боевая площадка — лесная поляна, свободный центр под бойцов · вечер | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L28) |
| `forest_morning.webp` | Боевая площадка — лесная поляна, свободный центр под бойцов · рассвет | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L26) |
| `forest_night.webp` | Боевая площадка — лесная поляна, свободный центр под бойцов · ночь | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L29) |

### `game/images/locations/battle/sewer_corridor/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `sewer_corridor.webp` | Боевая площадка — канализация, свободный центр под бойцов | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L30) |

### `game/images/locations/battle/sewer_weaver_nest/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `sewer_weaver_nest.webp` | Боевая площадка — гнездо Ткачихи, свободный центр под бойцов | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L31) |

### `game/images/locations/battle/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `stone_dungeon.png` | Учебное подземелье. Ровный каменный пол, стены и факелы по краям. · Высокий | [MISSING_ASSETS](../MISSING_ASSETS.md#L320) |

### `game/images/locations/battle/stone_dungeon/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `stone_dungeon.webp` | Боевая площадка — учебное подземелье, свободный центр под бойцов | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L32) |

### `game/images/ui/books/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `book_01.png` | Обложка первой стартовой книги. · Название выводит интерфейс. Четыре книги должны различаться в списке. | [MISSING_ASSETS](../MISSING_ASSETS.md#L394) |
| `book_02.png` | Обложка второй стартовой книги. · Тот же формат и ракурс, что у первой. | [MISSING_ASSETS](../MISSING_ASSETS.md#L395) |
| `book_03.png` | Обложка третьей стартовой книги. · Тот же формат и ракурс, что у первой. | [MISSING_ASSETS](../MISSING_ASSETS.md#L396) |
| `book_04.png` | Обложка четвёртой стартовой книги. · Тот же формат и ракурс, что у первой. | [MISSING_ASSETS](../MISSING_ASSETS.md#L397) |

### `game/images/ui/encyclopedia/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `ash_salamander.webp` | Портрет для энциклопедии — Пепельная саламандра Крупный план для портрета. | [MISSING_ICONS](../MISSING_ICONS.md#L162), [MISSING_ASSETS](../MISSING_ASSETS.md#L30) |
| `basalt_construct.webp` | Портрет для энциклопедии — Базальтовый голем Крупный план для портрета. | [MISSING_ICONS](../MISSING_ICONS.md#L163), [MISSING_ASSETS](../MISSING_ASSETS.md#L21) |
| `cave_bat.webp` | Портрет для энциклопедии — Пещерная летучая мышь | [MISSING_ICONS](../MISSING_ICONS.md#L164) |
| `sewer_weaver.webp` | Портрет для энциклопедии — Ткачиха стоков | [MISSING_ICONS](../MISSING_ICONS.md#L165) |

### `game/images/ui/forge/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `amulet_blank.webp` | Заготовка для кузницы, амулет (предложенное имя) | [MINIGAME_ART](../MINIGAME_ART.md#L5) |
| `bag_blank.webp` | Заготовка для кузницы, сумка (предложенное имя) | [MINIGAME_ART](../MINIGAME_ART.md#L5) |
| `boots_blank.webp` | Заготовка для кузницы, обувь (предложенное имя) | [MINIGAME_ART](../MINIGAME_ART.md#L5) |
| `cloak_blank.webp` | Заготовка для кузницы, плащ (предложенное имя) | [MINIGAME_ART](../MINIGAME_ART.md#L5) |
| `gloves_blank.webp` | Заготовка для кузницы, перчатки (предложенное имя) | [MINIGAME_ART](../MINIGAME_ART.md#L5) |
| `greaves_blank.webp` | Заготовка для кузницы, поножи (предложенное имя) | [MINIGAME_ART](../MINIGAME_ART.md#L5) |
| `ring_blank.webp` | Заготовка для кузницы, кольцо (предложенное имя) | [MINIGAME_ART](../MINIGAME_ART.md#L5) |
| `shield_blank.webp` | Заготовка для кузницы, щит (предложенное имя) | [MINIGAME_ART](../MINIGAME_ART.md#L5) |
| `shoulders_blank.webp` | Заготовка для кузницы, наплечники (предложенное имя) | [MINIGAME_ART](../MINIGAME_ART.md#L5) |

### `game/images/ui/hud/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `hud_quests.png` | Журнал или свиток заданий для верхней панели. | [MISSING_ASSETS](../MISSING_ASSETS.md#L93) |
| `hud_quests_hover.png` | Подсвеченный кадр той же иконки. | [MISSING_ASSETS](../MISSING_ASSETS.md#L94) |

### `game/images/ui/minigames/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `cookie_bowl_covered.png` | Перевёрнутая миска, скрывающая место под ней. · Один PNG с прозрачным фоном для всех трёх кликабельных позиций. До выбора позиции выглядят одинаково. | [MISSING_ASSETS](../MISSING_ASSETS.md#L405) |
| `cookie_bowl_empty.png` | Поднятая миска, под которой пусто. · Прозрачный PNG. Тот же холст и якорь, что у закрытого состояния. | [MISSING_ASSETS](../MISSING_ASSETS.md#L406) |
| `cookie_bowl_revealed.png` | Поднятая миска с видимым печеньем под ней. · Прозрачный PNG. Тот же холст и якорь, что у закрытого состояния. | [MISSING_ASSETS](../MISSING_ASSETS.md#L407) |
