# Codex 5 — Дополнительная графика

Работай от корня проекта только с путями ниже. Перед генерацией сверяй текущую ветку и задания 1–4. Если ресурс уже есть в подходящем формате или назначен другому агенту, пропусти его. Сохраняй стиль соседних изображений. Помечай готовые строки ✅. Не меняй код.

Всего 128 отдельных файлов.

### `game/images/locations/`

Непрозрачные фоны 2560 × 1440 без персонажей и интерфейса. Сохраняй свободный передний план для диалогов.

| Файл | Что создать |
| --- | --- |
| `gym.webp` | Спортзал академии с тренировочным инвентарём у стен. [Сцена](../../../game/world/locations.rpy#L210) |
| `school_shower.webp` | Пустая душевая академии, плитка, перегородки и скамья. [Сцена](../../../game/world/locations.rpy#L211) |
| `forest_ritual.webp` | Поляна обряда, клетка со светящимися мотыльками и фонари среди деревьев. [Сцена](../../../game/story/last_bus/route.rpy#L133) |
| `orphanage.webp` | Спальня приюта, ряд простых кроватей и личные вещи воспитанников. [Сцена](../../../game/story/last_bus/route.rpy#L286) |
| `old_depot.webp` | Старое депо с постом караула, воротами и глубокими тенями. [Сцена](../../../game/story/last_bus/route.rpy#L303) |
| `forest_bus_exterior.webp` | Остановка у леса. Покажи автобус снаружи, сверяйся с салоном и фоном bus_stop. [Сцена](../../../game/story/day_03/beginner_forest_route.rpy#L6) |

### `game/images/items/small/`

Прозрачные иконки 256 × 256 без рамок и текста. [Каталог зелий](../../../game/features/crafting/tonics.rpy#L29) задаёт три разных файла на свойство. Внутри серии сохраняй цвет жидкости и знак свойства, меняй объём и силуэт флакона. Значки боевых эффектов остаются в CODEX_2.

| Файл | Что создать |
| --- | --- |
| `gear_dragonstar.webp` | [Сердце Полярной звезды](../../../game/features/equipment/catalog.rpy#L37). Мифический клинок с огнём внутри остывшего металла, диагональная композиция. |
| `tonic_spd.webp` | Зелье скорости · малое |
| `tonic_spd_medium.webp` | Зелье скорости · среднее |
| `tonic_spd_large.webp` | Зелье скорости · большое |
| `tonic_atk.webp` | Зелье силы · малое |
| `tonic_atk_medium.webp` | Зелье силы · среднее |
| `tonic_atk_large.webp` | Зелье силы · большое |
| `tonic_def.webp` | Каменная кожа · малое |
| `tonic_def_medium.webp` | Каменная кожа · среднее |
| `tonic_def_large.webp` | Каменная кожа · большое |
| `tonic_matk.webp` | Ясность разума · малое |
| `tonic_matk_medium.webp` | Ясность разума · среднее |
| `tonic_matk_large.webp` | Ясность разума · большое |
| `tonic_mdef.webp` | Зеркальная вуаль · малое |
| `tonic_mdef_medium.webp` | Зеркальная вуаль · среднее |
| `tonic_mdef_large.webp` | Зеркальная вуаль · большое |
| `tonic_eva.webp` | Кошачий шаг · малое |
| `tonic_eva_medium.webp` | Кошачий шаг · среднее |
| `tonic_eva_large.webp` | Кошачий шаг · большое |
| `tonic_fire_resistance.webp` | Зелье огнестойкости · малое |
| `tonic_fire_resistance_medium.webp` | Зелье огнестойкости · среднее |
| `tonic_fire_resistance_large.webp` | Зелье огнестойкости · большое |
| `tonic_ice_resistance.webp` | Зимнее тепло · малое |
| `tonic_ice_resistance_medium.webp` | Зимнее тепло · среднее |
| `tonic_ice_resistance_large.webp` | Зимнее тепло · большое |
| `tonic_lightning_resistance.webp` | Громоотвод · малое |
| `tonic_lightning_resistance_medium.webp` | Громоотвод · среднее |
| `tonic_lightning_resistance_large.webp` | Громоотвод · большое |
| `tonic_poison_resistance.webp` | Змеиная сыворотка · малое |
| `tonic_poison_resistance_medium.webp` | Змеиная сыворотка · среднее |
| `tonic_poison_resistance_large.webp` | Змеиная сыворотка · большое |
| `tonic_dark_resistance.webp` | Солнечная настойка · малое |
| `tonic_dark_resistance_medium.webp` | Солнечная настойка · среднее |
| `tonic_dark_resistance_large.webp` | Солнечная настойка · большое |
| `tonic_holy_resistance.webp` | Сумеречная настойка · малое |
| `tonic_holy_resistance_medium.webp` | Сумеречная настойка · среднее |
| `tonic_holy_resistance_large.webp` | Сумеречная настойка · большое |
| `tonic_stun_resistance.webp` | Ясная голова · малое |
| `tonic_stun_resistance_medium.webp` | Ясная голова · среднее |
| `tonic_stun_resistance_large.webp` | Ясная голова · большое |
| `tonic_status_resistance.webp` | Невозмутимость · малое |
| `tonic_status_resistance_medium.webp` | Невозмутимость · среднее |
| `tonic_status_resistance_large.webp` | Невозмутимость · большое |
| `tonic_critical_chance.webp` | Острый глаз · малое |
| `tonic_critical_chance_medium.webp` | Острый глаз · среднее |
| `tonic_critical_chance_large.webp` | Острый глаз · большое |
| `tonic_critical_damage.webp` | Ярость · малое |
| `tonic_critical_damage_medium.webp` | Ярость · среднее |
| `tonic_critical_damage_large.webp` | Ярость · большое |
| `tonic_armor_penetration.webp` | Кислотный клинок · малое |
| `tonic_armor_penetration_medium.webp` | Кислотный клинок · среднее |
| `tonic_armor_penetration_large.webp` | Кислотный клинок · большое |
| `tonic_magic_penetration.webp` | Разрыв чар · малое |
| `tonic_magic_penetration_medium.webp` | Разрыв чар · среднее |
| `tonic_magic_penetration_large.webp` | Разрыв чар · большое |
| `tonic_block_chance.webp` | Несокрушимость · малое |
| `tonic_block_chance_medium.webp` | Несокрушимость · среднее |
| `tonic_block_chance_large.webp` | Несокрушимость · большое |
| `tonic_lifesteal.webp` | Рубиновая кровь · малое |
| `tonic_lifesteal_medium.webp` | Рубиновая кровь · среднее |
| `tonic_lifesteal_large.webp` | Рубиновая кровь · большое |
| `tonic_healing_bonus.webp` | Живая вода · малое |
| `tonic_healing_bonus_medium.webp` | Живая вода · среднее |
| `tonic_healing_bonus_large.webp` | Живая вода · большое |
| `tonic_damage_reduction.webp` | Драконья чешуя · малое |
| `tonic_damage_reduction_medium.webp` | Драконья чешуя · среднее |
| `tonic_damage_reduction_large.webp` | Драконья чешуя · большое |
| `tonic_combat_hp_regen.webp` | Зелье регенерации · малое |
| `tonic_combat_hp_regen_medium.webp` | Зелье регенерации · среднее |
| `tonic_combat_hp_regen_large.webp` | Зелье регенерации · большое |
| `tonic_mp_regen.webp` | Звёздная роса · малое |
| `tonic_mp_regen_medium.webp` | Звёздная роса · среднее |
| `tonic_mp_regen_large.webp` | Звёздная роса · большое |

### `game/images/ui/combat/effects/`

[Статусы в бою](../../../game/features/combat/squad_battle_screen.rpy#L706). Прозрачный квадрат, читаемый при 46 × 46. Для бонусов ориентируйся на одноимённые значки stats. Символ должен отличаться от базовой характеристики.

| Файл | Что создать |
| --- | --- |
| `daze.webp` | Ошеломление, звёздочки над головой. |
| `wet.webp` | Промокание, капли воды. |
| `tentacles.webp` | Захват мимика, скрученные щупальца. |
| `atk.webp` | Бонус атаки, меч. |
| `vit.webp` | Бонус живучести, сердце. |
| `eva.webp` | Бонус уклонения, уходящий силуэт. |
| `spd.webp` | Бонус скорости, крыло. |
| `def.webp` | Бонус защиты, щит. |

## Боевые позы союзников

[Экран отряда](../../../game/features/combat/squad_battle_screen.rpy#L34) использует [combat_pose](../../../game/features/combat/squad_battle_screen.rpy#L682). В CODEX_1 была поручена только сверка этих поз. В каждой папке бери за основу готовый боевой WebP без суффикса. Повторяй его холст, масштаб, направление, экипировку и линию стоп. Фон прозрачный. Сначала создай атаку, получение урона и поражение. Перед рисованием статуса проверь его применимость в текущей версии игры.


### `game/images/characters/aurelia/sprites/combat/`

Аурелия. Сохрани клинок и паладинские доспехи. [Иммунитет к паутине и щупальцам](../../../game/features/combat/squad_combat.rpy#L287) учтён.

| Файл | Что создать |
| --- | --- |
| `aurelia_combat_attack.webp` | Обычный удар |
| `aurelia_combat_hurt.webp` | Отдача от попадания |
| `aurelia_combat_defeated.webp` | Поражение, опустилась на землю |
| `aurelia_combat_fast_attack.webp` | Быстрый выпад |
| `aurelia_combat_heavy_attack.webp` | Тяжёлый удар с замахом |
| `aurelia_combat_critical.webp` | Критическое попадание по врагу |
| `aurelia_combat_defend.webp` | Защитная стойка |
| `aurelia_combat_dodge.webp` | Уход с линии удара |
| `aurelia_combat_cast_magic.webp` | Применение магии |
| `aurelia_combat_heal.webp` | Восстановление здоровья |
| `aurelia_combat_buff.webp` | Усиление |
| `aurelia_combat_stunned.webp` | Оглушение |
| `aurelia_combat_confused.webp` | Дезориентация |
| `aurelia_combat_frozen.webp` | Скована льдом |
| `aurelia_combat_paralyzed.webp` | Паралич от разряда |
| `aurelia_combat_burning.webp` | Горение |
| `aurelia_combat_poisoned.webp` | Отравление |
| `aurelia_combat_fear.webp` | Отступает в страхе |
| `aurelia_combat_debuff.webp` | Ослабление, пошатнувшаяся стойка |

### `game/images/characters/ironclad/sprites/combat/`

Айронклад. Сохрани молот, рабочий фартук и пропорции.

| Файл | Что создать |
| --- | --- |
| `ironclad_combat_attack.webp` | Обычный удар |
| `ironclad_combat_hurt.webp` | Отдача от попадания |
| `ironclad_combat_defeated.webp` | Поражение, опустилась на землю |
| `ironclad_combat_fast_attack.webp` | Быстрый выпад |
| `ironclad_combat_heavy_attack.webp` | Тяжёлый удар с замахом |
| `ironclad_combat_critical.webp` | Критическое попадание по врагу |
| `ironclad_combat_defend.webp` | Защитная стойка |
| `ironclad_combat_dodge.webp` | Уход с линии удара |
| `ironclad_combat_cast_magic.webp` | Применение магии |
| `ironclad_combat_heal.webp` | Восстановление здоровья |
| `ironclad_combat_buff.webp` | Усиление |
| `ironclad_combat_skill.webp` | Сокрушитель наковален |
| `ironclad_combat_stunned.webp` | Оглушение |
| `ironclad_combat_confused.webp` | Дезориентация |
| `ironclad_combat_frozen.webp` | Скована льдом |
| `ironclad_combat_webbed.webp` | Опутана паутиной |
| `ironclad_combat_entangled.webp` | Захват щупальцами |
| `ironclad_combat_paralyzed.webp` | Паралич от разряда |
| `ironclad_combat_burning.webp` | Горение |
| `ironclad_combat_poisoned.webp` | Отравление |
| `ironclad_combat_fear.webp` | Отступает в страхе |
| `ironclad_combat_debuff.webp` | Ослабление, пошатнувшаяся стойка |

## Для интеграции без повторной генерации

- [Кнопка сдачи поручения](../../../game/world/location_hud.rpy#L54) запрашивает `academy_library_report.webp`. В папке действий осталась иконка `academy_ivar_quests.webp`. Её можно переименовать после сверки назначения.
- [Вставка душевой](../../../game/world/rest_controller.rpy#L98) ожидает `game/images/events/nyra_shower.webp`. Сверить с уже известной сценой web_morning в CODEX_2 перед заказом отдельного кадра.
- Для комнаты Найры существуют четыре варианта освещения. У главного меню и рамки подтверждения есть действующие альтернативы. Дубли не нужны.
