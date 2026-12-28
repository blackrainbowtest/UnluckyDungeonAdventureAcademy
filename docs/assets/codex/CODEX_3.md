# Codex 3 — локации и эффекты, монстры и предметы

В работе **90 основных изображений**. Отдельно указано **136 резервных поз**. Всего 226 файлов.

## Как работать

1. Работай от корня репозитория только с файлами из своих таблиц. Путь складывается из заголовка папки и имени в строке. Два других агента ведут свои списки.
2. Сначала выполни основные строки. Если изображение уже появилось, в том числе в другом формате, пропусти его. Если нет нужного контента или референса, укажи причину в отчёте.
3. Резервные позы создавай только после подтверждения соответствующего действия или эффекта для конкретного монстра в коде. Не размножай неподдерживаемые позы.
4. Для каждой готовой картинки поставь ✅ в её строке. Не меняй чужие списки и код игры. В конце перечисли созданные, пропущенные и неподтверждённые позиции.

## Монстры

**Во всех исходных боевых спрайтах монстр смотрит вправо →.** Направляй голову, корпус и выпад к правому краю холста. Сохраняй эту ориентацию во всех позах, включая защиту, получение урона и поражение. [Игра отражает спрайт влево](../../../game/features/combat/squad_battle_screen.rpy#L65). Если образец смотрит влево, используй его для деталей внешности. Готовые файлы и код отражения не меняй.

Перед отметкой ✅ открой новый файл и проверь направление и точку опоры. [Размер на поле](../../../game/features/combat/battle_grid.rpy) зависит от числа клеток (1, 2, 3, 4, 6 или 9) и расстояния до камеры. Для всех рядов используй один кадр каждой позы без сетки и фоновых эффектов.

Для каждого из восьми противников используй его собственный спрайт как образец. Если нет базового кадра, начни с него. Затем сделай портрет и особые позы, атаку, реакцию на удар, оглушение, ослабление и поражение. Сверяйся с [описаниями](../MISSING_ASSETS.md#L5), [энциклопедией](../../../game/features/encyclopedia/monster_encyclopedia.rpy) и [реестром](../../../game/features/combat/enemy_growth.rpy).

Сохраняй ракурс, анатомию, масштаб, холст и точку опоры. Для новых существ используй прозрачный холст 1024 × 1024, для портретов 384 × 384. Без текста и рамок. Проверь читаемость силуэта и в дальнем ряду.

[Экран боя](../../../game/features/combat/squad_battle_screen.rpy#L34) ищет базовые WebP и кадры поражения. Для боевой стойки используй расширение из таблицы. Подключение дополнительных реакций в игре выполняется отдельно.

### `game/images/characters/acid_centipede/sprites/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `acid_centipede_part_broken.png` | Крупная передняя ходильная нога обломана у сустава, передняя часть тела наклонена вниз. | [MISSING_ASSETS](../MISSING_ASSETS.md#L46) ✅ |

### `game/images/characters/acid_centipede/sprites/combat/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `acid_centipede_combat_attack.webp` | Выпад в сторону цели. | — ✅ |
| `acid_centipede_combat_hurt.webp` | Отдача от удара, корпус отшатнулся. | — ✅ |
| `acid_centipede_combat_stunned.webp` | Оглушение, потеря равновесия и расфокусированный взгляд. | — ✅ |
| `acid_centipede_combat_debuff.webp` | Ослабление, просевший корпус и тусклый силуэт. | — ✅ |
| `acid_centipede_combat_defeated.webp` | Поражение, тело осело на землю. | — ✅ |

### `game/images/characters/basalt_construct/sprites/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `basalt_construct_part_broken.png` | Одна нога с расколотой пластиной у колена, голем переносит вес на целую ногу. | [MISSING_ASSETS](../MISSING_ASSETS.md#L45) ✅ |

### `game/images/characters/basalt_construct/sprites/combat/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `basalt_construct_combat.webp` | Весь противник в боевой стойке. | [MISSING_ASSETS](../MISSING_ASSETS.md#L20) ✅ |
| `basalt_construct_combat_attack.webp` | Выпад в сторону цели. | — ✅ |
| `basalt_construct_combat_hurt.webp` | Отдача от удара, корпус отшатнулся. | — ✅ |
| `basalt_construct_combat_stunned.webp` | Оглушение, потеря равновесия и расфокусированный взгляд. | — ✅ |
| `basalt_construct_combat_debuff.webp` | Ослабление, просевший корпус и тусклый силуэт. | — ✅ |
| `basalt_construct_combat_defeated.webp` | Поражение, тело осело на землю. | — ✅ |

### `game/images/ui/encyclopedia/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `basalt_construct.webp` | Портрет для энциклопедии — Базальтовый голем Крупный план для портрета. | [MISSING_ASSETS](../MISSING_ASSETS.md#L21) ✅ |
| `forest_queen.webp` | Королева пауков, выделить признаки босса. | — ✅ |
| `sewer_weaver.webp` | Портрет для энциклопедии — Ткачиха стоков | — ✅ |
| `silk_spider.webp` | Паук-прядильщик, характерные глаза и жвалы. | — ✅ |

### `game/images/characters/cave_moth/sprites/combat/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `cave_moth_combat_attack.webp` | Выпад в сторону цели. | — ✅ |
| `cave_moth_combat_hurt.webp` | Отдача от удара, корпус отшатнулся. | — ✅ |
| `cave_moth_combat_stunned.webp` | Оглушение, потеря равновесия и расфокусированный взгляд. | — ✅ |
| `cave_moth_combat_debuff.webp` | Ослабление, просевший корпус и тусклый силуэт. | — ✅ |
| `cave_moth_combat_defeated.webp` | Поражение, тело осело на землю. | — ✅ |

### `game/images/characters/ember_lizard/sprites/combat/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `ember_lizard_combat_attack.webp` | Выпад в сторону цели. | — ✅ |
| `ember_lizard_combat_hurt.webp` | Отдача от удара, корпус отшатнулся. | — ✅ |
| `ember_lizard_combat_stunned.webp` | Оглушение, потеря равновесия и расфокусированный взгляд. | — ✅ |
| `ember_lizard_combat_debuff.webp` | Ослабление, просевший корпус и тусклый силуэт. | — ✅ |
| `ember_lizard_combat_defeated.webp` | Поражение, тело осело на землю. | — ✅ |

### `game/images/characters/forest_queen/sprites/combat/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `forest_queen_combat.webp` | Боевой спрайт forest_queen | [MISSING_ASSETS](../MISSING_ASSETS.md#L451) ✅ |
| `forest_queen_combat_attack.webp` | Выпад в сторону цели. | — ✅ |
| `forest_queen_combat_hurt.webp` | Отдача от удара, корпус отшатнулся. | — ✅ |
| `forest_queen_combat_stunned.webp` | Оглушение, потеря равновесия и расфокусированный взгляд. | — ✅ |
| `forest_queen_combat_debuff.webp` | Ослабление, просевший корпус и тусклый силуэт. | — ✅ |
| `forest_queen_combat_defeated.webp` | Поражение, тело осело на землю. | — ✅ |

### `game/images/characters/sewer_weaver/sprites/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `sewer_weaver_neutral.png` | Облик босса с человеческим торсом и паучьими лапами. | [MISSING_ASSETS](../MISSING_ASSETS.md#L421) ✅ |

### `game/images/characters/sewer_weaver/sprites/combat/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `sewer_weaver_combat.webp` | Боевая стойка в полный рост | — ✅ |
| `sewer_weaver_combat_attack.webp` | Выпад в сторону цели. | — ✅ |
| `sewer_weaver_combat_hurt.webp` | Отдача от удара, корпус отшатнулся. | — ✅ |
| `sewer_weaver_combat_stunned.webp` | Оглушение, потеря равновесия и расфокусированный взгляд. | — ✅ |
| `sewer_weaver_combat_debuff.webp` | Ослабление, просевший корпус и тусклый силуэт. | — ✅ |
| `sewer_weaver_combat_defeated.webp` | Поражение, тело осело на землю. | — ✅ |

### `game/images/characters/silk_spider/sprites/combat/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `silk_spider_combat.webp` | Боевой спрайт silk_spider | [MISSING_ASSETS](../MISSING_ASSETS.md#L451) ✅ |
| `silk_spider_combat_attack.webp` | Выпад в сторону цели. | — ✅ |
| `silk_spider_combat_hurt.webp` | Отдача от удара, корпус отшатнулся. | — ✅ |
| `silk_spider_combat_stunned.webp` | Оглушение, потеря равновесия и расфокусированный взгляд. | — ✅ |
| `silk_spider_combat_debuff.webp` | Ослабление, просевший корпус и тусклый силуэт. | — ✅ |
| `silk_spider_combat_defeated.webp` | Поражение, тело осело на землю. | — ✅ |

### `game/images/characters/venom_spider/sprites/combat/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `venom_spider_combat_attack.webp` | Выпад в сторону цели. | — ✅ |
| `venom_spider_combat_hurt.webp` | Отдача от удара, корпус отшатнулся. | — ✅ |
| `venom_spider_combat_stunned.webp` | Оглушение, потеря равновесия и расфокусированный взгляд. | — ✅ |
| `venom_spider_combat_debuff.webp` | Ослабление, просевший корпус и тусклый силуэт. | — ✅ |
| `venom_spider_combat_defeated.webp` | Поражение, тело осело на землю. | — ✅ |

## Локации

Непрозрачные фоны 2560 × 1440 без персонажей и интерфейса. Сохраняй свободный передний план для диалогов.

### `game/images/locations/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `gym.webp` | Спортзал академии с тренировочным инвентарём у стен. [Сцена](../../../game/world/locations.rpy#L210) | — ✅ |
| `school_shower.webp` | Пустая душевая академии, плитка, перегородки и скамья. [Сцена](../../../game/world/locations.rpy#L211) | — ✅ |
| `forest_ritual.webp` | Поляна обряда, клетка со светящимися мотыльками и фонари среди деревьев. [Сцена](../../../game/story/last_bus/route.rpy#L133) | — ✅ |
| `orphanage.webp` | Спальня приюта, ряд простых кроватей и личные вещи воспитанников. [Сцена](../../../game/story/last_bus/route.rpy#L286) | — ✅ |
| `old_depot.webp` | Старое депо с постом караула, воротами и глубокими тенями. [Сцена](../../../game/story/last_bus/route.rpy#L303) | — ✅ |
| `forest_bus_exterior.webp` | Остановка у леса. Покажи автобус снаружи, сверяйся с салоном и фоном bus_stop. [Сцена](../../../game/story/day_03/beginner_forest_route.rpy#L6) | — ✅ |

## Эффекты

[Статусы в бою](../../../game/features/combat/squad_battle_screen.rpy#L706). Прозрачный квадрат, читаемый при 46 × 46. Для бонусов ориентируйся на одноимённые значки stats. Символ должен отличаться от базовой характеристики.

### `game/images/ui/combat/effects/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `daze.webp` | Ошеломление, звёздочки над головой. | — ✅ |
| `wet.webp` | Промокание, капли воды. | — ✅ |
| `tentacles.webp` | Захват мимика, скрученные щупальца. | — ✅ |
| `atk.webp` | Бонус атаки, меч. | — ✅ |
| `vit.webp` | Бонус живучести, сердце. | — ✅ |
| `eva.webp` | Бонус уклонения, уходящий силуэт. | — ✅ |
| `spd.webp` | Бонус скорости, крыло. | — ✅ |
| `def.webp` | Бонус защиты, щит. | — ✅ |

## Предметы

Прозрачные иконки 256 × 256 без рамок и текста. [Каталог зелий](../../../game/features/crafting/tonics.rpy#L29) задаёт три разных файла на свойство. Внутри серии сохраняй цвет жидкости и знак свойства, меняй объём и силуэт флакона.

### `game/images/items/small/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `tonic_armor_penetration.webp` | Кислотный клинок · малое | — ✅ |
| `tonic_armor_penetration_medium.webp` | Кислотный клинок · среднее | — ✅ |
| `tonic_armor_penetration_large.webp` | Кислотный клинок · большое | — ✅ |
| `tonic_magic_penetration.webp` | Разрыв чар · малое | — ✅ |
| `tonic_magic_penetration_medium.webp` | Разрыв чар · среднее | — ✅ |
| `tonic_magic_penetration_large.webp` | Разрыв чар · большое | — ✅ |
| `tonic_block_chance.webp` | Несокрушимость · малое | — ✅ |
| `tonic_block_chance_medium.webp` | Несокрушимость · среднее | — ✅ |
| `tonic_block_chance_large.webp` | Несокрушимость · большое | — ✅ |
| `tonic_lifesteal.webp` | Рубиновая кровь · малое | — ✅ |
| `tonic_lifesteal_medium.webp` | Рубиновая кровь · среднее | — ✅ |
| `tonic_lifesteal_large.webp` | Рубиновая кровь · большое | — ✅ |
| `tonic_healing_bonus.webp` | Живая вода · малое | — ✅ |
| `tonic_healing_bonus_medium.webp` | Живая вода · среднее | — ✅ |
| `tonic_healing_bonus_large.webp` | Живая вода · большое | — ✅ |
| `tonic_damage_reduction.webp` | Драконья чешуя · малое | — ✅ |
| `tonic_damage_reduction_medium.webp` | Драконья чешуя · среднее | — ✅ |
| `tonic_damage_reduction_large.webp` | Драконья чешуя · большое | — ✅ |
| `tonic_combat_hp_regen.webp` | Зелье регенерации · малое | — ✅ |
| `tonic_combat_hp_regen_medium.webp` | Зелье регенерации · среднее | — ✅ |
| `tonic_combat_hp_regen_large.webp` | Зелье регенерации · большое | — ✅ |
| `tonic_mp_regen.webp` | Звёздная роса · малое | — ✅ |
| `tonic_mp_regen_medium.webp` | Звёздная роса · среднее | — ✅ |
| `tonic_mp_regen_large.webp` | Звёздная роса · большое | — ✅ |
| `gear_dragonstar.webp` | [Сердце Полярной звезды](../../../game/features/equipment/catalog.rpy#L37). Мифический клинок с огнём внутри остывшего металла, диагональная композиция. | — ✅ |

## Резервные позы монстров

Для всех резервных поз действует [то же правило](#монстры) — монстр смотрит вправо →.

Ниже только условные задания. Для каждого файла сначала подтверди механику в игре.

### `game/images/characters/acid_centipede/sprites/combat/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `acid_centipede_combat_fast_attack.webp` | Короткий резкий бросок. | — |
| `acid_centipede_combat_heavy_attack.webp` | Мощный удар всей массой. | — ✅ |
| `acid_centipede_combat_critical.webp` | Пиковый момент точного удара. | — |
| `acid_centipede_combat_defend.webp` | Прикрывает уязвимую часть тела. | — |
| `acid_centipede_combat_dodge.webp` | Уходит с линии удара. | — ✅ |
| `acid_centipede_combat_frozen.webp` | Лёд сковал тело. | — ✅ |
| `acid_centipede_combat_webbed.webp` | Паутина стягивает конечности. | — ✅ |
| `acid_centipede_combat_entangled.webp` | Щупальца удерживают корпус. | — |
| `acid_centipede_combat_paralyzed.webp` | Разряд, напряжённая неподвижная поза. | — ✅ |
| `acid_centipede_combat_burning.webp` | Пламя по краям силуэта. | — ✅ |
| `acid_centipede_combat_poisoned.webp` | Судорога, зеленоватая дымка. | — ✅ |
| `acid_centipede_combat_fear.webp` | Пятится, сжимается от страха. | — ✅ |
| `acid_centipede_combat_confused.webp` | Дезориентация, неуверенный разворот. | — ✅ |
| `acid_centipede_combat_buff.webp` | Собранная поза, сияние усиления. | — |
| `acid_centipede_combat_skill.webp` | Замах перед тяжёлым ударом. | ✅ |
| `acid_centipede_combat_cast_magic.webp` | Сосредоточение перед заклинанием. | — |
| `acid_centipede_combat_heal.webp` | Восстановление, мягкий свет вокруг ран. | — |

### `game/images/characters/basalt_construct/sprites/combat/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `basalt_construct_combat_fast_attack.webp` | Короткий резкий бросок. | — |
| `basalt_construct_combat_heavy_attack.webp` | Мощный удар всей массой. | — ✅ |
| `basalt_construct_combat_critical.webp` | Пиковый момент точного удара. | — |
| `basalt_construct_combat_defend.webp` | Прикрывает уязвимую часть тела. | — |
| `basalt_construct_combat_dodge.webp` | Уходит с линии удара. | — ✅ |
| `basalt_construct_combat_frozen.webp` | Лёд сковал тело. | — |
| `basalt_construct_combat_webbed.webp` | Паутина стягивает конечности. | — ✅ |
| `basalt_construct_combat_entangled.webp` | Щупальца удерживают корпус. | — |
| `basalt_construct_combat_paralyzed.webp` | Разряд, напряжённая неподвижная поза. | — ✅ |
| `basalt_construct_combat_burning.webp` | Пламя по краям силуэта. | — ✅ |
| `basalt_construct_combat_poisoned.webp` | Судорога, зеленоватая дымка. | — ✅ |
| `basalt_construct_combat_fear.webp` | Пятится, сжимается от страха. | — ✅ |
| `basalt_construct_combat_confused.webp` | Дезориентация, неуверенный разворот. | — ✅ |
| `basalt_construct_combat_buff.webp` | Собранная поза, сияние усиления. | — |
| `basalt_construct_combat_skill.webp` | Замах перед тяжёлым ударом. | ✅ |
| `basalt_construct_combat_cast_magic.webp` | Сосредоточение перед заклинанием. | — |
| `basalt_construct_combat_heal.webp` | Восстановление, мягкий свет вокруг ран. | — |

### `game/images/characters/cave_moth/sprites/combat/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `cave_moth_combat_fast_attack.webp` | Короткий резкий бросок. | — |
| `cave_moth_combat_heavy_attack.webp` | Мощный удар всей массой. | — |
| `cave_moth_combat_critical.webp` | Пиковый момент точного удара. | — |
| `cave_moth_combat_defend.webp` | Прикрывает уязвимую часть тела. | — |
| `cave_moth_combat_dodge.webp` | Уходит с линии удара. | — ✅ |
| `cave_moth_combat_frozen.webp` | Лёд сковал тело. | — ✅ |
| `cave_moth_combat_webbed.webp` | Паутина стягивает конечности. | — ✅ |
| `cave_moth_combat_entangled.webp` | Щупальца удерживают корпус. | — |
| `cave_moth_combat_paralyzed.webp` | Разряд, напряжённая неподвижная поза. | — ✅ |
| `cave_moth_combat_burning.webp` | Пламя по краям силуэта. | — ✅ |
| `cave_moth_combat_poisoned.webp` | Судорога, зеленоватая дымка. | — ✅ |
| `cave_moth_combat_fear.webp` | Пятится, сжимается от страха. | — ✅ |
| `cave_moth_combat_confused.webp` | Дезориентация, неуверенный разворот. | — ✅ |
| `cave_moth_combat_buff.webp` | Собранная поза, сияние усиления. | — |
| `cave_moth_combat_skill.webp` | Характерный приём вида по бестиарию. | — |
| `cave_moth_combat_cast_magic.webp` | Сосредоточение перед заклинанием. | — ✅ |
| `cave_moth_combat_heal.webp` | Восстановление, мягкий свет вокруг ран. | — |

### `game/images/characters/ember_lizard/sprites/combat/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `ember_lizard_combat_fast_attack.webp` | Короткий резкий бросок. | — |
| `ember_lizard_combat_heavy_attack.webp` | Мощный удар всей массой. | — |
| `ember_lizard_combat_critical.webp` | Пиковый момент точного удара. | — |
| `ember_lizard_combat_defend.webp` | Прикрывает уязвимую часть тела. | — |
| `ember_lizard_combat_dodge.webp` | Уходит с линии удара. | — ✅ |
| `ember_lizard_combat_frozen.webp` | Лёд сковал тело. | — ✅ |
| `ember_lizard_combat_webbed.webp` | Паутина стягивает конечности. | — ✅ |
| `ember_lizard_combat_entangled.webp` | Щупальца удерживают корпус. | — |
| `ember_lizard_combat_paralyzed.webp` | Разряд, напряжённая неподвижная поза. | — ✅ |
| `ember_lizard_combat_burning.webp` | Пламя по краям силуэта. | — ✅ |
| `ember_lizard_combat_poisoned.webp` | Судорога, зеленоватая дымка. | — ✅ |
| `ember_lizard_combat_fear.webp` | Пятится, сжимается от страха. | — ✅ |
| `ember_lizard_combat_confused.webp` | Дезориентация, неуверенный разворот. | — ✅ |
| `ember_lizard_combat_buff.webp` | Собранная поза, сияние усиления. | — |
| `ember_lizard_combat_skill.webp` | Характерный приём вида по бестиарию. | — |
| `ember_lizard_combat_cast_magic.webp` | Сосредоточение перед заклинанием. | — |
| `ember_lizard_combat_heal.webp` | Восстановление, мягкий свет вокруг ран. | — |

### `game/images/characters/forest_queen/sprites/combat/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `forest_queen_combat_fast_attack.webp` | Короткий резкий бросок. | — |
| `forest_queen_combat_heavy_attack.webp` | Мощный удар всей массой. | — |
| `forest_queen_combat_critical.webp` | Пиковый момент точного удара. | — |
| `forest_queen_combat_defend.webp` | Прикрывает уязвимую часть тела. | — |
| `forest_queen_combat_dodge.webp` | Уходит с линии удара. | — ✅ |
| `forest_queen_combat_frozen.webp` | Лёд сковал тело. | — |
| `forest_queen_combat_webbed.webp` | Паутина стягивает конечности. | — ✅ |
| `forest_queen_combat_entangled.webp` | Щупальца удерживают корпус. | — |
| `forest_queen_combat_paralyzed.webp` | Разряд, напряжённая неподвижная поза. | — ✅ |
| `forest_queen_combat_burning.webp` | Пламя по краям силуэта. | — ✅ |
| `forest_queen_combat_poisoned.webp` | Судорога, зеленоватая дымка. | — ✅ |
| `forest_queen_combat_fear.webp` | Пятится, сжимается от страха. | — ✅ |
| `forest_queen_combat_confused.webp` | Дезориентация, неуверенный разворот. | — ✅ |
| `forest_queen_combat_buff.webp` | Собранная поза, сияние усиления. | — ✅ |
| `forest_queen_combat_skill.webp` | Характерный приём вида по бестиарию. | — |
| `forest_queen_combat_cast_magic.webp` | Сосредоточение перед заклинанием. | — |
| `forest_queen_combat_heal.webp` | Восстановление, мягкий свет вокруг ран. | — |

### `game/images/characters/sewer_weaver/sprites/combat/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `sewer_weaver_combat_fast_attack.webp` | Короткий резкий бросок. | — |
| `sewer_weaver_combat_heavy_attack.webp` | Мощный удар всей массой. | — ✅ |
| `sewer_weaver_combat_critical.webp` | Пиковый момент точного удара. | — |
| `sewer_weaver_combat_defend.webp` | Прикрывает уязвимую часть тела. | — |
| `sewer_weaver_combat_dodge.webp` | Уходит с линии удара. | — ✅ |
| `sewer_weaver_combat_frozen.webp` | Лёд сковал тело. | — |
| `sewer_weaver_combat_webbed.webp` | Паутина стягивает конечности. | — ✅ |
| `sewer_weaver_combat_entangled.webp` | Щупальца удерживают корпус. | — |
| `sewer_weaver_combat_paralyzed.webp` | Разряд, напряжённая неподвижная поза. | — ✅ |
| `sewer_weaver_combat_burning.webp` | Пламя по краям силуэта. | — ✅ |
| `sewer_weaver_combat_poisoned.webp` | Судорога, зеленоватая дымка. | — ✅ |
| `sewer_weaver_combat_fear.webp` | Пятится, сжимается от страха. | — ✅ |
| `sewer_weaver_combat_confused.webp` | Дезориентация, неуверенный разворот. | — ✅ |
| `sewer_weaver_combat_buff.webp` | Собранная поза, сияние усиления. | — |
| `sewer_weaver_combat_skill.webp` | Замах перед тяжёлым ударом. | ✅ |
| `sewer_weaver_combat_cast_magic.webp` | Сосредоточение перед заклинанием. | — |
| `sewer_weaver_combat_heal.webp` | Восстановление, мягкий свет вокруг ран. | — |

### `game/images/characters/silk_spider/sprites/combat/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `silk_spider_combat_fast_attack.webp` | Короткий резкий бросок. | — |
| `silk_spider_combat_heavy_attack.webp` | Мощный удар всей массой. | — |
| `silk_spider_combat_critical.webp` | Пиковый момент точного удара. | — |
| `silk_spider_combat_defend.webp` | Прикрывает уязвимую часть тела. | — |
| `silk_spider_combat_dodge.webp` | Уходит с линии удара. | — ✅ |
| `silk_spider_combat_frozen.webp` | Лёд сковал тело. | — ✅ |
| `silk_spider_combat_webbed.webp` | Паутина стягивает конечности. | — ✅ |
| `silk_spider_combat_entangled.webp` | Щупальца удерживают корпус. | — |
| `silk_spider_combat_paralyzed.webp` | Разряд, напряжённая неподвижная поза. | — ✅ |
| `silk_spider_combat_burning.webp` | Пламя по краям силуэта. | — ✅ |
| `silk_spider_combat_poisoned.webp` | Судорога, зеленоватая дымка. | — ✅ |
| `silk_spider_combat_fear.webp` | Пятится, сжимается от страха. | — ✅ |
| `silk_spider_combat_confused.webp` | Дезориентация, неуверенный разворот. | — ✅ |
| `silk_spider_combat_buff.webp` | Собранная поза, сияние усиления. | — |
| `silk_spider_combat_skill.webp` | Характерный приём вида по бестиарию. | — |
| `silk_spider_combat_cast_magic.webp` | Сосредоточение перед заклинанием. | — |
| `silk_spider_combat_heal.webp` | Восстановление, мягкий свет вокруг ран. | — |

### `game/images/characters/venom_spider/sprites/combat/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `venom_spider_combat_fast_attack.webp` | Короткий резкий бросок. | — |
| `venom_spider_combat_heavy_attack.webp` | Мощный удар всей массой. | — |
| `venom_spider_combat_critical.webp` | Пиковый момент точного удара. | — |
| `venom_spider_combat_defend.webp` | Прикрывает уязвимую часть тела. | — |
| `venom_spider_combat_dodge.webp` | Уходит с линии удара. | — ✅ |
| `venom_spider_combat_frozen.webp` | Лёд сковал тело. | — ✅ |
| `venom_spider_combat_webbed.webp` | Паутина стягивает конечности. | — ✅ |
| `venom_spider_combat_entangled.webp` | Щупальца удерживают корпус. | — |
| `venom_spider_combat_paralyzed.webp` | Разряд, напряжённая неподвижная поза. | — ✅ |
| `venom_spider_combat_burning.webp` | Пламя по краям силуэта. | — ✅ |
| `venom_spider_combat_poisoned.webp` | Судорога, зеленоватая дымка. | — ✅ |
| `venom_spider_combat_fear.webp` | Пятится, сжимается от страха. | — ✅ |
| `venom_spider_combat_confused.webp` | Дезориентация, неуверенный разворот. | — ✅ |
| `venom_spider_combat_buff.webp` | Собранная поза, сияние усиления. | — |
| `venom_spider_combat_skill.webp` | Характерный приём вида по бестиарию. | — |
| `venom_spider_combat_cast_magic.webp` | Сосредоточение перед заклинанием. | — |
| `venom_spider_combat_heal.webp` | Восстановление, мягкий свет вокруг ран. | — |

## Только для отчёта, вне количества изображений

- Сцена `web_morning` вызывает общий `shower_interlude` из [контроллера отдыха](../../../game/world/rest_controller.rpy). Отдельная иллюстрация для этой сцены не требуется.
- ✅ Для всех 24 свойств из [tonic_specs](../../../game/features/crafting/tonics.rpy) добавлены значки `game/images/ui/combat/effects/tonic_<ключ>.webp`. [Экран боя](../../../game/features/combat/squad_battle_screen.rpy) использует один значок на свойство для всех размеров зелья.
- Для [сдачи поручения](../../../game/world/location_hud.rpy#L54) используется свиток с галочкой `academy_library_report.webp`.

### Почему отложены 70 поз и какие из них уже готовы

В основной таблице готовы 90 изображений, в резерве — 69 из 136. Из первоначальных 70 отложенных поз созданы три замаха. Осталось 67. Основание для остальных поз проверяется по [ходу врага](../../../game/features/combat/squad_combat.rpy), [заклинаниям](../../../game/features/combat/dungeon_combat.rpy), [ролям](../../../game/features/combat/enemy_growth.rpy) и [эффектам экипировки](../../../game/features/equipment/power.rpy).

| Позы | Сколько | Ограничение для восьми видов из таблицы |
| --- | ---: | --- |
| Быстрая атака, критический удар, блок, захват щупальцами, лечение | 40 | По пять поз на вид. У этих врагов нет отдельных действий или реакций для них. Щупальца мимика захватывают союзника игрока. |
| Замах | 5 | Многоножка, базальтовый голем и Ткачиха стоков используют `combat_skill` при подготовке удара. Остальные пять видов замах не применяют. |
| Тяжёлый удар | 5 | Заряженный удар есть у многоножки, голема и Ткачихи стоков. |
| Заклинание | 7 | Только сумеречный мотылёк получает «Шок» на высокой сложности. |
| Усиление | 7 | Только королева пауков усиливает атаку при половине HP и ниже. |
| Заморозка | 3 | Экипировка не замораживает стражей. В эту группу входят голем, Ткачиха и королева. |

Отметка ✅ означает готовность файла. Экран боя выбирает позы союзников и врагов. При замахе без активной позы состояния используется `combat_skill`.
