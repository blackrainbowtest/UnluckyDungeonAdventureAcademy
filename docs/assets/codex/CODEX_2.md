# Codex 2 — Айронклад, монстры и предметы

Готово **224 из 226 изображений**. В основной таблице 91 файл, в дополнительной — 133 из 135.

## Как работать

1. Работай от корня репозитория только с файлами из своих таблиц. Путь складывается из заголовка папки и имени в строке. Два других агента ведут свои списки.
2. Сначала выполни основные строки. Если изображение уже появилось, в том числе в другом формате, пропусти его. Если нет нужного контента или референса, укажи причину в отчёте.
3. Резервные позы создавай только после подтверждения соответствующего действия или эффекта для конкретного монстра в коде. Не размножай неподдерживаемые позы.
4. Для каждой готовой картинки поставь ✅ в её строке. Не меняй чужие списки и код игры. В конце перечисли созданные, пропущенные и неподтверждённые позиции.

## Монстры

**Во всех исходных боевых спрайтах монстр смотрит вправо →.** Направляй голову, корпус и выпад к правому краю холста. Сохраняй эту ориентацию во всех позах, включая защиту, получение урона и поражение. [Игра отражает спрайт влево](../../../game/features/combat/squad_battle_screen.rpy#L65). Если образец смотрит влево, используй его для деталей внешности. Готовые файлы и код отражения не меняй.

Перед отметкой ✅ открой новый файл и проверь направление и точку опоры. [Размер на поле](../../../game/features/combat/battle_grid.rpy) зависит от числа клеток (1, 2, 4, 6 или 9) и расстояния до камеры. Для всех рядов используй один кадр каждой позы без сетки и фоновых эффектов.

Для каждого из восьми противников используй его собственный спрайт как образец. Если нет базового кадра, начни с него. Затем сделай портрет и особые позы, атаку, реакцию на удар, оглушение, ослабление и поражение. Сверяйся с [описаниями](../MISSING_ASSETS.md#L5), [энциклопедией](../../../game/features/encyclopedia/monster_encyclopedia.rpy) и [реестром](../../../game/features/combat/enemy_growth.rpy).

Сохраняй ракурс, анатомию, масштаб, холст и точку опоры. Для новых существ используй прозрачный холст 1024 × 1024, для портретов 384 × 384. Без текста и рамок. Проверь читаемость силуэта и в дальнем ряду.

[Экран боя](../../../game/features/combat/squad_battle_screen.rpy#L34) выбирает позу через `combat_pose` и ищет WebP по имени монстра и позы. При отсутствии реакции используется доступный базовый или специальный кадр. См. сверку в конце файла.

Для Стража оставь существующие тяжёлую атаку, сломанную руку и слой низкого здоровья.

### `game/images/characters/stone_guardian/sprites/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `stone_guardian_windup.png` | Страж поднимает целый кулак над плечом перед тяжёлым ударом. Каменные стопы остаются на тех же местах. | [MISSING_ASSETS](../MISSING_ASSETS.md#L38) ✅ |

### `game/images/characters/stone_guardian/sprites/combat/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `stone_guardian_combat_attack.webp` | Выпад в сторону цели. | ✅ |
| `stone_guardian_combat_hurt.webp` | Отдача от удара, корпус отшатнулся. | ✅ |
| `stone_guardian_combat_stunned.webp` | Оглушение, потеря равновесия и расфокусированный взгляд. | ✅ |
| `stone_guardian_combat_debuff.webp` | Ослабление, просевший корпус и тусклый силуэт. | ✅ |
| `stone_guardian_combat_defeated.webp` | Поражение, тело осело на землю. | ✅ |

### `game/images/ui/encyclopedia/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `vishap.webp` | Голова Вишапа на основе боевого образа. | ✅ |
| `shade_hound.webp` | Силуэт головы Тени гончей. | ✅ |

### `game/images/characters/vishap/sprites/combat/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `vishap_combat.webp` | Боевая стойка в полный рост | ✅ |
| `vishap_combat_attack.webp` | Выпад в сторону цели. | ✅ |
| `vishap_combat_hurt.webp` | Отдача от удара, корпус отшатнулся. | ✅ |
| `vishap_combat_stunned.webp` | Оглушение, потеря равновесия и расфокусированный взгляд. | ✅ |
| `vishap_combat_debuff.webp` | Ослабление, просевший корпус и тусклый силуэт. | ✅ |
| `vishap_combat_defeated.webp` | Поражение, тело осело на землю. | ✅ |

### `game/images/characters/shade_hound/sprites/combat/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `shade_hound_combat.webp` | Боевая стойка в полный рост | ✅ |
| `shade_hound_combat_attack.webp` | Выпад в сторону цели. | ✅ |
| `shade_hound_combat_hurt.webp` | Отдача от удара, корпус отшатнулся. | ✅ |
| `shade_hound_combat_stunned.webp` | Оглушение, потеря равновесия и расфокусированный взгляд. | ✅ |
| `shade_hound_combat_debuff.webp` | Ослабление, просевший корпус и тусклый силуэт. | ✅ |
| `shade_hound_combat_defeated.webp` | Поражение, тело осело на землю. | ✅ |

### `game/images/characters/mana_wisp/sprites/combat/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `mana_wisp_combat_attack.webp` | Выпад в сторону цели. | ✅ |
| `mana_wisp_combat_hurt.webp` | Отдача от удара, корпус отшатнулся. | ✅ |
| `mana_wisp_combat_stunned.webp` | Оглушение, потеря равновесия и расфокусированный взгляд. | ✅ |
| `mana_wisp_combat_debuff.webp` | Ослабление, просевший корпус и тусклый силуэт. | ✅ |
| `mana_wisp_combat_defeated.webp` | Поражение, тело осело на землю. | ✅ |

### `game/images/characters/frost_crawler/sprites/combat/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `frost_crawler_combat_attack.webp` | Выпад в сторону цели. | ✅ |
| `frost_crawler_combat_hurt.webp` | Отдача от удара, корпус отшатнулся. | ✅ |
| `frost_crawler_combat_stunned.webp` | Оглушение, потеря равновесия и расфокусированный взгляд. | ✅ |
| `frost_crawler_combat_debuff.webp` | Ослабление, просевший корпус и тусклый силуэт. | ✅ |
| `frost_crawler_combat_defeated.webp` | Поражение, тело осело на землю. | ✅ |

### `game/images/characters/sporecap/sprites/combat/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `sporecap_combat_attack.webp` | Выпад в сторону цели. | ✅ |
| `sporecap_combat_hurt.webp` | Отдача от удара, корпус отшатнулся. | ✅ |
| `sporecap_combat_stunned.webp` | Оглушение, потеря равновесия и расфокусированный взгляд. | ✅ |
| `sporecap_combat_debuff.webp` | Ослабление, просевший корпус и тусклый силуэт. | ✅ |
| `sporecap_combat_defeated.webp` | Поражение, тело осело на землю. | ✅ |

### `game/images/characters/blade_stalker/sprites/combat/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `blade_stalker_combat_attack.webp` | Выпад в сторону цели. | ✅ |
| `blade_stalker_combat_hurt.webp` | Отдача от удара, корпус отшатнулся. | ✅ |
| `blade_stalker_combat_stunned.webp` | Оглушение, потеря равновесия и расфокусированный взгляд. | ✅ |
| `blade_stalker_combat_debuff.webp` | Ослабление, просевший корпус и тусклый силуэт. | ✅ |
| `blade_stalker_combat_defeated.webp` | Поражение, тело осело на землю. | ✅ |

### `game/images/characters/rootling/sprites/combat/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `rootling_combat_attack.webp` | Выпад в сторону цели. | ✅ |
| `rootling_combat_hurt.webp` | Отдача от удара, корпус отшатнулся. | ✅ |
| `rootling_combat_stunned.webp` | Оглушение, потеря равновесия и расфокусированный взгляд. | ✅ |
| `rootling_combat_debuff.webp` | Ослабление, просевший корпус и тусклый силуэт. | ✅ |
| `rootling_combat_defeated.webp` | Поражение, тело осело на землю. | ✅ |

## Боевые позы союзника

[Экран отряда](../../../game/features/combat/squad_battle_screen.rpy#L34) использует [combat_pose](../../../game/features/combat/squad_battle_screen.rpy#L682). В каждой папке бери за основу готовый боевой WebP без суффикса. Повторяй его холст, масштаб, направление, экипировку и линию стоп. Фон прозрачный. Сначала создай атаку, получение урона и поражение. Перед рисованием статуса проверь его применимость в текущей версии игры.

Айронклад. Сохрани молот, рабочий фартук и пропорции.

### `game/images/characters/ironclad/sprites/combat/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `ironclad_combat_attack.webp` | Обычный удар | ✅ |
| `ironclad_combat_hurt.webp` | Отдача от попадания | ✅ |
| `ironclad_combat_defeated.webp` | Поражение, опустилась на землю | ✅ |
| `ironclad_combat_fast_attack.webp` | Быстрый выпад | ✅ |
| `ironclad_combat_heavy_attack.webp` | Тяжёлый удар с замахом | ✅ |
| `ironclad_combat_critical.webp` | Критическое попадание по врагу | ✅ |
| `ironclad_combat_defend.webp` | Защитная стойка | ✅ |
| `ironclad_combat_dodge.webp` | Уход с линии удара | ✅ |
| `ironclad_combat_cast_magic.webp` | Применение магии | ✅ |
| `ironclad_combat_heal.webp` | Восстановление здоровья | ✅ |
| `ironclad_combat_buff.webp` | Усиление | ✅ |
| `ironclad_combat_skill.webp` | Сокрушитель наковален | ✅ |
| `ironclad_combat_stunned.webp` | Оглушение | ✅ резерв |
| `ironclad_combat_confused.webp` | Дезориентация | ✅ |
| `ironclad_combat_frozen.webp` | Скована льдом | ✅ резерв |
| `ironclad_combat_webbed.webp` | Опутана паутиной | ✅ |
| `ironclad_combat_entangled.webp` | Захват щупальцами | ✅ |
| `ironclad_combat_paralyzed.webp` | Паралич от разряда | ✅ |
| `ironclad_combat_burning.webp` | Горение | ✅ |
| `ironclad_combat_poisoned.webp` | Отравление | ✅ |
| `ironclad_combat_fear.webp` | Отступает в страхе | ✅ резерв |
| `ironclad_combat_debuff.webp` | Ослабление, пошатнувшаяся стойка | ✅ |

## Предметы

Прозрачные иконки 256 × 256 без рамок и текста. [Каталог зелий](../../../game/features/crafting/tonics.rpy#L29) задаёт три разных файла на свойство. Внутри серии сохраняй цвет жидкости и знак свойства, меняй объём и силуэт флакона.

### `game/images/items/small/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `tonic_lightning_resistance.webp` | Громоотвод · малое | ✅ |
| `tonic_lightning_resistance_medium.webp` | Громоотвод · среднее | ✅ |
| `tonic_lightning_resistance_large.webp` | Громоотвод · большое | ✅ |
| `tonic_poison_resistance.webp` | Змеиная сыворотка · малое | ✅ |
| `tonic_poison_resistance_medium.webp` | Змеиная сыворотка · среднее | ✅ |
| `tonic_poison_resistance_large.webp` | Змеиная сыворотка · большое | ✅ |
| `tonic_dark_resistance.webp` | Солнечная настойка · малое | ✅ |
| `tonic_dark_resistance_medium.webp` | Солнечная настойка · среднее | ✅ |
| `tonic_dark_resistance_large.webp` | Солнечная настойка · большое | ✅ |
| `tonic_holy_resistance.webp` | Сумеречная настойка · малое | ✅ |
| `tonic_holy_resistance_medium.webp` | Сумеречная настойка · среднее | ✅ |
| `tonic_holy_resistance_large.webp` | Сумеречная настойка · большое | ✅ |
| `tonic_stun_resistance.webp` | Ясная голова · малое | ✅ |
| `tonic_stun_resistance_medium.webp` | Ясная голова · среднее | ✅ |
| `tonic_stun_resistance_large.webp` | Ясная голова · большое | ✅ |
| `tonic_status_resistance.webp` | Невозмутимость · малое | ✅ |
| `tonic_status_resistance_medium.webp` | Невозмутимость · среднее | ✅ |
| `tonic_status_resistance_large.webp` | Невозмутимость · большое | ✅ |
| `tonic_critical_chance.webp` | Острый глаз · малое | ✅ |
| `tonic_critical_chance_medium.webp` | Острый глаз · среднее | ✅ |
| `tonic_critical_chance_large.webp` | Острый глаз · большое | ✅ |
| `tonic_critical_damage.webp` | Ярость · малое | ✅ |
| `tonic_critical_damage_medium.webp` | Ярость · среднее | ✅ |
| `tonic_critical_damage_large.webp` | Ярость · большое | ✅ |

## Резервные позы монстров

Для всех резервных поз действует [то же правило](#монстры) — монстр смотрит вправо →.

Перед подключением резервного кадра подтверди действие или эффект у конкретного монстра. Статус «✅ резерв» отмечает графику, подготовленную заранее.

### `game/images/characters/stone_guardian/sprites/combat/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `stone_guardian_combat_fast_attack.webp` | Короткий резкий бросок. | ✅ резерв |
| `stone_guardian_combat_critical.webp` | Пиковый момент точного удара. | ✅ резерв |
| `stone_guardian_combat_defend.webp` | Прикрывает уязвимую часть тела. | ✅ резерв |
| `stone_guardian_combat_dodge.webp` | Уходит с линии удара. | ✅ |
| `stone_guardian_combat_frozen.webp` | Лёд сковал тело. | Пропуск · иммунитет к заморозке от экипировки |
| `stone_guardian_combat_webbed.webp` | Паутина стягивает конечности. | ✅ |
| `stone_guardian_combat_entangled.webp` | Щупальца удерживают корпус. | ✅ резерв |
| `stone_guardian_combat_paralyzed.webp` | Разряд, напряжённая неподвижная поза. | ✅ |
| `stone_guardian_combat_burning.webp` | Пламя по краям силуэта. | ✅ |
| `stone_guardian_combat_poisoned.webp` | Судорога, зеленоватая дымка. | ✅ |
| `stone_guardian_combat_fear.webp` | Пятится, сжимается от страха. | ✅ |
| `stone_guardian_combat_confused.webp` | Дезориентация, неуверенный разворот. | ✅ |
| `stone_guardian_combat_buff.webp` | Собранная поза, сияние усиления. | ✅ резерв |
| `stone_guardian_combat_skill.webp` | Характерный приём вида по бестиарию. | ✅ |
| `stone_guardian_combat_cast_magic.webp` | Сосредоточение перед заклинанием. | ✅ резерв |
| `stone_guardian_combat_heal.webp` | Восстановление, мягкий свет вокруг ран. | ✅ резерв |

### `game/images/characters/vishap/sprites/combat/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `vishap_combat_fast_attack.webp` | Короткий резкий бросок. | ✅ резерв |
| `vishap_combat_heavy_attack.webp` | Мощный удар всей массой. | ✅ резерв |
| `vishap_combat_critical.webp` | Пиковый момент точного удара. | ✅ резерв |
| `vishap_combat_defend.webp` | Прикрывает уязвимую часть тела. | ✅ резерв |
| `vishap_combat_dodge.webp` | Уходит с линии удара. | ✅ |
| `vishap_combat_frozen.webp` | Лёд сковал тело. | Пропуск · иммунитет к заморозке от экипировки |
| `vishap_combat_webbed.webp` | Паутина стягивает конечности. | ✅ |
| `vishap_combat_entangled.webp` | Щупальца удерживают корпус. | ✅ резерв |
| `vishap_combat_paralyzed.webp` | Разряд, напряжённая неподвижная поза. | ✅ |
| `vishap_combat_burning.webp` | Пламя по краям силуэта. | ✅ |
| `vishap_combat_poisoned.webp` | Судорога, зеленоватая дымка. | ✅ |
| `vishap_combat_fear.webp` | Пятится, сжимается от страха. | ✅ |
| `vishap_combat_confused.webp` | Дезориентация, неуверенный разворот. | ✅ |
| `vishap_combat_buff.webp` | Собранная поза, сияние усиления. | ✅ резерв |
| `vishap_combat_skill.webp` | Характерный приём вида по бестиарию. | ✅ |
| `vishap_combat_cast_magic.webp` | Сосредоточение перед заклинанием. | ✅ |
| `vishap_combat_heal.webp` | Восстановление, мягкий свет вокруг ран. | ✅ резерв |

### `game/images/characters/shade_hound/sprites/combat/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `shade_hound_combat_fast_attack.webp` | Короткий резкий бросок. | ✅ резерв |
| `shade_hound_combat_heavy_attack.webp` | Мощный удар всей массой. | ✅ резерв |
| `shade_hound_combat_critical.webp` | Пиковый момент точного удара. | ✅ резерв |
| `shade_hound_combat_defend.webp` | Прикрывает уязвимую часть тела. | ✅ резерв |
| `shade_hound_combat_dodge.webp` | Уходит с линии удара. | ✅ |
| `shade_hound_combat_frozen.webp` | Лёд сковал тело. | ✅ |
| `shade_hound_combat_webbed.webp` | Паутина стягивает конечности. | ✅ |
| `shade_hound_combat_entangled.webp` | Щупальца удерживают корпус. | ✅ резерв |
| `shade_hound_combat_paralyzed.webp` | Разряд, напряжённая неподвижная поза. | ✅ |
| `shade_hound_combat_burning.webp` | Пламя по краям силуэта. | ✅ |
| `shade_hound_combat_poisoned.webp` | Судорога, зеленоватая дымка. | ✅ |
| `shade_hound_combat_fear.webp` | Пятится, сжимается от страха. | ✅ |
| `shade_hound_combat_confused.webp` | Дезориентация, неуверенный разворот. | ✅ |
| `shade_hound_combat_buff.webp` | Собранная поза, сияние усиления. | ✅ резерв |
| `shade_hound_combat_skill.webp` | Характерный приём вида по бестиарию. | ✅ резерв |
| `shade_hound_combat_cast_magic.webp` | Сосредоточение перед заклинанием. | ✅ резерв |
| `shade_hound_combat_heal.webp` | Восстановление, мягкий свет вокруг ран. | ✅ резерв |

### `game/images/characters/mana_wisp/sprites/combat/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `mana_wisp_combat_fast_attack.webp` | Короткий резкий бросок. | ✅ резерв |
| `mana_wisp_combat_heavy_attack.webp` | Мощный удар всей массой. | ✅ резерв |
| `mana_wisp_combat_critical.webp` | Пиковый момент точного удара. | ✅ резерв |
| `mana_wisp_combat_defend.webp` | Прикрывает уязвимую часть тела. | ✅ резерв |
| `mana_wisp_combat_dodge.webp` | Уходит с линии удара. | ✅ |
| `mana_wisp_combat_frozen.webp` | Лёд сковал тело. | ✅ |
| `mana_wisp_combat_webbed.webp` | Паутина стягивает конечности. | ✅ |
| `mana_wisp_combat_entangled.webp` | Щупальца удерживают корпус. | ✅ резерв |
| `mana_wisp_combat_paralyzed.webp` | Разряд, напряжённая неподвижная поза. | ✅ |
| `mana_wisp_combat_burning.webp` | Пламя по краям силуэта. | ✅ |
| `mana_wisp_combat_poisoned.webp` | Судорога, зеленоватая дымка. | ✅ |
| `mana_wisp_combat_fear.webp` | Пятится, сжимается от страха. | ✅ |
| `mana_wisp_combat_confused.webp` | Дезориентация, неуверенный разворот. | ✅ |
| `mana_wisp_combat_buff.webp` | Собранная поза, сияние усиления. | ✅ резерв |
| `mana_wisp_combat_skill.webp` | Характерный приём вида по бестиарию. | ✅ |
| `mana_wisp_combat_cast_magic.webp` | Сосредоточение перед заклинанием. | ✅ |
| `mana_wisp_combat_heal.webp` | Восстановление, мягкий свет вокруг ран. | ✅ |

### `game/images/characters/frost_crawler/sprites/combat/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `frost_crawler_combat_fast_attack.webp` | Короткий резкий бросок. | ✅ резерв |
| `frost_crawler_combat_heavy_attack.webp` | Мощный удар всей массой. | ✅ резерв |
| `frost_crawler_combat_critical.webp` | Пиковый момент точного удара. | ✅ резерв |
| `frost_crawler_combat_defend.webp` | Прикрывает уязвимую часть тела. | ✅ резерв |
| `frost_crawler_combat_dodge.webp` | Уходит с линии удара. | ✅ |
| `frost_crawler_combat_frozen.webp` | Лёд сковал тело. | ✅ |
| `frost_crawler_combat_webbed.webp` | Паутина стягивает конечности. | ✅ |
| `frost_crawler_combat_entangled.webp` | Щупальца удерживают корпус. | ✅ резерв |
| `frost_crawler_combat_paralyzed.webp` | Разряд, напряжённая неподвижная поза. | ✅ |
| `frost_crawler_combat_burning.webp` | Пламя по краям силуэта. | ✅ |
| `frost_crawler_combat_poisoned.webp` | Судорога, зеленоватая дымка. | ✅ |
| `frost_crawler_combat_fear.webp` | Пятится, сжимается от страха. | ✅ |
| `frost_crawler_combat_confused.webp` | Дезориентация, неуверенный разворот. | ✅ |
| `frost_crawler_combat_buff.webp` | Собранная поза, сияние усиления. | ✅ резерв |
| `frost_crawler_combat_skill.webp` | Характерный приём вида по бестиарию. | ✅ |
| `frost_crawler_combat_cast_magic.webp` | Сосредоточение перед заклинанием. | ✅ |
| `frost_crawler_combat_heal.webp` | Восстановление, мягкий свет вокруг ран. | ✅ резерв |

### `game/images/characters/sporecap/sprites/combat/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `sporecap_combat_fast_attack.webp` | Короткий резкий бросок. | ✅ резерв |
| `sporecap_combat_heavy_attack.webp` | Мощный удар всей массой. | ✅ резерв |
| `sporecap_combat_critical.webp` | Пиковый момент точного удара. | ✅ резерв |
| `sporecap_combat_defend.webp` | Прикрывает уязвимую часть тела. | ✅ резерв |
| `sporecap_combat_dodge.webp` | Уходит с линии удара. | ✅ |
| `sporecap_combat_frozen.webp` | Лёд сковал тело. | ✅ |
| `sporecap_combat_webbed.webp` | Паутина стягивает конечности. | ✅ |
| `sporecap_combat_entangled.webp` | Щупальца удерживают корпус. | ✅ резерв |
| `sporecap_combat_paralyzed.webp` | Разряд, напряжённая неподвижная поза. | ✅ |
| `sporecap_combat_burning.webp` | Пламя по краям силуэта. | ✅ |
| `sporecap_combat_poisoned.webp` | Судорога, зеленоватая дымка. | ✅ |
| `sporecap_combat_fear.webp` | Пятится, сжимается от страха. | ✅ |
| `sporecap_combat_confused.webp` | Дезориентация, неуверенный разворот. | ✅ |
| `sporecap_combat_buff.webp` | Собранная поза, сияние усиления. | ✅ резерв |
| `sporecap_combat_skill.webp` | Характерный приём вида по бестиарию. | ✅ |
| `sporecap_combat_cast_magic.webp` | Сосредоточение перед заклинанием. | ✅ |
| `sporecap_combat_heal.webp` | Восстановление, мягкий свет вокруг ран. | ✅ |

### `game/images/characters/blade_stalker/sprites/combat/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `blade_stalker_combat_fast_attack.webp` | Короткий резкий бросок. | ✅ резерв |
| `blade_stalker_combat_heavy_attack.webp` | Мощный удар всей массой. | ✅ резерв |
| `blade_stalker_combat_critical.webp` | Пиковый момент точного удара. | ✅ резерв |
| `blade_stalker_combat_defend.webp` | Прикрывает уязвимую часть тела. | ✅ резерв |
| `blade_stalker_combat_dodge.webp` | Уходит с линии удара. | ✅ |
| `blade_stalker_combat_frozen.webp` | Лёд сковал тело. | ✅ |
| `blade_stalker_combat_webbed.webp` | Паутина стягивает конечности. | ✅ |
| `blade_stalker_combat_entangled.webp` | Щупальца удерживают корпус. | ✅ резерв |
| `blade_stalker_combat_paralyzed.webp` | Разряд, напряжённая неподвижная поза. | ✅ |
| `blade_stalker_combat_burning.webp` | Пламя по краям силуэта. | ✅ |
| `blade_stalker_combat_poisoned.webp` | Судорога, зеленоватая дымка. | ✅ |
| `blade_stalker_combat_fear.webp` | Пятится, сжимается от страха. | ✅ |
| `blade_stalker_combat_confused.webp` | Дезориентация, неуверенный разворот. | ✅ |
| `blade_stalker_combat_buff.webp` | Собранная поза, сияние усиления. | ✅ |
| `blade_stalker_combat_skill.webp` | Характерный приём вида по бестиарию. | ✅ резерв |
| `blade_stalker_combat_cast_magic.webp` | Сосредоточение перед заклинанием. | ✅ резерв |
| `blade_stalker_combat_heal.webp` | Восстановление, мягкий свет вокруг ран. | ✅ резерв |

### `game/images/characters/rootling/sprites/combat/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `rootling_combat_fast_attack.webp` | Короткий резкий бросок. | ✅ резерв |
| `rootling_combat_heavy_attack.webp` | Мощный удар всей массой. | ✅ резерв |
| `rootling_combat_critical.webp` | Пиковый момент точного удара. | ✅ резерв |
| `rootling_combat_defend.webp` | Прикрывает уязвимую часть тела. | ✅ резерв |
| `rootling_combat_dodge.webp` | Уходит с линии удара. | ✅ |
| `rootling_combat_frozen.webp` | Лёд сковал тело. | ✅ |
| `rootling_combat_webbed.webp` | Паутина стягивает конечности. | ✅ |
| `rootling_combat_entangled.webp` | Щупальца удерживают корпус. | ✅ резерв |
| `rootling_combat_paralyzed.webp` | Разряд, напряжённая неподвижная поза. | ✅ |
| `rootling_combat_burning.webp` | Пламя по краям силуэта. | ✅ |
| `rootling_combat_poisoned.webp` | Судорога, зеленоватая дымка. | ✅ |
| `rootling_combat_fear.webp` | Пятится, сжимается от страха. | ✅ |
| `rootling_combat_confused.webp` | Дезориентация, неуверенный разворот. | ✅ |
| `rootling_combat_buff.webp` | Собранная поза, сияние усиления. | ✅ резерв |
| `rootling_combat_skill.webp` | Характерный приём вида по бестиарию. | ✅ |
| `rootling_combat_cast_magic.webp` | Сосредоточение перед заклинанием. | ✅ |
| `rootling_combat_heal.webp` | Восстановление, мягкий свет вокруг ран. | ✅ |

## Итог обработки

Готовы 45 основных кадров монстров, 22 кадра Айронклад, 24 иконки и 133 дополнительные позы монстров. По согласованию с владельцем 59 кадров подготовлены заранее. Отметка «✅ резерв» означает, что файл есть, но источник действия для этого бойца пока не подтверждён.

- Для Айронклад не найден источник эффектов `stun`, `freeze` и `fear` на стороне союзников. Тяжёлый удар врага накладывает `daze`, ему соответствует `confused`.
- Для восьми противников подготовлено 56 таких кадров, включая быстрые атаки, критические удары, защиту и захват щупальцами. Пропущены только заморозки Стража и Вишапа. В [правилах экипировки](../../../game/features/equipment/power.rpy) заморозка исключает боссов и роль `guardian`.
- При параллельных обновлениях ветки GitHub отклонял отдельные отправки. После синхронизации отправки прошли. Конфликтов содержимого не возникло.

## Сверка с механиками Codex 4 на 97e453dd

Само наличие ключа в `combat_pose` не означает, что боец выполняет действие. Замечания по показу замаха, удару хвостом и лечению переданы в [Codex 4](CODEX_4.md#выбор-боевых-кадров-после-подключения-способностей).

| Механика | Какие кадры уже есть | Что учитывать при подключении |
|---|---|---|
| Замах Стража | `stone_guardian_windup.png`, `stone_guardian_combat_skill.webp`, отдельный `heavy_attack` | При `charging` экран выбирает `combat_skill` из базовой стойки. Для подготовки удара подходит уже нарисованный `windup`. Сам удар имеет отдельный тег. |
| Вишап | `combat_skill` для хвоста и `combat_cast_magic` для выдоха | Вишап хранит цель в `warning`, а не в `charging`. Оба удара передают `spell`. Для хвоста нужен отдельный выбор `combat_skill` до очистки метки. |
| Лечение | `combat_heal` у mana_wisp, sporecap и rootling | Обе ветки самолечения меняют HP без явного действия `heal` в `battle.outcome`. Для показа кадра нужно передавать действие визуальному слою. |
| Ярость | `blade_stalker_combat_buff.webp` | Экран выбирает усиление при активном бонусе ярости, если нет более приоритетной позы. |
| Электрический разряд | `combat_cast_magic` у mana_wisp и frost_crawler | Способность передаёт `spell`. Для жертвы разряда используется `combat_paralyzed`. |
| Эффект при попадании | Реакции на эффекты и базовая атака | Наложение эффекта не означает, что атакующий получает отдельное действие `skill`. Заряженный удар может вызвать `daze`, которому соответствует `combat_confused`. |

Источники — [реестр](../../../game/features/combat/enemy_abilities.rpy), [экран](../../../game/features/combat/squad_battle_screen.rpy), [ход противника](../../../game/features/combat/squad_combat.rpy), [Вишап](../../../game/features/combat/vishap.rpy) и [передача действий](../../../game/features/combat/battle_visuals.rpy). Сверка по исходникам без запуска игры.
