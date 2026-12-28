# Codex 4 — Монстры

Создай графику для 24 противников из [реестра](../../../game/features/combat/enemy_growth.rpy). Работай только с файлами ниже. Предметы, фоны и общие значки эффектов остаются в других заданиях. Не меняй код и документацию.

Основной список включает 143 файлов. Ещё 406 поз в резерве зависят от механик конкретного врага.

## Порядок работы

1. Проверь существующие изображения во всех форматах. Пропускай готовые позы. Для каждого вида начни с базового спрайта, затем сделай портрет и специальные кадры из первого списка. Сверь облик с [описаниями](../MISSING_ASSETS.md#L5) и [энциклопедией](../../../game/features/encyclopedia/monster_encyclopedia.rpy).
2. В каждой серии сначала сделай атаку, получение урона, оглушение, ослабление и поражение. Затем остальные реакции. Позиции из столбца «Резерв» создавай только после подтверждения способности или эффекта для этого вида. Если применение не подтверждено, перечисли такие позиции отдельно в отчёте.
3. Сохраняй масштаб, ракурс, анатомию и точку опоры исходника. Для новых существ используй прозрачный холст 1024 × 1024, для мыши 1330 × 1330, для портретов 384 × 384. Без текста, рамок и фона. Проверь читаемость при 515 × 590 и отсутствие обрезанных частей. В отчёте раздели готовые, пропущенные и оставшиеся файлы.
4. [Экран боя](../../../game/features/combat/squad_battle_screen.rpy#L34) ищет базовые WebP и кадры поражения. Поэтому для голема и саламандры экспортируй боевую стойку в WebP вместо PNG из старого описания. Общие реакции по образцу combat_pose требуют отдельного подключения для врагов. Имена файлов сами по себе не включают показ поз.

## Базовые изображения, портреты и особые кадры

### `game/images/characters/acid_centipede/sprites/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `acid_centipede_part_broken.png` | Крупная передняя ходильная нога обломана у сустава, передняя часть тела наклонена вниз. | [MISSING_ASSETS](../MISSING_ASSETS.md#L46) |

### `game/images/characters/ash_salamander/sprites/combat/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `ash_salamander_combat.webp` | Весь противник в боевой стойке. | [MISSING_ASSETS](../MISSING_ASSETS.md#L29) |

### `game/images/characters/basalt_construct/sprites/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `basalt_construct_part_broken.png` | Одна нога с расколотой пластиной у колена, голем переносит вес на целую ногу. | [MISSING_ASSETS](../MISSING_ASSETS.md#L45) |

### `game/images/characters/basalt_construct/sprites/combat/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `basalt_construct_combat.webp` | Весь противник в боевой стойке. | [MISSING_ASSETS](../MISSING_ASSETS.md#L20) |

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

### `game/images/ui/encyclopedia/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `ash_salamander.webp` | Портрет для энциклопедии — Пепельная саламандра Крупный план для портрета. | [MISSING_ASSETS](../MISSING_ASSETS.md#L30) |
| `basalt_construct.webp` | Портрет для энциклопедии — Базальтовый голем Крупный план для портрета. | [MISSING_ASSETS](../MISSING_ASSETS.md#L21) |
| `cave_bat.webp` | Портрет для энциклопедии — Пещерная летучая мышь | — |
| `sewer_weaver.webp` | Портрет для энциклопедии — Ткачиха стоков | — |

### `game/images/ui/encyclopedia/`

| Файл | Что создать |
| --- | --- |
| `vishap.webp` | Голова Вишапа на основе боевого образа. |
| `shade_hound.webp` | Силуэт головы Тени гончей. |
| `forest_queen.webp` | Королева пауков, выделить признаки босса. |
| `silk_spider.webp` | Паук-прядильщик, характерные глаза и жвалы. |

## Значение суффиксов

- `attack` — Выпад в сторону цели.
- `hurt` — Отдача от удара, корпус отшатнулся.
- `stunned` — Оглушение, потеря равновесия и расфокусированный взгляд.
- `debuff` — Ослабление, просевший корпус и тусклый силуэт.
- `defeated` — Поражение, тело осело на землю.
- `fast_attack` — Короткий резкий бросок.
- `heavy_attack` — Мощный удар всей массой.
- `critical` — Пиковый момент точного удара.
- `defend` — Прикрывает уязвимую часть тела.
- `dodge` — Уходит с линии удара.
- `frozen` — Лёд сковал тело.
- `webbed` — Паутина стягивает конечности.
- `entangled` — Щупальца удерживают корпус.
- `paralyzed` — Разряд, напряжённая неподвижная поза.
- `burning` — Пламя по краям силуэта.
- `poisoned` — Судорога, зеленоватая дымка.
- `fear` — Пятится, сжимается от страха.
- `confused` — Дезориентация, неуверенный разворот.
- `buff` — Собранная поза, сияние усиления.
- `skill` — Характерный приём вида по бестиарию.
- `cast_magic` — Сосредоточение перед заклинанием.
- `heal` — Восстановление, мягкий свет вокруг ран.

## Боевые серии

Для жука в коде используется ключ beetle, для графики сохранена существующая папка cave_beetle. При подключении потребуется учесть это различие. Для мыши используй готовые кадры полёта, для Стража сохрани имеющиеся тяжёлую атаку, сломанную руку и слой низкого здоровья. Атаки мыши и жука и защита жука уже включены в особые кадры выше.

### `game/images/characters/vishap/sprites/combat/`

| Файл | Поза | Резерв |
| --- | --- | --- |
| `vishap_combat.webp` | Боевая стойка в полный рост | — |
| `vishap_combat_attack.webp` | Выпад в сторону цели. | — |
| `vishap_combat_hurt.webp` | Отдача от удара, корпус отшатнулся. | — |
| `vishap_combat_stunned.webp` | Оглушение, потеря равновесия и расфокусированный взгляд. | — |
| `vishap_combat_debuff.webp` | Ослабление, просевший корпус и тусклый силуэт. | — |
| `vishap_combat_defeated.webp` | Поражение, тело осело на землю. | — |
| `vishap_combat_fast_attack.webp` | Короткий резкий бросок. | Да |
| `vishap_combat_heavy_attack.webp` | Мощный удар всей массой. | Да |
| `vishap_combat_critical.webp` | Пиковый момент точного удара. | Да |
| `vishap_combat_defend.webp` | Прикрывает уязвимую часть тела. | Да |
| `vishap_combat_dodge.webp` | Уходит с линии удара. | Да |
| `vishap_combat_frozen.webp` | Лёд сковал тело. | Да |
| `vishap_combat_webbed.webp` | Паутина стягивает конечности. | Да |
| `vishap_combat_entangled.webp` | Щупальца удерживают корпус. | Да |
| `vishap_combat_paralyzed.webp` | Разряд, напряжённая неподвижная поза. | Да |
| `vishap_combat_burning.webp` | Пламя по краям силуэта. | Да |
| `vishap_combat_poisoned.webp` | Судорога, зеленоватая дымка. | Да |
| `vishap_combat_fear.webp` | Пятится, сжимается от страха. | Да |
| `vishap_combat_confused.webp` | Дезориентация, неуверенный разворот. | Да |
| `vishap_combat_buff.webp` | Собранная поза, сияние усиления. | Да |
| `vishap_combat_skill.webp` | Характерный приём вида по бестиарию. | Да |
| `vishap_combat_cast_magic.webp` | Сосредоточение перед заклинанием. | Да |
| `vishap_combat_heal.webp` | Восстановление, мягкий свет вокруг ран. | Да |

### `game/images/characters/shade_hound/sprites/combat/`

| Файл | Поза | Резерв |
| --- | --- | --- |
| `shade_hound_combat.webp` | Боевая стойка в полный рост | — |
| `shade_hound_combat_attack.webp` | Выпад в сторону цели. | — |
| `shade_hound_combat_hurt.webp` | Отдача от удара, корпус отшатнулся. | — |
| `shade_hound_combat_stunned.webp` | Оглушение, потеря равновесия и расфокусированный взгляд. | — |
| `shade_hound_combat_debuff.webp` | Ослабление, просевший корпус и тусклый силуэт. | — |
| `shade_hound_combat_defeated.webp` | Поражение, тело осело на землю. | — |
| `shade_hound_combat_fast_attack.webp` | Короткий резкий бросок. | Да |
| `shade_hound_combat_heavy_attack.webp` | Мощный удар всей массой. | Да |
| `shade_hound_combat_critical.webp` | Пиковый момент точного удара. | Да |
| `shade_hound_combat_defend.webp` | Прикрывает уязвимую часть тела. | Да |
| `shade_hound_combat_dodge.webp` | Уходит с линии удара. | Да |
| `shade_hound_combat_frozen.webp` | Лёд сковал тело. | Да |
| `shade_hound_combat_webbed.webp` | Паутина стягивает конечности. | Да |
| `shade_hound_combat_entangled.webp` | Щупальца удерживают корпус. | Да |
| `shade_hound_combat_paralyzed.webp` | Разряд, напряжённая неподвижная поза. | Да |
| `shade_hound_combat_burning.webp` | Пламя по краям силуэта. | Да |
| `shade_hound_combat_poisoned.webp` | Судорога, зеленоватая дымка. | Да |
| `shade_hound_combat_fear.webp` | Пятится, сжимается от страха. | Да |
| `shade_hound_combat_confused.webp` | Дезориентация, неуверенный разворот. | Да |
| `shade_hound_combat_buff.webp` | Собранная поза, сияние усиления. | Да |
| `shade_hound_combat_skill.webp` | Характерный приём вида по бестиарию. | Да |
| `shade_hound_combat_cast_magic.webp` | Сосредоточение перед заклинанием. | Да |
| `shade_hound_combat_heal.webp` | Восстановление, мягкий свет вокруг ран. | Да |

### `game/images/characters/forest_queen/sprites/combat/`

| Файл | Поза | Резерв |
| --- | --- | --- |
| `forest_queen_combat_attack.webp` | Выпад в сторону цели. | — |
| `forest_queen_combat_hurt.webp` | Отдача от удара, корпус отшатнулся. | — |
| `forest_queen_combat_stunned.webp` | Оглушение, потеря равновесия и расфокусированный взгляд. | — |
| `forest_queen_combat_debuff.webp` | Ослабление, просевший корпус и тусклый силуэт. | — |
| `forest_queen_combat_defeated.webp` | Поражение, тело осело на землю. | — |
| `forest_queen_combat_fast_attack.webp` | Короткий резкий бросок. | Да |
| `forest_queen_combat_heavy_attack.webp` | Мощный удар всей массой. | Да |
| `forest_queen_combat_critical.webp` | Пиковый момент точного удара. | Да |
| `forest_queen_combat_defend.webp` | Прикрывает уязвимую часть тела. | Да |
| `forest_queen_combat_dodge.webp` | Уходит с линии удара. | Да |
| `forest_queen_combat_frozen.webp` | Лёд сковал тело. | Да |
| `forest_queen_combat_webbed.webp` | Паутина стягивает конечности. | Да |
| `forest_queen_combat_entangled.webp` | Щупальца удерживают корпус. | Да |
| `forest_queen_combat_paralyzed.webp` | Разряд, напряжённая неподвижная поза. | Да |
| `forest_queen_combat_burning.webp` | Пламя по краям силуэта. | Да |
| `forest_queen_combat_poisoned.webp` | Судорога, зеленоватая дымка. | Да |
| `forest_queen_combat_fear.webp` | Пятится, сжимается от страха. | Да |
| `forest_queen_combat_confused.webp` | Дезориентация, неуверенный разворот. | Да |
| `forest_queen_combat_buff.webp` | Собранная поза, сияние усиления. | Да |
| `forest_queen_combat_skill.webp` | Характерный приём вида по бестиарию. | Да |
| `forest_queen_combat_cast_magic.webp` | Сосредоточение перед заклинанием. | Да |
| `forest_queen_combat_heal.webp` | Восстановление, мягкий свет вокруг ран. | Да |

### `game/images/characters/silk_spider/sprites/combat/`

| Файл | Поза | Резерв |
| --- | --- | --- |
| `silk_spider_combat_attack.webp` | Выпад в сторону цели. | — |
| `silk_spider_combat_hurt.webp` | Отдача от удара, корпус отшатнулся. | — |
| `silk_spider_combat_stunned.webp` | Оглушение, потеря равновесия и расфокусированный взгляд. | — |
| `silk_spider_combat_debuff.webp` | Ослабление, просевший корпус и тусклый силуэт. | — |
| `silk_spider_combat_defeated.webp` | Поражение, тело осело на землю. | — |
| `silk_spider_combat_fast_attack.webp` | Короткий резкий бросок. | Да |
| `silk_spider_combat_heavy_attack.webp` | Мощный удар всей массой. | Да |
| `silk_spider_combat_critical.webp` | Пиковый момент точного удара. | Да |
| `silk_spider_combat_defend.webp` | Прикрывает уязвимую часть тела. | Да |
| `silk_spider_combat_dodge.webp` | Уходит с линии удара. | Да |
| `silk_spider_combat_frozen.webp` | Лёд сковал тело. | Да |
| `silk_spider_combat_webbed.webp` | Паутина стягивает конечности. | Да |
| `silk_spider_combat_entangled.webp` | Щупальца удерживают корпус. | Да |
| `silk_spider_combat_paralyzed.webp` | Разряд, напряжённая неподвижная поза. | Да |
| `silk_spider_combat_burning.webp` | Пламя по краям силуэта. | Да |
| `silk_spider_combat_poisoned.webp` | Судорога, зеленоватая дымка. | Да |
| `silk_spider_combat_fear.webp` | Пятится, сжимается от страха. | Да |
| `silk_spider_combat_confused.webp` | Дезориентация, неуверенный разворот. | Да |
| `silk_spider_combat_buff.webp` | Собранная поза, сияние усиления. | Да |
| `silk_spider_combat_skill.webp` | Характерный приём вида по бестиарию. | Да |
| `silk_spider_combat_cast_magic.webp` | Сосредоточение перед заклинанием. | Да |
| `silk_spider_combat_heal.webp` | Восстановление, мягкий свет вокруг ран. | Да |

### `game/images/characters/slime/sprites/combat/`

| Файл | Поза | Резерв |
| --- | --- | --- |
| `slime_combat_attack.webp` | Выпад в сторону цели. | — |
| `slime_combat_hurt.webp` | Отдача от удара, корпус отшатнулся. | — |
| `slime_combat_stunned.webp` | Оглушение, потеря равновесия и расфокусированный взгляд. | — |
| `slime_combat_debuff.webp` | Ослабление, просевший корпус и тусклый силуэт. | — |
| `slime_combat_defeated.webp` | Поражение, тело осело на землю. | — |
| `slime_combat_fast_attack.webp` | Короткий резкий бросок. | Да |
| `slime_combat_heavy_attack.webp` | Мощный удар всей массой. | Да |
| `slime_combat_critical.webp` | Пиковый момент точного удара. | Да |
| `slime_combat_defend.webp` | Прикрывает уязвимую часть тела. | Да |
| `slime_combat_dodge.webp` | Уходит с линии удара. | Да |
| `slime_combat_frozen.webp` | Лёд сковал тело. | Да |
| `slime_combat_webbed.webp` | Паутина стягивает конечности. | Да |
| `slime_combat_entangled.webp` | Щупальца удерживают корпус. | Да |
| `slime_combat_paralyzed.webp` | Разряд, напряжённая неподвижная поза. | Да |
| `slime_combat_burning.webp` | Пламя по краям силуэта. | Да |
| `slime_combat_poisoned.webp` | Судорога, зеленоватая дымка. | Да |
| `slime_combat_fear.webp` | Пятится, сжимается от страха. | Да |
| `slime_combat_confused.webp` | Дезориентация, неуверенный разворот. | Да |
| `slime_combat_buff.webp` | Собранная поза, сияние усиления. | Да |
| `slime_combat_skill.webp` | Характерный приём вида по бестиарию. | Да |
| `slime_combat_cast_magic.webp` | Сосредоточение перед заклинанием. | Да |
| `slime_combat_heal.webp` | Восстановление, мягкий свет вокруг ран. | Да |

### `game/images/characters/cave_beetle/sprites/combat/`

| Файл | Поза | Резерв |
| --- | --- | --- |
| `cave_beetle_combat_hurt.webp` | Отдача от удара, корпус отшатнулся. | — |
| `cave_beetle_combat_stunned.webp` | Оглушение, потеря равновесия и расфокусированный взгляд. | — |
| `cave_beetle_combat_debuff.webp` | Ослабление, просевший корпус и тусклый силуэт. | — |
| `cave_beetle_combat_defeated.webp` | Поражение, тело осело на землю. | — |
| `cave_beetle_combat_fast_attack.webp` | Короткий резкий бросок. | Да |
| `cave_beetle_combat_heavy_attack.webp` | Мощный удар всей массой. | Да |
| `cave_beetle_combat_critical.webp` | Пиковый момент точного удара. | Да |
| `cave_beetle_combat_dodge.webp` | Уходит с линии удара. | Да |
| `cave_beetle_combat_frozen.webp` | Лёд сковал тело. | Да |
| `cave_beetle_combat_webbed.webp` | Паутина стягивает конечности. | Да |
| `cave_beetle_combat_entangled.webp` | Щупальца удерживают корпус. | Да |
| `cave_beetle_combat_paralyzed.webp` | Разряд, напряжённая неподвижная поза. | Да |
| `cave_beetle_combat_burning.webp` | Пламя по краям силуэта. | Да |
| `cave_beetle_combat_poisoned.webp` | Судорога, зеленоватая дымка. | Да |
| `cave_beetle_combat_fear.webp` | Пятится, сжимается от страха. | Да |
| `cave_beetle_combat_confused.webp` | Дезориентация, неуверенный разворот. | Да |
| `cave_beetle_combat_buff.webp` | Собранная поза, сияние усиления. | Да |
| `cave_beetle_combat_skill.webp` | Характерный приём вида по бестиарию. | Да |
| `cave_beetle_combat_cast_magic.webp` | Сосредоточение перед заклинанием. | Да |
| `cave_beetle_combat_heal.webp` | Восстановление, мягкий свет вокруг ран. | Да |

### `game/images/characters/stone_guardian/sprites/combat/`

| Файл | Поза | Резерв |
| --- | --- | --- |
| `stone_guardian_combat_attack.webp` | Выпад в сторону цели. | — |
| `stone_guardian_combat_hurt.webp` | Отдача от удара, корпус отшатнулся. | — |
| `stone_guardian_combat_stunned.webp` | Оглушение, потеря равновесия и расфокусированный взгляд. | — |
| `stone_guardian_combat_debuff.webp` | Ослабление, просевший корпус и тусклый силуэт. | — |
| `stone_guardian_combat_defeated.webp` | Поражение, тело осело на землю. | — |
| `stone_guardian_combat_fast_attack.webp` | Короткий резкий бросок. | Да |
| `stone_guardian_combat_critical.webp` | Пиковый момент точного удара. | Да |
| `stone_guardian_combat_defend.webp` | Прикрывает уязвимую часть тела. | Да |
| `stone_guardian_combat_dodge.webp` | Уходит с линии удара. | Да |
| `stone_guardian_combat_frozen.webp` | Лёд сковал тело. | Да |
| `stone_guardian_combat_webbed.webp` | Паутина стягивает конечности. | Да |
| `stone_guardian_combat_entangled.webp` | Щупальца удерживают корпус. | Да |
| `stone_guardian_combat_paralyzed.webp` | Разряд, напряжённая неподвижная поза. | Да |
| `stone_guardian_combat_burning.webp` | Пламя по краям силуэта. | Да |
| `stone_guardian_combat_poisoned.webp` | Судорога, зеленоватая дымка. | Да |
| `stone_guardian_combat_fear.webp` | Пятится, сжимается от страха. | Да |
| `stone_guardian_combat_confused.webp` | Дезориентация, неуверенный разворот. | Да |
| `stone_guardian_combat_buff.webp` | Собранная поза, сияние усиления. | Да |
| `stone_guardian_combat_skill.webp` | Характерный приём вида по бестиарию. | Да |
| `stone_guardian_combat_cast_magic.webp` | Сосредоточение перед заклинанием. | Да |
| `stone_guardian_combat_heal.webp` | Восстановление, мягкий свет вокруг ран. | Да |

### `game/images/characters/cave_bat/sprites/combat/`

| Файл | Поза | Резерв |
| --- | --- | --- |
| `cave_bat_combat_hurt.webp` | Отдача от удара, корпус отшатнулся. | — |
| `cave_bat_combat_stunned.webp` | Оглушение, потеря равновесия и расфокусированный взгляд. | — |
| `cave_bat_combat_debuff.webp` | Ослабление, просевший корпус и тусклый силуэт. | — |
| `cave_bat_combat_defeated.webp` | Поражение, тело осело на землю. | — |
| `cave_bat_combat_fast_attack.webp` | Короткий резкий бросок. | Да |
| `cave_bat_combat_heavy_attack.webp` | Мощный удар всей массой. | Да |
| `cave_bat_combat_critical.webp` | Пиковый момент точного удара. | Да |
| `cave_bat_combat_defend.webp` | Прикрывает уязвимую часть тела. | Да |
| `cave_bat_combat_dodge.webp` | Уходит с линии удара. | Да |
| `cave_bat_combat_frozen.webp` | Лёд сковал тело. | Да |
| `cave_bat_combat_webbed.webp` | Паутина стягивает конечности. | Да |
| `cave_bat_combat_entangled.webp` | Щупальца удерживают корпус. | Да |
| `cave_bat_combat_paralyzed.webp` | Разряд, напряжённая неподвижная поза. | Да |
| `cave_bat_combat_burning.webp` | Пламя по краям силуэта. | Да |
| `cave_bat_combat_poisoned.webp` | Судорога, зеленоватая дымка. | Да |
| `cave_bat_combat_fear.webp` | Пятится, сжимается от страха. | Да |
| `cave_bat_combat_confused.webp` | Дезориентация, неуверенный разворот. | Да |
| `cave_bat_combat_buff.webp` | Собранная поза, сияние усиления. | Да |
| `cave_bat_combat_skill.webp` | Характерный приём вида по бестиарию. | Да |
| `cave_bat_combat_cast_magic.webp` | Сосредоточение перед заклинанием. | Да |
| `cave_bat_combat_heal.webp` | Восстановление, мягкий свет вокруг ран. | Да |

### `game/images/characters/cave_mimic/sprites/combat/`

| Файл | Поза | Резерв |
| --- | --- | --- |
| `cave_mimic_combat_attack.webp` | Выпад в сторону цели. | — |
| `cave_mimic_combat_hurt.webp` | Отдача от удара, корпус отшатнулся. | — |
| `cave_mimic_combat_stunned.webp` | Оглушение, потеря равновесия и расфокусированный взгляд. | — |
| `cave_mimic_combat_debuff.webp` | Ослабление, просевший корпус и тусклый силуэт. | — |
| `cave_mimic_combat_defeated.webp` | Поражение, тело осело на землю. | — |
| `cave_mimic_combat_fast_attack.webp` | Короткий резкий бросок. | Да |
| `cave_mimic_combat_heavy_attack.webp` | Мощный удар всей массой. | Да |
| `cave_mimic_combat_critical.webp` | Пиковый момент точного удара. | Да |
| `cave_mimic_combat_defend.webp` | Прикрывает уязвимую часть тела. | Да |
| `cave_mimic_combat_dodge.webp` | Уходит с линии удара. | Да |
| `cave_mimic_combat_frozen.webp` | Лёд сковал тело. | Да |
| `cave_mimic_combat_webbed.webp` | Паутина стягивает конечности. | Да |
| `cave_mimic_combat_entangled.webp` | Щупальца удерживают корпус. | Да |
| `cave_mimic_combat_paralyzed.webp` | Разряд, напряжённая неподвижная поза. | Да |
| `cave_mimic_combat_burning.webp` | Пламя по краям силуэта. | Да |
| `cave_mimic_combat_poisoned.webp` | Судорога, зеленоватая дымка. | Да |
| `cave_mimic_combat_fear.webp` | Пятится, сжимается от страха. | Да |
| `cave_mimic_combat_confused.webp` | Дезориентация, неуверенный разворот. | Да |
| `cave_mimic_combat_buff.webp` | Собранная поза, сияние усиления. | Да |
| `cave_mimic_combat_skill.webp` | Характерный приём вида по бестиарию. | Да |
| `cave_mimic_combat_cast_magic.webp` | Сосредоточение перед заклинанием. | Да |
| `cave_mimic_combat_heal.webp` | Восстановление, мягкий свет вокруг ран. | Да |

### `game/images/characters/venom_spider/sprites/combat/`

| Файл | Поза | Резерв |
| --- | --- | --- |
| `venom_spider_combat_attack.webp` | Выпад в сторону цели. | — |
| `venom_spider_combat_hurt.webp` | Отдача от удара, корпус отшатнулся. | — |
| `venom_spider_combat_stunned.webp` | Оглушение, потеря равновесия и расфокусированный взгляд. | — |
| `venom_spider_combat_debuff.webp` | Ослабление, просевший корпус и тусклый силуэт. | — |
| `venom_spider_combat_defeated.webp` | Поражение, тело осело на землю. | — |
| `venom_spider_combat_fast_attack.webp` | Короткий резкий бросок. | Да |
| `venom_spider_combat_heavy_attack.webp` | Мощный удар всей массой. | Да |
| `venom_spider_combat_critical.webp` | Пиковый момент точного удара. | Да |
| `venom_spider_combat_defend.webp` | Прикрывает уязвимую часть тела. | Да |
| `venom_spider_combat_dodge.webp` | Уходит с линии удара. | Да |
| `venom_spider_combat_frozen.webp` | Лёд сковал тело. | Да |
| `venom_spider_combat_webbed.webp` | Паутина стягивает конечности. | Да |
| `venom_spider_combat_entangled.webp` | Щупальца удерживают корпус. | Да |
| `venom_spider_combat_paralyzed.webp` | Разряд, напряжённая неподвижная поза. | Да |
| `venom_spider_combat_burning.webp` | Пламя по краям силуэта. | Да |
| `venom_spider_combat_poisoned.webp` | Судорога, зеленоватая дымка. | Да |
| `venom_spider_combat_fear.webp` | Пятится, сжимается от страха. | Да |
| `venom_spider_combat_confused.webp` | Дезориентация, неуверенный разворот. | Да |
| `venom_spider_combat_buff.webp` | Собранная поза, сияние усиления. | Да |
| `venom_spider_combat_skill.webp` | Характерный приём вида по бестиарию. | Да |
| `venom_spider_combat_cast_magic.webp` | Сосредоточение перед заклинанием. | Да |
| `venom_spider_combat_heal.webp` | Восстановление, мягкий свет вокруг ран. | Да |

### `game/images/characters/ember_lizard/sprites/combat/`

| Файл | Поза | Резерв |
| --- | --- | --- |
| `ember_lizard_combat_attack.webp` | Выпад в сторону цели. | — |
| `ember_lizard_combat_hurt.webp` | Отдача от удара, корпус отшатнулся. | — |
| `ember_lizard_combat_stunned.webp` | Оглушение, потеря равновесия и расфокусированный взгляд. | — |
| `ember_lizard_combat_debuff.webp` | Ослабление, просевший корпус и тусклый силуэт. | — |
| `ember_lizard_combat_defeated.webp` | Поражение, тело осело на землю. | — |
| `ember_lizard_combat_fast_attack.webp` | Короткий резкий бросок. | Да |
| `ember_lizard_combat_heavy_attack.webp` | Мощный удар всей массой. | Да |
| `ember_lizard_combat_critical.webp` | Пиковый момент точного удара. | Да |
| `ember_lizard_combat_defend.webp` | Прикрывает уязвимую часть тела. | Да |
| `ember_lizard_combat_dodge.webp` | Уходит с линии удара. | Да |
| `ember_lizard_combat_frozen.webp` | Лёд сковал тело. | Да |
| `ember_lizard_combat_webbed.webp` | Паутина стягивает конечности. | Да |
| `ember_lizard_combat_entangled.webp` | Щупальца удерживают корпус. | Да |
| `ember_lizard_combat_paralyzed.webp` | Разряд, напряжённая неподвижная поза. | Да |
| `ember_lizard_combat_burning.webp` | Пламя по краям силуэта. | Да |
| `ember_lizard_combat_poisoned.webp` | Судорога, зеленоватая дымка. | Да |
| `ember_lizard_combat_fear.webp` | Пятится, сжимается от страха. | Да |
| `ember_lizard_combat_confused.webp` | Дезориентация, неуверенный разворот. | Да |
| `ember_lizard_combat_buff.webp` | Собранная поза, сияние усиления. | Да |
| `ember_lizard_combat_skill.webp` | Характерный приём вида по бестиарию. | Да |
| `ember_lizard_combat_cast_magic.webp` | Сосредоточение перед заклинанием. | Да |
| `ember_lizard_combat_heal.webp` | Восстановление, мягкий свет вокруг ран. | Да |

### `game/images/characters/cave_moth/sprites/combat/`

| Файл | Поза | Резерв |
| --- | --- | --- |
| `cave_moth_combat_attack.webp` | Выпад в сторону цели. | — |
| `cave_moth_combat_hurt.webp` | Отдача от удара, корпус отшатнулся. | — |
| `cave_moth_combat_stunned.webp` | Оглушение, потеря равновесия и расфокусированный взгляд. | — |
| `cave_moth_combat_debuff.webp` | Ослабление, просевший корпус и тусклый силуэт. | — |
| `cave_moth_combat_defeated.webp` | Поражение, тело осело на землю. | — |
| `cave_moth_combat_fast_attack.webp` | Короткий резкий бросок. | Да |
| `cave_moth_combat_heavy_attack.webp` | Мощный удар всей массой. | Да |
| `cave_moth_combat_critical.webp` | Пиковый момент точного удара. | Да |
| `cave_moth_combat_defend.webp` | Прикрывает уязвимую часть тела. | Да |
| `cave_moth_combat_dodge.webp` | Уходит с линии удара. | Да |
| `cave_moth_combat_frozen.webp` | Лёд сковал тело. | Да |
| `cave_moth_combat_webbed.webp` | Паутина стягивает конечности. | Да |
| `cave_moth_combat_entangled.webp` | Щупальца удерживают корпус. | Да |
| `cave_moth_combat_paralyzed.webp` | Разряд, напряжённая неподвижная поза. | Да |
| `cave_moth_combat_burning.webp` | Пламя по краям силуэта. | Да |
| `cave_moth_combat_poisoned.webp` | Судорога, зеленоватая дымка. | Да |
| `cave_moth_combat_fear.webp` | Пятится, сжимается от страха. | Да |
| `cave_moth_combat_confused.webp` | Дезориентация, неуверенный разворот. | Да |
| `cave_moth_combat_buff.webp` | Собранная поза, сияние усиления. | Да |
| `cave_moth_combat_skill.webp` | Характерный приём вида по бестиарию. | Да |
| `cave_moth_combat_cast_magic.webp` | Сосредоточение перед заклинанием. | Да |
| `cave_moth_combat_heal.webp` | Восстановление, мягкий свет вокруг ран. | Да |

### `game/images/characters/moss_slug/sprites/combat/`

| Файл | Поза | Резерв |
| --- | --- | --- |
| `moss_slug_combat_attack.webp` | Выпад в сторону цели. | — |
| `moss_slug_combat_hurt.webp` | Отдача от удара, корпус отшатнулся. | — |
| `moss_slug_combat_stunned.webp` | Оглушение, потеря равновесия и расфокусированный взгляд. | — |
| `moss_slug_combat_debuff.webp` | Ослабление, просевший корпус и тусклый силуэт. | — |
| `moss_slug_combat_defeated.webp` | Поражение, тело осело на землю. | — |
| `moss_slug_combat_fast_attack.webp` | Короткий резкий бросок. | Да |
| `moss_slug_combat_heavy_attack.webp` | Мощный удар всей массой. | Да |
| `moss_slug_combat_critical.webp` | Пиковый момент точного удара. | Да |
| `moss_slug_combat_defend.webp` | Прикрывает уязвимую часть тела. | Да |
| `moss_slug_combat_dodge.webp` | Уходит с линии удара. | Да |
| `moss_slug_combat_frozen.webp` | Лёд сковал тело. | Да |
| `moss_slug_combat_webbed.webp` | Паутина стягивает конечности. | Да |
| `moss_slug_combat_entangled.webp` | Щупальца удерживают корпус. | Да |
| `moss_slug_combat_paralyzed.webp` | Разряд, напряжённая неподвижная поза. | Да |
| `moss_slug_combat_burning.webp` | Пламя по краям силуэта. | Да |
| `moss_slug_combat_poisoned.webp` | Судорога, зеленоватая дымка. | Да |
| `moss_slug_combat_fear.webp` | Пятится, сжимается от страха. | Да |
| `moss_slug_combat_confused.webp` | Дезориентация, неуверенный разворот. | Да |
| `moss_slug_combat_buff.webp` | Собранная поза, сияние усиления. | Да |
| `moss_slug_combat_skill.webp` | Характерный приём вида по бестиарию. | Да |
| `moss_slug_combat_cast_magic.webp` | Сосредоточение перед заклинанием. | Да |
| `moss_slug_combat_heal.webp` | Восстановление, мягкий свет вокруг ран. | Да |

### `game/images/characters/cave_rat/sprites/combat/`

| Файл | Поза | Резерв |
| --- | --- | --- |
| `cave_rat_combat_attack.webp` | Выпад в сторону цели. | — |
| `cave_rat_combat_hurt.webp` | Отдача от удара, корпус отшатнулся. | — |
| `cave_rat_combat_stunned.webp` | Оглушение, потеря равновесия и расфокусированный взгляд. | — |
| `cave_rat_combat_debuff.webp` | Ослабление, просевший корпус и тусклый силуэт. | — |
| `cave_rat_combat_defeated.webp` | Поражение, тело осело на землю. | — |
| `cave_rat_combat_fast_attack.webp` | Короткий резкий бросок. | Да |
| `cave_rat_combat_heavy_attack.webp` | Мощный удар всей массой. | Да |
| `cave_rat_combat_critical.webp` | Пиковый момент точного удара. | Да |
| `cave_rat_combat_defend.webp` | Прикрывает уязвимую часть тела. | Да |
| `cave_rat_combat_dodge.webp` | Уходит с линии удара. | Да |
| `cave_rat_combat_frozen.webp` | Лёд сковал тело. | Да |
| `cave_rat_combat_webbed.webp` | Паутина стягивает конечности. | Да |
| `cave_rat_combat_entangled.webp` | Щупальца удерживают корпус. | Да |
| `cave_rat_combat_paralyzed.webp` | Разряд, напряжённая неподвижная поза. | Да |
| `cave_rat_combat_burning.webp` | Пламя по краям силуэта. | Да |
| `cave_rat_combat_poisoned.webp` | Судорога, зеленоватая дымка. | Да |
| `cave_rat_combat_fear.webp` | Пятится, сжимается от страха. | Да |
| `cave_rat_combat_confused.webp` | Дезориентация, неуверенный разворот. | Да |
| `cave_rat_combat_buff.webp` | Собранная поза, сияние усиления. | Да |
| `cave_rat_combat_skill.webp` | Характерный приём вида по бестиарию. | Да |
| `cave_rat_combat_cast_magic.webp` | Сосредоточение перед заклинанием. | Да |
| `cave_rat_combat_heal.webp` | Восстановление, мягкий свет вокруг ран. | Да |

### `game/images/characters/rootling/sprites/combat/`

| Файл | Поза | Резерв |
| --- | --- | --- |
| `rootling_combat_attack.webp` | Выпад в сторону цели. | — |
| `rootling_combat_hurt.webp` | Отдача от удара, корпус отшатнулся. | — |
| `rootling_combat_stunned.webp` | Оглушение, потеря равновесия и расфокусированный взгляд. | — |
| `rootling_combat_debuff.webp` | Ослабление, просевший корпус и тусклый силуэт. | — |
| `rootling_combat_defeated.webp` | Поражение, тело осело на землю. | — |
| `rootling_combat_fast_attack.webp` | Короткий резкий бросок. | Да |
| `rootling_combat_heavy_attack.webp` | Мощный удар всей массой. | Да |
| `rootling_combat_critical.webp` | Пиковый момент точного удара. | Да |
| `rootling_combat_defend.webp` | Прикрывает уязвимую часть тела. | Да |
| `rootling_combat_dodge.webp` | Уходит с линии удара. | Да |
| `rootling_combat_frozen.webp` | Лёд сковал тело. | Да |
| `rootling_combat_webbed.webp` | Паутина стягивает конечности. | Да |
| `rootling_combat_entangled.webp` | Щупальца удерживают корпус. | Да |
| `rootling_combat_paralyzed.webp` | Разряд, напряжённая неподвижная поза. | Да |
| `rootling_combat_burning.webp` | Пламя по краям силуэта. | Да |
| `rootling_combat_poisoned.webp` | Судорога, зеленоватая дымка. | Да |
| `rootling_combat_fear.webp` | Пятится, сжимается от страха. | Да |
| `rootling_combat_confused.webp` | Дезориентация, неуверенный разворот. | Да |
| `rootling_combat_buff.webp` | Собранная поза, сияние усиления. | Да |
| `rootling_combat_skill.webp` | Характерный приём вида по бестиарию. | Да |
| `rootling_combat_cast_magic.webp` | Сосредоточение перед заклинанием. | Да |
| `rootling_combat_heal.webp` | Восстановление, мягкий свет вокруг ран. | Да |

### `game/images/characters/frost_crawler/sprites/combat/`

| Файл | Поза | Резерв |
| --- | --- | --- |
| `frost_crawler_combat_attack.webp` | Выпад в сторону цели. | — |
| `frost_crawler_combat_hurt.webp` | Отдача от удара, корпус отшатнулся. | — |
| `frost_crawler_combat_stunned.webp` | Оглушение, потеря равновесия и расфокусированный взгляд. | — |
| `frost_crawler_combat_debuff.webp` | Ослабление, просевший корпус и тусклый силуэт. | — |
| `frost_crawler_combat_defeated.webp` | Поражение, тело осело на землю. | — |
| `frost_crawler_combat_fast_attack.webp` | Короткий резкий бросок. | Да |
| `frost_crawler_combat_heavy_attack.webp` | Мощный удар всей массой. | Да |
| `frost_crawler_combat_critical.webp` | Пиковый момент точного удара. | Да |
| `frost_crawler_combat_defend.webp` | Прикрывает уязвимую часть тела. | Да |
| `frost_crawler_combat_dodge.webp` | Уходит с линии удара. | Да |
| `frost_crawler_combat_frozen.webp` | Лёд сковал тело. | Да |
| `frost_crawler_combat_webbed.webp` | Паутина стягивает конечности. | Да |
| `frost_crawler_combat_entangled.webp` | Щупальца удерживают корпус. | Да |
| `frost_crawler_combat_paralyzed.webp` | Разряд, напряжённая неподвижная поза. | Да |
| `frost_crawler_combat_burning.webp` | Пламя по краям силуэта. | Да |
| `frost_crawler_combat_poisoned.webp` | Судорога, зеленоватая дымка. | Да |
| `frost_crawler_combat_fear.webp` | Пятится, сжимается от страха. | Да |
| `frost_crawler_combat_confused.webp` | Дезориентация, неуверенный разворот. | Да |
| `frost_crawler_combat_buff.webp` | Собранная поза, сияние усиления. | Да |
| `frost_crawler_combat_skill.webp` | Характерный приём вида по бестиарию. | Да |
| `frost_crawler_combat_cast_magic.webp` | Сосредоточение перед заклинанием. | Да |
| `frost_crawler_combat_heal.webp` | Восстановление, мягкий свет вокруг ран. | Да |

### `game/images/characters/crystal_crab/sprites/combat/`

| Файл | Поза | Резерв |
| --- | --- | --- |
| `crystal_crab_combat_attack.webp` | Выпад в сторону цели. | — |
| `crystal_crab_combat_hurt.webp` | Отдача от удара, корпус отшатнулся. | — |
| `crystal_crab_combat_stunned.webp` | Оглушение, потеря равновесия и расфокусированный взгляд. | — |
| `crystal_crab_combat_debuff.webp` | Ослабление, просевший корпус и тусклый силуэт. | — |
| `crystal_crab_combat_defeated.webp` | Поражение, тело осело на землю. | — |
| `crystal_crab_combat_fast_attack.webp` | Короткий резкий бросок. | Да |
| `crystal_crab_combat_heavy_attack.webp` | Мощный удар всей массой. | Да |
| `crystal_crab_combat_critical.webp` | Пиковый момент точного удара. | Да |
| `crystal_crab_combat_defend.webp` | Прикрывает уязвимую часть тела. | Да |
| `crystal_crab_combat_dodge.webp` | Уходит с линии удара. | Да |
| `crystal_crab_combat_frozen.webp` | Лёд сковал тело. | Да |
| `crystal_crab_combat_webbed.webp` | Паутина стягивает конечности. | Да |
| `crystal_crab_combat_entangled.webp` | Щупальца удерживают корпус. | Да |
| `crystal_crab_combat_paralyzed.webp` | Разряд, напряжённая неподвижная поза. | Да |
| `crystal_crab_combat_burning.webp` | Пламя по краям силуэта. | Да |
| `crystal_crab_combat_poisoned.webp` | Судорога, зеленоватая дымка. | Да |
| `crystal_crab_combat_fear.webp` | Пятится, сжимается от страха. | Да |
| `crystal_crab_combat_confused.webp` | Дезориентация, неуверенный разворот. | Да |
| `crystal_crab_combat_buff.webp` | Собранная поза, сияние усиления. | Да |
| `crystal_crab_combat_skill.webp` | Характерный приём вида по бестиарию. | Да |
| `crystal_crab_combat_cast_magic.webp` | Сосредоточение перед заклинанием. | Да |
| `crystal_crab_combat_heal.webp` | Восстановление, мягкий свет вокруг ран. | Да |

### `game/images/characters/mana_wisp/sprites/combat/`

| Файл | Поза | Резерв |
| --- | --- | --- |
| `mana_wisp_combat_attack.webp` | Выпад в сторону цели. | — |
| `mana_wisp_combat_hurt.webp` | Отдача от удара, корпус отшатнулся. | — |
| `mana_wisp_combat_stunned.webp` | Оглушение, потеря равновесия и расфокусированный взгляд. | — |
| `mana_wisp_combat_debuff.webp` | Ослабление, просевший корпус и тусклый силуэт. | — |
| `mana_wisp_combat_defeated.webp` | Поражение, тело осело на землю. | — |
| `mana_wisp_combat_fast_attack.webp` | Короткий резкий бросок. | Да |
| `mana_wisp_combat_heavy_attack.webp` | Мощный удар всей массой. | Да |
| `mana_wisp_combat_critical.webp` | Пиковый момент точного удара. | Да |
| `mana_wisp_combat_defend.webp` | Прикрывает уязвимую часть тела. | Да |
| `mana_wisp_combat_dodge.webp` | Уходит с линии удара. | Да |
| `mana_wisp_combat_frozen.webp` | Лёд сковал тело. | Да |
| `mana_wisp_combat_webbed.webp` | Паутина стягивает конечности. | Да |
| `mana_wisp_combat_entangled.webp` | Щупальца удерживают корпус. | Да |
| `mana_wisp_combat_paralyzed.webp` | Разряд, напряжённая неподвижная поза. | Да |
| `mana_wisp_combat_burning.webp` | Пламя по краям силуэта. | Да |
| `mana_wisp_combat_poisoned.webp` | Судорога, зеленоватая дымка. | Да |
| `mana_wisp_combat_fear.webp` | Пятится, сжимается от страха. | Да |
| `mana_wisp_combat_confused.webp` | Дезориентация, неуверенный разворот. | Да |
| `mana_wisp_combat_buff.webp` | Собранная поза, сияние усиления. | Да |
| `mana_wisp_combat_skill.webp` | Характерный приём вида по бестиарию. | Да |
| `mana_wisp_combat_cast_magic.webp` | Сосредоточение перед заклинанием. | Да |
| `mana_wisp_combat_heal.webp` | Восстановление, мягкий свет вокруг ран. | Да |

### `game/images/characters/sporecap/sprites/combat/`

| Файл | Поза | Резерв |
| --- | --- | --- |
| `sporecap_combat_attack.webp` | Выпад в сторону цели. | — |
| `sporecap_combat_hurt.webp` | Отдача от удара, корпус отшатнулся. | — |
| `sporecap_combat_stunned.webp` | Оглушение, потеря равновесия и расфокусированный взгляд. | — |
| `sporecap_combat_debuff.webp` | Ослабление, просевший корпус и тусклый силуэт. | — |
| `sporecap_combat_defeated.webp` | Поражение, тело осело на землю. | — |
| `sporecap_combat_fast_attack.webp` | Короткий резкий бросок. | Да |
| `sporecap_combat_heavy_attack.webp` | Мощный удар всей массой. | Да |
| `sporecap_combat_critical.webp` | Пиковый момент точного удара. | Да |
| `sporecap_combat_defend.webp` | Прикрывает уязвимую часть тела. | Да |
| `sporecap_combat_dodge.webp` | Уходит с линии удара. | Да |
| `sporecap_combat_frozen.webp` | Лёд сковал тело. | Да |
| `sporecap_combat_webbed.webp` | Паутина стягивает конечности. | Да |
| `sporecap_combat_entangled.webp` | Щупальца удерживают корпус. | Да |
| `sporecap_combat_paralyzed.webp` | Разряд, напряжённая неподвижная поза. | Да |
| `sporecap_combat_burning.webp` | Пламя по краям силуэта. | Да |
| `sporecap_combat_poisoned.webp` | Судорога, зеленоватая дымка. | Да |
| `sporecap_combat_fear.webp` | Пятится, сжимается от страха. | Да |
| `sporecap_combat_confused.webp` | Дезориентация, неуверенный разворот. | Да |
| `sporecap_combat_buff.webp` | Собранная поза, сияние усиления. | Да |
| `sporecap_combat_skill.webp` | Характерный приём вида по бестиарию. | Да |
| `sporecap_combat_cast_magic.webp` | Сосредоточение перед заклинанием. | Да |
| `sporecap_combat_heal.webp` | Восстановление, мягкий свет вокруг ран. | Да |

### `game/images/characters/basalt_construct/sprites/combat/`

| Файл | Поза | Резерв |
| --- | --- | --- |
| `basalt_construct_combat_attack.webp` | Выпад в сторону цели. | — |
| `basalt_construct_combat_hurt.webp` | Отдача от удара, корпус отшатнулся. | — |
| `basalt_construct_combat_stunned.webp` | Оглушение, потеря равновесия и расфокусированный взгляд. | — |
| `basalt_construct_combat_debuff.webp` | Ослабление, просевший корпус и тусклый силуэт. | — |
| `basalt_construct_combat_defeated.webp` | Поражение, тело осело на землю. | — |
| `basalt_construct_combat_fast_attack.webp` | Короткий резкий бросок. | Да |
| `basalt_construct_combat_heavy_attack.webp` | Мощный удар всей массой. | Да |
| `basalt_construct_combat_critical.webp` | Пиковый момент точного удара. | Да |
| `basalt_construct_combat_defend.webp` | Прикрывает уязвимую часть тела. | Да |
| `basalt_construct_combat_dodge.webp` | Уходит с линии удара. | Да |
| `basalt_construct_combat_frozen.webp` | Лёд сковал тело. | Да |
| `basalt_construct_combat_webbed.webp` | Паутина стягивает конечности. | Да |
| `basalt_construct_combat_entangled.webp` | Щупальца удерживают корпус. | Да |
| `basalt_construct_combat_paralyzed.webp` | Разряд, напряжённая неподвижная поза. | Да |
| `basalt_construct_combat_burning.webp` | Пламя по краям силуэта. | Да |
| `basalt_construct_combat_poisoned.webp` | Судорога, зеленоватая дымка. | Да |
| `basalt_construct_combat_fear.webp` | Пятится, сжимается от страха. | Да |
| `basalt_construct_combat_confused.webp` | Дезориентация, неуверенный разворот. | Да |
| `basalt_construct_combat_buff.webp` | Собранная поза, сияние усиления. | Да |
| `basalt_construct_combat_skill.webp` | Характерный приём вида по бестиарию. | Да |
| `basalt_construct_combat_cast_magic.webp` | Сосредоточение перед заклинанием. | Да |
| `basalt_construct_combat_heal.webp` | Восстановление, мягкий свет вокруг ран. | Да |

### `game/images/characters/ash_salamander/sprites/combat/`

| Файл | Поза | Резерв |
| --- | --- | --- |
| `ash_salamander_combat_attack.webp` | Выпад в сторону цели. | — |
| `ash_salamander_combat_hurt.webp` | Отдача от удара, корпус отшатнулся. | — |
| `ash_salamander_combat_stunned.webp` | Оглушение, потеря равновесия и расфокусированный взгляд. | — |
| `ash_salamander_combat_debuff.webp` | Ослабление, просевший корпус и тусклый силуэт. | — |
| `ash_salamander_combat_defeated.webp` | Поражение, тело осело на землю. | — |
| `ash_salamander_combat_fast_attack.webp` | Короткий резкий бросок. | Да |
| `ash_salamander_combat_heavy_attack.webp` | Мощный удар всей массой. | Да |
| `ash_salamander_combat_critical.webp` | Пиковый момент точного удара. | Да |
| `ash_salamander_combat_defend.webp` | Прикрывает уязвимую часть тела. | Да |
| `ash_salamander_combat_dodge.webp` | Уходит с линии удара. | Да |
| `ash_salamander_combat_frozen.webp` | Лёд сковал тело. | Да |
| `ash_salamander_combat_webbed.webp` | Паутина стягивает конечности. | Да |
| `ash_salamander_combat_entangled.webp` | Щупальца удерживают корпус. | Да |
| `ash_salamander_combat_paralyzed.webp` | Разряд, напряжённая неподвижная поза. | Да |
| `ash_salamander_combat_burning.webp` | Пламя по краям силуэта. | Да |
| `ash_salamander_combat_poisoned.webp` | Судорога, зеленоватая дымка. | Да |
| `ash_salamander_combat_fear.webp` | Пятится, сжимается от страха. | Да |
| `ash_salamander_combat_confused.webp` | Дезориентация, неуверенный разворот. | Да |
| `ash_salamander_combat_buff.webp` | Собранная поза, сияние усиления. | Да |
| `ash_salamander_combat_skill.webp` | Характерный приём вида по бестиарию. | Да |
| `ash_salamander_combat_cast_magic.webp` | Сосредоточение перед заклинанием. | Да |
| `ash_salamander_combat_heal.webp` | Восстановление, мягкий свет вокруг ран. | Да |

### `game/images/characters/blade_stalker/sprites/combat/`

| Файл | Поза | Резерв |
| --- | --- | --- |
| `blade_stalker_combat_attack.webp` | Выпад в сторону цели. | — |
| `blade_stalker_combat_hurt.webp` | Отдача от удара, корпус отшатнулся. | — |
| `blade_stalker_combat_stunned.webp` | Оглушение, потеря равновесия и расфокусированный взгляд. | — |
| `blade_stalker_combat_debuff.webp` | Ослабление, просевший корпус и тусклый силуэт. | — |
| `blade_stalker_combat_defeated.webp` | Поражение, тело осело на землю. | — |
| `blade_stalker_combat_fast_attack.webp` | Короткий резкий бросок. | Да |
| `blade_stalker_combat_heavy_attack.webp` | Мощный удар всей массой. | Да |
| `blade_stalker_combat_critical.webp` | Пиковый момент точного удара. | Да |
| `blade_stalker_combat_defend.webp` | Прикрывает уязвимую часть тела. | Да |
| `blade_stalker_combat_dodge.webp` | Уходит с линии удара. | Да |
| `blade_stalker_combat_frozen.webp` | Лёд сковал тело. | Да |
| `blade_stalker_combat_webbed.webp` | Паутина стягивает конечности. | Да |
| `blade_stalker_combat_entangled.webp` | Щупальца удерживают корпус. | Да |
| `blade_stalker_combat_paralyzed.webp` | Разряд, напряжённая неподвижная поза. | Да |
| `blade_stalker_combat_burning.webp` | Пламя по краям силуэта. | Да |
| `blade_stalker_combat_poisoned.webp` | Судорога, зеленоватая дымка. | Да |
| `blade_stalker_combat_fear.webp` | Пятится, сжимается от страха. | Да |
| `blade_stalker_combat_confused.webp` | Дезориентация, неуверенный разворот. | Да |
| `blade_stalker_combat_buff.webp` | Собранная поза, сияние усиления. | Да |
| `blade_stalker_combat_skill.webp` | Характерный приём вида по бестиарию. | Да |
| `blade_stalker_combat_cast_magic.webp` | Сосредоточение перед заклинанием. | Да |
| `blade_stalker_combat_heal.webp` | Восстановление, мягкий свет вокруг ран. | Да |

### `game/images/characters/acid_centipede/sprites/combat/`

| Файл | Поза | Резерв |
| --- | --- | --- |
| `acid_centipede_combat_attack.webp` | Выпад в сторону цели. | — |
| `acid_centipede_combat_hurt.webp` | Отдача от удара, корпус отшатнулся. | — |
| `acid_centipede_combat_stunned.webp` | Оглушение, потеря равновесия и расфокусированный взгляд. | — |
| `acid_centipede_combat_debuff.webp` | Ослабление, просевший корпус и тусклый силуэт. | — |
| `acid_centipede_combat_defeated.webp` | Поражение, тело осело на землю. | — |
| `acid_centipede_combat_fast_attack.webp` | Короткий резкий бросок. | Да |
| `acid_centipede_combat_heavy_attack.webp` | Мощный удар всей массой. | Да |
| `acid_centipede_combat_critical.webp` | Пиковый момент точного удара. | Да |
| `acid_centipede_combat_defend.webp` | Прикрывает уязвимую часть тела. | Да |
| `acid_centipede_combat_dodge.webp` | Уходит с линии удара. | Да |
| `acid_centipede_combat_frozen.webp` | Лёд сковал тело. | Да |
| `acid_centipede_combat_webbed.webp` | Паутина стягивает конечности. | Да |
| `acid_centipede_combat_entangled.webp` | Щупальца удерживают корпус. | Да |
| `acid_centipede_combat_paralyzed.webp` | Разряд, напряжённая неподвижная поза. | Да |
| `acid_centipede_combat_burning.webp` | Пламя по краям силуэта. | Да |
| `acid_centipede_combat_poisoned.webp` | Судорога, зеленоватая дымка. | Да |
| `acid_centipede_combat_fear.webp` | Пятится, сжимается от страха. | Да |
| `acid_centipede_combat_confused.webp` | Дезориентация, неуверенный разворот. | Да |
| `acid_centipede_combat_buff.webp` | Собранная поза, сияние усиления. | Да |
| `acid_centipede_combat_skill.webp` | Характерный приём вида по бестиарию. | Да |
| `acid_centipede_combat_cast_magic.webp` | Сосредоточение перед заклинанием. | Да |
| `acid_centipede_combat_heal.webp` | Восстановление, мягкий свет вокруг ран. | Да |

### `game/images/characters/sewer_weaver/sprites/combat/`

| Файл | Поза | Резерв |
| --- | --- | --- |
| `sewer_weaver_combat.webp` | Боевая стойка в полный рост | — |
| `sewer_weaver_combat_attack.webp` | Выпад в сторону цели. | — |
| `sewer_weaver_combat_hurt.webp` | Отдача от удара, корпус отшатнулся. | — |
| `sewer_weaver_combat_stunned.webp` | Оглушение, потеря равновесия и расфокусированный взгляд. | — |
| `sewer_weaver_combat_debuff.webp` | Ослабление, просевший корпус и тусклый силуэт. | — |
| `sewer_weaver_combat_defeated.webp` | Поражение, тело осело на землю. | — |
| `sewer_weaver_combat_fast_attack.webp` | Короткий резкий бросок. | Да |
| `sewer_weaver_combat_heavy_attack.webp` | Мощный удар всей массой. | Да |
| `sewer_weaver_combat_critical.webp` | Пиковый момент точного удара. | Да |
| `sewer_weaver_combat_defend.webp` | Прикрывает уязвимую часть тела. | Да |
| `sewer_weaver_combat_dodge.webp` | Уходит с линии удара. | Да |
| `sewer_weaver_combat_frozen.webp` | Лёд сковал тело. | Да |
| `sewer_weaver_combat_webbed.webp` | Паутина стягивает конечности. | Да |
| `sewer_weaver_combat_entangled.webp` | Щупальца удерживают корпус. | Да |
| `sewer_weaver_combat_paralyzed.webp` | Разряд, напряжённая неподвижная поза. | Да |
| `sewer_weaver_combat_burning.webp` | Пламя по краям силуэта. | Да |
| `sewer_weaver_combat_poisoned.webp` | Судорога, зеленоватая дымка. | Да |
| `sewer_weaver_combat_fear.webp` | Пятится, сжимается от страха. | Да |
| `sewer_weaver_combat_confused.webp` | Дезориентация, неуверенный разворот. | Да |
| `sewer_weaver_combat_buff.webp` | Собранная поза, сияние усиления. | Да |
| `sewer_weaver_combat_skill.webp` | Характерный приём вида по бестиарию. | Да |
| `sewer_weaver_combat_cast_magic.webp` | Сосредоточение перед заклинанием. | Да |
| `sewer_weaver_combat_heal.webp` | Восстановление, мягкий свет вокруг ран. | Да |
