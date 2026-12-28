# Codex 1 — Аурелия, монстры и предметы

В работе **90 основных изображений**. Отдельно указано **135 резервных поз**. Всего 225 файлов.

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

Для мыши сохрани холст 1330 × 1330 и готовый цикл полёта. В коде жук называется `beetle`, в путях графики — `cave_beetle`. У жука исходный образец смотрит влево. Новые позы рисуй вправо. Атаки мыши и жука и защита жука учтены как особые позы.

### `game/images/characters/cave_beetle/sprites/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `cave_beetle_attack.png` | Жук выдвигает голову вперёд, разводит челюсти, передние лапы согнуты для выпада. | [MISSING_ASSETS](../MISSING_ASSETS.md#L41) ✅ |
| `cave_beetle_guard.png` | Жук слегка поджимает лапы и закрывает голову передним краем синего панциря. Кадр рассчитан на будущую механику защиты. | [MISSING_ASSETS](../MISSING_ASSETS.md#L42) ✅ |

### `game/images/characters/cave_beetle/sprites/combat/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `cave_beetle_combat_hurt.webp` | Отдача от удара, корпус отшатнулся. | — ✅ |
| `cave_beetle_combat_stunned.webp` | Оглушение, потеря равновесия и расфокусированный взгляд. | — ✅ |
| `cave_beetle_combat_debuff.webp` | Ослабление, просевший корпус и тусклый силуэт. | — ✅ |
| `cave_beetle_combat_defeated.webp` | Поражение, тело осело на землю. | — ✅ |

### `game/images/characters/cave_bat/sprites/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `cave_bat_attack.png` | Мышь подаёт морду и лапы вперёд, чуть складывает крылья для броска. | [MISSING_ASSETS](../MISSING_ASSETS.md#L39) ✅ |

### `game/images/ui/encyclopedia/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `cave_bat.webp` | Портрет для энциклопедии — Пещерная летучая мышь | — ✅ |
| `ash_salamander.webp` | Портрет для энциклопедии — Пепельная саламандра Крупный план для портрета. | [MISSING_ASSETS](../MISSING_ASSETS.md#L30) ✅ |

### `game/images/characters/cave_bat/sprites/combat/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `cave_bat_combat_hurt.webp` | Отдача от удара, корпус отшатнулся. | — ✅ |
| `cave_bat_combat_stunned.webp` | Оглушение, потеря равновесия и расфокусированный взгляд. | — ✅ |
| `cave_bat_combat_debuff.webp` | Ослабление, просевший корпус и тусклый силуэт. | — ✅ |
| `cave_bat_combat_defeated.webp` | Поражение, тело осело на землю. | — ✅ |

### `game/images/characters/cave_mimic/sprites/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `cave_mimic_reveal.png` | Крышка резко откидывается, из тёмного сундука выступают зубы и кончик языка. Положение основания сундука сохраняется. | [MISSING_ASSETS](../MISSING_ASSETS.md#L43) ✅ |

### `game/images/characters/cave_mimic/sprites/combat/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `cave_mimic_combat_attack.webp` | Выпад в сторону цели. | — ✅ |
| `cave_mimic_combat_hurt.webp` | Отдача от удара, корпус отшатнулся. | — ✅ |
| `cave_mimic_combat_stunned.webp` | Оглушение, потеря равновесия и расфокусированный взгляд. | — ✅ |
| `cave_mimic_combat_debuff.webp` | Ослабление, просевший корпус и тусклый силуэт. | — ✅ |
| `cave_mimic_combat_defeated.webp` | Поражение, тело осело на землю. | — ✅ |

### `game/images/characters/slime/sprites/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `slime_windup.png` | Бирюзовое тело сплющено и собрано к центру перед прыжком, глаза напряжённо прищурены. | [MISSING_ASSETS](../MISSING_ASSETS.md#L40) ✅ |

### `game/images/characters/slime/sprites/combat/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `slime_combat_attack.webp` | Выпад в сторону цели. | — ✅ |
| `slime_combat_hurt.webp` | Отдача от удара, корпус отшатнулся. | — ✅ |
| `slime_combat_stunned.webp` | Оглушение, потеря равновесия и расфокусированный взгляд. | — ✅ |
| `slime_combat_debuff.webp` | Ослабление, просевший корпус и тусклый силуэт. | — ✅ |
| `slime_combat_defeated.webp` | Поражение, тело осело на землю. | — ✅ |

### `game/images/characters/ash_salamander/sprites/combat/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `ash_salamander_combat.webp` | Весь противник в боевой стойке. | [MISSING_ASSETS](../MISSING_ASSETS.md#L29) ✅ |
| `ash_salamander_combat_attack.webp` | Выпад в сторону цели. | — ✅ |
| `ash_salamander_combat_hurt.webp` | Отдача от удара, корпус отшатнулся. | — ✅ |
| `ash_salamander_combat_stunned.webp` | Оглушение, потеря равновесия и расфокусированный взгляд. | — ✅ |
| `ash_salamander_combat_debuff.webp` | Ослабление, просевший корпус и тусклый силуэт. | — ✅ |
| `ash_salamander_combat_defeated.webp` | Поражение, тело осело на землю. | — ✅ |

### `game/images/characters/crystal_crab/sprites/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `crystal_crab_part_broken.png` | Крупная клешня повреждена, на месте облома кварцевые осколки. Малая клешня и корпус сохраняют вид нейтрального спрайта. | [MISSING_ASSETS](../MISSING_ASSETS.md#L44) ✅ |

### `game/images/characters/crystal_crab/sprites/combat/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `crystal_crab_combat_attack.webp` | Выпад в сторону цели. | — ✅ |
| `crystal_crab_combat_hurt.webp` | Отдача от удара, корпус отшатнулся. | — ✅ |
| `crystal_crab_combat_stunned.webp` | Оглушение, потеря равновесия и расфокусированный взгляд. | — ✅ |
| `crystal_crab_combat_debuff.webp` | Ослабление, просевший корпус и тусклый силуэт. | — ✅ |
| `crystal_crab_combat_defeated.webp` | Поражение, тело осело на землю. | — ✅ |

### `game/images/characters/moss_slug/sprites/combat/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `moss_slug_combat_attack.webp` | Выпад в сторону цели. | — ✅ |
| `moss_slug_combat_hurt.webp` | Отдача от удара, корпус отшатнулся. | — ✅ |
| `moss_slug_combat_stunned.webp` | Оглушение, потеря равновесия и расфокусированный взгляд. | — ✅ |
| `moss_slug_combat_debuff.webp` | Ослабление, просевший корпус и тусклый силуэт. | — ✅ |
| `moss_slug_combat_defeated.webp` | Поражение, тело осело на землю. | — ✅ |

### `game/images/characters/cave_rat/sprites/combat/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `cave_rat_combat_attack.webp` | Выпад в сторону цели. | — ✅ |
| `cave_rat_combat_hurt.webp` | Отдача от удара, корпус отшатнулся. | — ✅ |
| `cave_rat_combat_stunned.webp` | Оглушение, потеря равновесия и расфокусированный взгляд. | — ✅ |
| `cave_rat_combat_debuff.webp` | Ослабление, просевший корпус и тусклый силуэт. | — ✅ |
| `cave_rat_combat_defeated.webp` | Поражение, тело осело на землю. | — ✅ |

## Боевые позы союзника

[Экран отряда](../../../game/features/combat/squad_battle_screen.rpy#L34) использует [combat_pose](../../../game/features/combat/squad_battle_screen.rpy#L682). В каждой папке бери за основу готовый боевой WebP без суффикса. Повторяй его холст, масштаб, направление, экипировку и линию стоп. Фон прозрачный. Сначала создай атаку, получение урона и поражение. Перед рисованием статуса проверь его применимость в текущей версии игры.

Аурелия. Сохрани клинок и паладинские доспехи. [Иммунитет к паутине и щупальцам](../../../game/features/combat/squad_combat.rpy#L287) учтён.

### `game/images/characters/aurelia/sprites/combat/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `aurelia_combat_attack.webp` | Обычный удар | — ✅ |
| `aurelia_combat_hurt.webp` | Отдача от попадания | — ✅ |
| `aurelia_combat_defeated.webp` | Поражение, опустилась на землю | — ✅ |
| `aurelia_combat_fast_attack.webp` | Быстрый выпад | — ✅ |
| `aurelia_combat_heavy_attack.webp` | Тяжёлый удар с замахом | — ✅ |
| `aurelia_combat_critical.webp` | Критическое попадание по врагу | — ✅ |
| `aurelia_combat_defend.webp` | Защитная стойка | — ✅ |
| `aurelia_combat_dodge.webp` | Уход с линии удара | — ✅ |
| `aurelia_combat_cast_magic.webp` | Применение магии | — ✅ |
| `aurelia_combat_heal.webp` | Восстановление здоровья | — ✅ |
| `aurelia_combat_buff.webp` | Усиление | — ✅ |
| `aurelia_combat_stunned.webp` | Оглушение | — ✅ |
| `aurelia_combat_confused.webp` | Дезориентация | — ✅ |
| `aurelia_combat_frozen.webp` | Скована льдом | — ✅ |
| `aurelia_combat_paralyzed.webp` | Паралич от разряда | — ✅ |
| `aurelia_combat_burning.webp` | Горение | — ✅ |
| `aurelia_combat_poisoned.webp` | Отравление | — ✅ |
| `aurelia_combat_fear.webp` | Отступает в страхе | — ✅ |
| `aurelia_combat_debuff.webp` | Ослабление, пошатнувшаяся стойка | — ✅ |

## Предметы

Прозрачные иконки 256 × 256 без рамок и текста. [Каталог зелий](../../../game/features/crafting/tonics.rpy#L29) задаёт три разных файла на свойство. Внутри серии сохраняй цвет жидкости и знак свойства, меняй объём и силуэт флакона.

### `game/images/items/small/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `tonic_spd.webp` | Зелье скорости · малое | — ✅ |
| `tonic_spd_medium.webp` | Зелье скорости · среднее | — ✅ ✅ |
| `tonic_spd_large.webp` | Зелье скорости · большое | — ✅ ✅ |
| `tonic_atk.webp` | Зелье силы · малое | — ✅ |
| `tonic_atk_medium.webp` | Зелье силы · среднее | — ✅ ✅ |
| `tonic_atk_large.webp` | Зелье силы · большое | — ✅ ✅ |
| `tonic_def.webp` | Каменная кожа · малое | — ✅ |
| `tonic_def_medium.webp` | Каменная кожа · среднее | — ✅ ✅ |
| `tonic_def_large.webp` | Каменная кожа · большое | — ✅ ✅ |
| `tonic_matk.webp` | Ясность разума · малое | — ✅ |
| `tonic_matk_medium.webp` | Ясность разума · среднее | — ✅ ✅ |
| `tonic_matk_large.webp` | Ясность разума · большое | — ✅ ✅ |
| `tonic_mdef.webp` | Зеркальная вуаль · малое | — ✅ |
| `tonic_mdef_medium.webp` | Зеркальная вуаль · среднее | — ✅ |
| `tonic_mdef_large.webp` | Зеркальная вуаль · большое | — ✅ |
| `tonic_eva.webp` | Кошачий шаг · малое | — ✅ |
| `tonic_eva_medium.webp` | Кошачий шаг · среднее | — ✅ |
| `tonic_eva_large.webp` | Кошачий шаг · большое | — ✅ |
| `tonic_fire_resistance.webp` | Зелье огнестойкости · малое | — ✅ |
| `tonic_fire_resistance_medium.webp` | Зелье огнестойкости · среднее | — ✅ |
| `tonic_fire_resistance_large.webp` | Зелье огнестойкости · большое | — ✅ |
| `tonic_ice_resistance.webp` | Зимнее тепло · малое | — ✅ |
| `tonic_ice_resistance_medium.webp` | Зимнее тепло · среднее | — ✅ |
| `tonic_ice_resistance_large.webp` | Зимнее тепло · большое | — ✅ |

## Резервные позы монстров

Для всех резервных поз действует [то же правило](#монстры) — монстр смотрит вправо →.

Ниже только условные задания. Для каждого файла сначала подтверди механику в игре.

### `game/images/characters/cave_beetle/sprites/combat/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `cave_beetle_combat_fast_attack.webp` | Короткий резкий бросок. | ✅ резерв |
| `cave_beetle_combat_heavy_attack.webp` | Мощный удар всей массой. | ✅ резерв |
| `cave_beetle_combat_critical.webp` | Пиковый момент точного удара. | ✅ резерв |
| `cave_beetle_combat_dodge.webp` | Уходит с линии удара. | ✅ резерв |
| `cave_beetle_combat_frozen.webp` | Лёд сковал тело. | ✅ резерв |
| `cave_beetle_combat_webbed.webp` | Паутина стягивает конечности. | ✅ резерв |
| `cave_beetle_combat_entangled.webp` | Щупальца удерживают корпус. | ✅ резерв |
| `cave_beetle_combat_paralyzed.webp` | Разряд, напряжённая неподвижная поза. | ✅ резерв |
| `cave_beetle_combat_burning.webp` | Пламя по краям силуэта. | ✅ резерв |
| `cave_beetle_combat_poisoned.webp` | Судорога, зеленоватая дымка. | ✅ резерв |
| `cave_beetle_combat_fear.webp` | Пятится, сжимается от страха. | ✅ резерв |
| `cave_beetle_combat_confused.webp` | Дезориентация, неуверенный разворот. | ✅ резерв |
| `cave_beetle_combat_buff.webp` | Собранная поза, сияние усиления. | ✅ резерв |
| `cave_beetle_combat_skill.webp` | Характерный приём вида по бестиарию. | ✅ резерв |
| `cave_beetle_combat_cast_magic.webp` | Сосредоточение перед заклинанием. | ✅ резерв |
| `cave_beetle_combat_heal.webp` | Восстановление, мягкий свет вокруг ран. | ✅ резерв |

### `game/images/characters/cave_bat/sprites/combat/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `cave_bat_combat_fast_attack.webp` | Короткий резкий бросок. | ✅ резерв |
| `cave_bat_combat_heavy_attack.webp` | Мощный удар всей массой. | ✅ резерв |
| `cave_bat_combat_critical.webp` | Пиковый момент точного удара. | ✅ резерв |
| `cave_bat_combat_defend.webp` | Прикрывает уязвимую часть тела. | ✅ резерв |
| `cave_bat_combat_dodge.webp` | Уходит с линии удара. | ✅ резерв |
| `cave_bat_combat_frozen.webp` | Лёд сковал тело. | ✅ резерв |
| `cave_bat_combat_webbed.webp` | Паутина стягивает конечности. | ✅ резерв |
| `cave_bat_combat_entangled.webp` | Щупальца удерживают корпус. | ✅ резерв |
| `cave_bat_combat_paralyzed.webp` | Разряд, напряжённая неподвижная поза. | ✅ резерв |
| `cave_bat_combat_burning.webp` | Пламя по краям силуэта. | ✅ резерв |
| `cave_bat_combat_poisoned.webp` | Судорога, зеленоватая дымка. | ✅ резерв |
| `cave_bat_combat_fear.webp` | Пятится, сжимается от страха. | ✅ резерв |
| `cave_bat_combat_confused.webp` | Дезориентация, неуверенный разворот. | ✅ резерв |
| `cave_bat_combat_buff.webp` | Собранная поза, сияние усиления. | ✅ резерв |
| `cave_bat_combat_skill.webp` | Характерный приём вида по бестиарию. | ✅ резерв |
| `cave_bat_combat_cast_magic.webp` | Сосредоточение перед заклинанием. | ✅ резерв |
| `cave_bat_combat_heal.webp` | Восстановление, мягкий свет вокруг ран. | ✅ резерв |

### `game/images/characters/cave_mimic/sprites/combat/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `cave_mimic_combat_fast_attack.webp` | Короткий резкий бросок. | ✅ резерв |
| `cave_mimic_combat_heavy_attack.webp` | Мощный удар всей массой. | ✅ резерв |
| `cave_mimic_combat_critical.webp` | Пиковый момент точного удара. | ✅ резерв |
| `cave_mimic_combat_defend.webp` | Прикрывает уязвимую часть тела. | ✅ резерв |
| `cave_mimic_combat_dodge.webp` | Уходит с линии удара. | ✅ резерв |
| `cave_mimic_combat_frozen.webp` | Лёд сковал тело. | ✅ резерв |
| `cave_mimic_combat_webbed.webp` | Паутина стягивает конечности. | ✅ резерв |
| `cave_mimic_combat_entangled.webp` | Щупальца удерживают корпус. | ✅ резерв |
| `cave_mimic_combat_paralyzed.webp` | Разряд, напряжённая неподвижная поза. | ✅ резерв |
| `cave_mimic_combat_burning.webp` | Пламя по краям силуэта. | ✅ резерв |
| `cave_mimic_combat_poisoned.webp` | Судорога, зеленоватая дымка. | ✅ резерв |
| `cave_mimic_combat_fear.webp` | Пятится, сжимается от страха. | ✅ резерв |
| `cave_mimic_combat_confused.webp` | Дезориентация, неуверенный разворот. | ✅ резерв |
| `cave_mimic_combat_buff.webp` | Собранная поза, сияние усиления. | ✅ резерв |
| `cave_mimic_combat_skill.webp` | Характерный приём вида по бестиарию. | ✅ резерв |
| `cave_mimic_combat_cast_magic.webp` | Сосредоточение перед заклинанием. | ✅ резерв |
| `cave_mimic_combat_heal.webp` | Восстановление, мягкий свет вокруг ран. | ✅ резерв |

### `game/images/characters/slime/sprites/combat/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `slime_combat_fast_attack.webp` | Короткий резкий бросок. | ✅ резерв |
| `slime_combat_heavy_attack.webp` | Мощный удар всей массой. | ✅ резерв |
| `slime_combat_critical.webp` | Пиковый момент точного удара. | ✅ резерв |
| `slime_combat_defend.webp` | Прикрывает уязвимую часть тела. | ✅ резерв |
| `slime_combat_dodge.webp` | Уходит с линии удара. | ✅ резерв |
| `slime_combat_frozen.webp` | Лёд сковал тело. | ✅ резерв |
| `slime_combat_webbed.webp` | Паутина стягивает конечности. | ✅ резерв |
| `slime_combat_entangled.webp` | Щупальца удерживают корпус. | ✅ резерв |
| `slime_combat_paralyzed.webp` | Разряд, напряжённая неподвижная поза. | ✅ резерв |
| `slime_combat_burning.webp` | Пламя по краям силуэта. | ✅ резерв |
| `slime_combat_poisoned.webp` | Судорога, зеленоватая дымка. | ✅ резерв |
| `slime_combat_fear.webp` | Пятится, сжимается от страха. | ✅ резерв |
| `slime_combat_confused.webp` | Дезориентация, неуверенный разворот. | ✅ резерв |
| `slime_combat_buff.webp` | Собранная поза, сияние усиления. | ✅ резерв |
| `slime_combat_skill.webp` | Характерный приём вида по бестиарию. | ✅ резерв |
| `slime_combat_cast_magic.webp` | Сосредоточение перед заклинанием. | ✅ резерв |
| `slime_combat_heal.webp` | Восстановление, мягкий свет вокруг ран. | ✅ резерв |

### `game/images/characters/ash_salamander/sprites/combat/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `ash_salamander_combat_fast_attack.webp` | Короткий резкий бросок. | ✅ резерв |
| `ash_salamander_combat_heavy_attack.webp` | Мощный удар всей массой. | ✅ резерв |
| `ash_salamander_combat_critical.webp` | Пиковый момент точного удара. | ✅ резерв |
| `ash_salamander_combat_defend.webp` | Прикрывает уязвимую часть тела. | ✅ резерв |
| `ash_salamander_combat_dodge.webp` | Уходит с линии удара. | ✅ резерв |
| `ash_salamander_combat_frozen.webp` | Лёд сковал тело. | ✅ резерв |
| `ash_salamander_combat_webbed.webp` | Паутина стягивает конечности. | ✅ резерв |
| `ash_salamander_combat_entangled.webp` | Щупальца удерживают корпус. | ✅ резерв |
| `ash_salamander_combat_paralyzed.webp` | Разряд, напряжённая неподвижная поза. | ✅ резерв |
| `ash_salamander_combat_burning.webp` | Пламя по краям силуэта. | ✅ резерв |
| `ash_salamander_combat_poisoned.webp` | Судорога, зеленоватая дымка. | ✅ резерв |
| `ash_salamander_combat_fear.webp` | Пятится, сжимается от страха. | ✅ резерв |
| `ash_salamander_combat_confused.webp` | Дезориентация, неуверенный разворот. | ✅ резерв |
| `ash_salamander_combat_buff.webp` | Собранная поза, сияние усиления. | ✅ резерв |
| `ash_salamander_combat_skill.webp` | Характерный приём вида по бестиарию. | ✅ резерв |
| `ash_salamander_combat_cast_magic.webp` | Сосредоточение перед заклинанием. | ✅ резерв |
| `ash_salamander_combat_heal.webp` | Восстановление, мягкий свет вокруг ран. | ✅ резерв |

### `game/images/characters/crystal_crab/sprites/combat/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `crystal_crab_combat_fast_attack.webp` | Короткий резкий бросок. | ✅ резерв |
| `crystal_crab_combat_heavy_attack.webp` | Мощный удар всей массой. | — ✅ |
| `crystal_crab_combat_critical.webp` | Пиковый момент точного удара. | ✅ резерв |
| `crystal_crab_combat_defend.webp` | Прикрывает уязвимую часть тела. | ✅ резерв |
| `crystal_crab_combat_dodge.webp` | Уходит с линии удара. | — ✅ |
| `crystal_crab_combat_frozen.webp` | Лёд сковал тело. | ✅ резерв |
| `crystal_crab_combat_webbed.webp` | Паутина стягивает конечности. | ✅ резерв |
| `crystal_crab_combat_entangled.webp` | Щупальца удерживают корпус. | ✅ резерв |
| `crystal_crab_combat_paralyzed.webp` | Разряд, напряжённая неподвижная поза. | — ✅ |
| `crystal_crab_combat_burning.webp` | Пламя по краям силуэта. | — ✅ |
| `crystal_crab_combat_poisoned.webp` | Судорога, зеленоватая дымка. | ✅ резерв |
| `crystal_crab_combat_fear.webp` | Пятится, сжимается от страха. | — ✅ |
| `crystal_crab_combat_confused.webp` | Дезориентация, неуверенный разворот. | — ✅ |
| `crystal_crab_combat_buff.webp` | Собранная поза, сияние усиления. | ✅ резерв |
| `crystal_crab_combat_skill.webp` | Характерный приём вида по бестиарию. | ✅ резерв |
| `crystal_crab_combat_cast_magic.webp` | Сосредоточение перед заклинанием. | ✅ резерв |
| `crystal_crab_combat_heal.webp` | Восстановление, мягкий свет вокруг ран. | ✅ резерв |

### `game/images/characters/moss_slug/sprites/combat/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `moss_slug_combat_fast_attack.webp` | Короткий резкий бросок. | ✅ резерв |
| `moss_slug_combat_heavy_attack.webp` | Мощный удар всей массой. | ✅ резерв |
| `moss_slug_combat_critical.webp` | Пиковый момент точного удара. | ✅ резерв |
| `moss_slug_combat_defend.webp` | Прикрывает уязвимую часть тела. | ✅ резерв |
| `moss_slug_combat_dodge.webp` | Уходит с линии удара. | ✅ резерв |
| `moss_slug_combat_frozen.webp` | Лёд сковал тело. | ✅ резерв |
| `moss_slug_combat_webbed.webp` | Паутина стягивает конечности. | ✅ резерв |
| `moss_slug_combat_entangled.webp` | Щупальца удерживают корпус. | ✅ резерв |
| `moss_slug_combat_paralyzed.webp` | Разряд, напряжённая неподвижная поза. | ✅ резерв |
| `moss_slug_combat_burning.webp` | Пламя по краям силуэта. | ✅ резерв |
| `moss_slug_combat_poisoned.webp` | Судорога, зеленоватая дымка. | ✅ резерв |
| `moss_slug_combat_fear.webp` | Пятится, сжимается от страха. | ✅ резерв |
| `moss_slug_combat_confused.webp` | Дезориентация, неуверенный разворот. | ✅ резерв |
| `moss_slug_combat_buff.webp` | Собранная поза, сияние усиления. | ✅ резерв |
| `moss_slug_combat_skill.webp` | Характерный приём вида по бестиарию. | ✅ резерв |
| `moss_slug_combat_cast_magic.webp` | Сосредоточение перед заклинанием. | ✅ резерв |
| `moss_slug_combat_heal.webp` | Восстановление, мягкий свет вокруг ран. | ✅ резерв |

### `game/images/characters/cave_rat/sprites/combat/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `cave_rat_combat_fast_attack.webp` | Короткий резкий бросок. | ✅ резерв |
| `cave_rat_combat_heavy_attack.webp` | Мощный удар всей массой. | ✅ резерв |
| `cave_rat_combat_critical.webp` | Пиковый момент точного удара. | ✅ резерв |
| `cave_rat_combat_defend.webp` | Прикрывает уязвимую часть тела. | ✅ резерв |
| `cave_rat_combat_dodge.webp` | Уходит с линии удара. | ✅ резерв |
| `cave_rat_combat_frozen.webp` | Лёд сковал тело. | ✅ резерв |
| `cave_rat_combat_webbed.webp` | Паутина стягивает конечности. | ✅ резерв |
| `cave_rat_combat_entangled.webp` | Щупальца удерживают корпус. | ✅ резерв |
| `cave_rat_combat_paralyzed.webp` | Разряд, напряжённая неподвижная поза. | ✅ резерв |
| `cave_rat_combat_burning.webp` | Пламя по краям силуэта. | ✅ резерв |
| `cave_rat_combat_poisoned.webp` | Судорога, зеленоватая дымка. | ✅ резерв |
| `cave_rat_combat_fear.webp` | Пятится, сжимается от страха. | ✅ резерв |
| `cave_rat_combat_confused.webp` | Дезориентация, неуверенный разворот. | ✅ резерв |
| `cave_rat_combat_buff.webp` | Собранная поза, сияние усиления. | ✅ резерв |
| `cave_rat_combat_skill.webp` | Характерный приём вида по бестиарию. | ✅ резерв |
| `cave_rat_combat_cast_magic.webp` | Сосредоточение перед заклинанием. | ✅ резерв |
| `cave_rat_combat_heal.webp` | Восстановление, мягкий свет вокруг ран. | ✅ резерв |
