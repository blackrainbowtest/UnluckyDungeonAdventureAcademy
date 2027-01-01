# Основная документация проекта UDAA

Unlucky Dungeon Adventure Academy · Ren’Py 8.5.3 · 0.2.0-alpha · ориентир по коду на `8616fac1`.

**Для следующей сессии.** Прочитай этот файл, открой реализацию нужной операции и один реальный вызов. Проверь изменения после указанного коммита через `git log --oneline 8616fac1..HEAD -- game/нужный_путь`. При расхождении обнови этот справочник по коду. Ветки разработки и выпуска — `refactor/character-registry` и `main`.

Пути ниже отсчитываются от `game/`. В таблицах слева файл, справа имена для поиска. `label` — переход или вызов сценария, `screen` — интерфейс. Остальные имена обозначают функции, классы и данные общего хранилища Ren’Py. В игре есть и одноимённые поля разных объектов.

**Как читать выборочно.** Из корня репозитория выполни `grep "^## " docs/PROJECT.md` для списка разделов. Например, только бой — `sed -n '/^## 3\./,/^## 4\./p' docs/PROJECT.md`. Для задачи на стыке механик прочитай оба раздела.

**Правило изменения состояния.** Экран получает данные и передаёт намерение через действие кнопки или `Return`. Контроллер координирует сцену. Владелец механики проверяет условия и меняет состояние. Не выдавать предметы, опыт или золото во время вычисления экрана — Ren’Py может повторить его. Условия, уведомления и события входят в контракт операции.

## 1. Инвентарь, склад и деньги

| Файл | Что искать |
|---|---|
| [`features/items/items.rpy`](../game/features/items/items.rpy) | `item_database` — каталог шаблонов. Тип, лимит стопки, стоимость. При добавлении предмета проверь также исходный каталог его механики и порядок сборки. |
| [`features/inventory/inventory.rpy`](../game/features/inventory/inventory.rpy) | `inventory_add` выдаёт новые вещи. Здесь хранится `inventory["slots"]`. `inventory_category` выбирает resources, equipment, quest или keys. `inventory_count` считает всё, `inventory_transferable_count` исключает надетое. `inventory_remove` списывает по ID, `inventory_remove_at` по индексу. |
| [`features/inventory/item_actions.rpy`](../game/features/inventory/item_actions.rpy) | `inventory_share` — использование и передача. `inventory_recipient` проверяет цель, `inventory_vitals` читает показатели. Еда проходит через `inventory_consume_food`, зелья через `inventory_take_potion` из inventory.rpy. |
| [`features/inventory/storage.rpy`](../game/features/inventory/storage.rpy) | `bag_transfer` — перенос в `bedroom_stacks` или выброс после проверки выбранных стопок. `store_resources` — быстрая разгрузка. `withdraw_stack` возвращает целую стопку, сохраняя её метаданные. Нового получения для квеста нет. |
| [`features/economy/wallet.rpy`](../game/features/economy/wallet.rpy) | `inventory_gain_gold` и `inventory_spend_gold` меняют `inventory["gold"]`, учитывают достижения и расходы. Проверка достаточности денег лежит на вызывающем коде. |
| [`features/economy/market.rpy`](../game/features/economy/market.rpy) | `market_refresh_all` обновляет ассортимент, `market_supply` ищет предложение. `market_buy` покупает одну позицию по проверенной цене и возвращает текст результата. `market_buy_resources` оформляет проверенную корзину материалов, возвращает bool. |
| [`features/economy/shop.rpy`](../game/features/economy/shop.rpy) | `academy_shop_trade` — вход обычной торговли. `academy_buy_item`, `academy_sell_item`, `academy_shop_sale_offer` — покупка, продажа и оценка. |
| [`features/economy/goblin.rpy`](../game/features/economy/goblin.rpy) | Витрина академии и экспедиционной лавки. `goblin_quote` показывает карточку и предлагает торг при нехватке золота. В [market.rpy](../game/features/economy/market.rpy) `goblin_offer` вычитает целую часть 20% цены. `market_buy` повторно проверяет предложение и отмечает `goblin_deal_day` только после покупки. Лимит общий для двух лавок. |

**Выдать новый предмет** — `inventory_add("bread", 2)`. При False не списывай оплату и не отмечай награду полученной. Успех фиксирует всю партию одного ID и сам вызывает `quest_event("obtain", item_id, amount)`. Для готовой вещи передавай `instance=` по одной штуке, для генерации — `source=` и при необходимости `generation_context=`. Для еды и зелий есть `food_quality=` и `potion=`. Переполнение через `allow_overflow` применимо только к ресурсам.

**Стопка** — `(item_id, количество, *метаданные)` или пустая ячейка None. Хвост зависит от типа. Внутренний `_inventory_place` может частично изменить переданный список даже при False. При лимите работай с копией. `inventory_can_exchange` моделирует обмен, ничего не выдаёт. `inventory_use_tool` совмещает износ и помещение добычи на одной копии, возвращает оставшиеся использования, включая 0, при неудаче None.

**Докупить ингредиенты** — кухня, кузница или алхимия пересчитывает предложение и сверяет его с окном подтверждения. Далее `market_buy_resources(order, cost, shops)` проверяет золото → `inventory_resource_draft` готовит все ресурсы с учётом вместимости и uses → `market_reserve_order` проверяет и уменьшает остатки → фиксируются слоты и расход → для каждого ID идут buy и obtain. Порядок магазинов и цены задаёт конкретное ремесло. Не вызывать повторно `inventory_add` после успешной закупки.

## 2. Создание, прокачка, отряд и вещи

| Файл | Что искать |
|---|---|
| [`script.rpy`](../game/script.rpy) | label start → рынок, музыка, обучение, создание → `day_01_start` после confirmed. |
| [`features/player/character_creation.rpy`](../game/features/player/character_creation.rpy) | screen create_nyra и `create_nyra_tutorial` — портрет, имя, стартовые очки, таланты и объяснения. |
| [`features/player/player.rpy`](../game/features/player/player.rpy) | `player` хранит Найру. `player_base_stat` и `player_stat_value` читают статы. `gain_player_exp` выдаёт опыт. `player_sync_mana_capacity` обновляет пределы. |
| [`features/player/energy.rpy`](../game/features/player/energy.rpy) | `energy_can_spend`, `energy_spend`, `energy_restore`, `energy_reset_day` — доступ, расход, восстановление, новый день. |
| [`features/player/satiety.rpy`](../game/features/player/satiety.rpy) | `satiety_change`, `satiety_bonus`, `meal_effects` — голод и модификаторы еды по персонажу. |
| [`features/squad/progression.rpy`](../game/features/squad/progression.rpy) | `hero_classes` фиксирует класс, `growth_roles` задаёт подклассы. `hero_subclass` читает выбор, `creation_role` и `choose_subclass` меняют его. `role_stats` рассчитывает основу, `advance_nyra` и `companion_gain` проводят рост, `growth_save` применяет распределение. |
| [`features/squad/squad.rpy`](../game/features/squad/squad.rpy) | `squad_members`, `squad_formation`, `squad_equipped`, `squad_expedition_vitals`. `squad_assign`, `squad_move_member`, `squad_set_formation` меняют строй. `squad_guest_roster` даёт временный состав. `squad_allied_stats` собирает характеристики, `squad_daily_care` обслуживает союзников. |
| [`features/squad/squad_screen.rpy`](../game/features/squad/squad_screen.rpy) | `member_growth`, `growth_body`, `nyra_role_picker` — общие экраны развития и выбора подкласса. |
| [`features/equipment/power.rpy`](../game/features/equipment/power.rpy) | `power_generate` создаёт свойства экземпляра. `gear_wear_action` обрабатывает износ от действия. |
| [`features/equipment/equipment.rpy`](../game/features/equipment/equipment.rpy) | `equipment_new_stack` присваивает серийный номер. `equipment_stack` ищет по нему. `equipment_set(slot, serial, owner="nyra")` надевает, None снимает. Проверяет блокировки, уровень и сумку. `equipment_bonus` суммирует бонусы. |
| [`features/equipment/affixes.rpy`](../game/features/equipment/affixes.rpy) | `battle_bonus` читает боевые модификаторы. Здесь же названия комплектов и `gear_roll` для процентных проверок. |

За уровень класс даёт 3 фиксированных пункта, подкласс 1, отдельно 2 свободных и 1 очко навыков. Для отображения подкласса используй `hero_subclass`. У спутников `member_role` может обозначать боевую специализацию. Вне боя HP и MP Найры меняют `change_player_hp` и `change_player_mp`. В ходе боя актуальны данные `battle.units`.

## 3. Бой и магия

| Файл | Что искать |
|---|---|
| [`features/combat/squad_battle_controller.rpy`](../game/features/combat/squad_battle_controller.rpy) | label dungeon_combat → dungeon_squad_combat. Создание `squad_battle`, обучение, цикл действий, результат. Передавай `background_kind`, `roster`, `reward_kind` по образцу нужного режима. |
| [`features/combat/squad_combat.rpy`](../game/features/combat/squad_combat.rpy) | `SquadCombat` владеет бойцами, очередью и эффектами. `prepare_actor` готовит ход, `available` и `targets` проверяют команду. `ally_turn` / `enemy_turn` исполняют, `receive_hit` принимает удар, `advance` обновляет ход. `result` определяет итог, `finish` сохраняет ресурсы и обрабатывает опыт союзников. |
| [`features/combat/battle_visuals.rpy`](../game/features/combat/battle_visuals.rpy) | `squad_resolve_visual` связывает исполнение команды с анимацией. Не выполнять команду второй раз из кадра попадания. |
| [`features/combat/dungeon_combat.rpy`](../game/features/combat/dungeon_combat.rpy) | `dungeon_turn_gap` задаёт интервал, `dungeon_attack_values` рассчитывает удар и промах, `combat_attack_forecast` даёт прогноз. Эффекты описаны в `dungeon_effect_specs`. |
| [`features/combat/party_balance.rpy`](../game/features/combat/party_balance.rpy) | `encounter_strength` оценивает состав, `encounter_hp_rate` даёт поправку здоровья. Сюжетные и учебные исключения задаёт контроллер. |
| [`features/combat/control.rpy`](../game/features/combat/control.rpy) | `control_chance` сравнивает контроль источника и цели, учитывает иммунитеты. `technique_chance` добавляет ранг приёма. `SquadCombat.add_effect` применяет состояние, сам по себе не заменяет проверку шанса. |
| [`features/combat/spellbook.rpy`](../game/features/combat/spellbook.rpy) | `magic_type`, `spell_rank`, `resonance`, `safe_spell_mp` — стихия, ранг, резонанс и безопасная мана. |
| [`features/combat/spell_charge.rpy`](../game/features/combat/spell_charge.rpy) | `spell_budget` оценивает вложение MP, `spell_blessing` и `spell_affliction` рассчитывают эффекты. `charged_spell` читает заряд, `finish_charge` обрабатывает риск перегрева. |
| [`features/combat/active_skills.rpy`](../game/features/combat/active_skills.rpy) | Активные техники и `skill_hint`. Вероятности пассивных срабатываний см. `combat_passives.rpy`. |
| [`features/combat/squad_battle_screen.rpy`](../game/features/combat/squad_battle_screen.rpy) | Экраны `squad_battle_scene` и `squad_battle_controls`. Рядом `radial_controls.rpy` — команды, `inspection.rpy` — осмотр, `status_masks.rpy` — визуальные эффекты. |
| [`story/combat_intro.rpy`](../game/story/combat_intro.rpy) | `stream_training` — первый бой, пропуск и повторный просмотр из осмотра. Выбор бонуса при встрече с боссом отдельно в `features/combat/reaction_cards.rpy`. |

Последнее основное действие закрывает ход. Навыки и предметы обычно используют дополнительное. Для изменения длительности или шанса проверь одновременно расчёт, применение и подсказку. Формулы и цены характеристик — [MAGIC.md](tasks/MAGIC.md).

## 4. Подземелья, монстры и награды

| Файл | Что искать |
|---|---|
| [`features/dungeons/expedition.rpy`](../game/features/dungeons/expedition.rpy) | `dungeon_can_enter` проверяет допуск, `expedition_cost` считает цену, `pay_expedition` тратит энергию за вход. `dungeon_deliver_item` возвращает фактически выданное количество, расходует очередь экземпляров. |
| [`features/dungeons/starter_cave_controller.rpy`](../game/features/dungeons/starter_cave_controller.rpy) | Сценарный цикл `starter_cave_entry` → `starter_cave_explore` → `starter_cave_fight` → возвращение, выход или поражение. Здесь искать вызовы экранов и переходы. |
| [`features/dungeons/starter_cave.rpy`](../game/features/dungeons/starter_cave.rpy) | `starter_cave_generate_rooms` строит этаж. `starter_cave_can_move` и `starter_cave_move` проверяют и выполняют переход. `starter_cave_discover`, `starter_cave_open_chest`, `starter_cave_claim_chest` — осмотр и сундуки. |
| [`features/dungeons/cave_exploration.rpy`](../game/features/dungeons/cave_exploration.rpy) | `cave_path` и `cave_route` — маршрут. `cave_check_ambush` — засада. `cave_force_door` и `cave_door_recoil` — взлом силой и отдача. `cave_mine_hit` — добыча руды. |
| [`features/lockpicking/lockpicking_logic.rpy`](../game/features/lockpicking/lockpicking_logic.rpy) | `start_lockpicking` и `LockpickingSession` — интерактивное вскрытие замка. |
| [`features/dungeons/starter_cave_catalog.rpy`](../game/features/dungeons/starter_cave_catalog.rpy) | `dungeon_enemies` и `starter_cave_enemies` — данные мобов и составы. Для нового врага проверь `cave_packs.rpy`, `features/combat/enemy_abilities.rpy`, дроп и справочник. |
| [`features/loot/room_rewards.rpy`](../game/features/loot/room_rewards.rpy) | `RoomRewards.roll` и `fallen` собирают лут по врагам. `claim` один раз фиксирует победы, знания, XP Найры, золото и вещи. Излишки зависят от режима — ожидающая добыча пещеры, web_cache или bus_loot. Анимация в `room_animation.rpy`. |
| [`features/loot/chest_loot.rpy`](../game/features/loot/chest_loot.rpy) | `chest_loot_generate` формирует содержимое, `chest_loot_take` выдаёт. Профили в `chests.rpy`. Правила бюджетов, материалов и экипировки в `dungeon_rewards.rpy`. |
| [`features/encyclopedia/monster_encyclopedia.rpy`](../game/features/encyclopedia/monster_encyclopedia.rpy) | `encyclopedia_learn` обновляет изученные факты. При правке мест обитания и добычи сверь `field_guide`. |
| [`features/encyclopedia/field_guide.rpy`](../game/features/encyclopedia/field_guide.rpy) | `field_guide` — справочник локаций и выпадений. `guide_records` и `guide_odds` формируют данные для показа. |

## 5. Ремёсла и сбор

| Файл | Что искать |
|---|---|
| [`features/crafting/forge_catalog.rpy`](../game/features/crafting/forge_catalog.rpy) | `forge_recipes`, `forge_tiers` и `alchemy_recipes` — данные для кузницы и алхимии. |
| [`features/crafting/masters.rpy`](../game/features/crafting/masters.rpy) | `recipe_access` проверяет допуск, `study_recipe` учит рецепту. Инструменты Морвель — `alchemy_missing_tools`, `alchemy_buy_tool`. |
| [`features/crafting/forge_logic.rpy`](../game/features/crafting/forge_logic.rpy) | `forge_required` собирает требования, `forge_purchase_missing` закупает материалы. `forge_begin` и `forge_resolve` открывают и завершают работу. `repair_commit` выполняет ремонт. Здесь же `alchemy_brew` и `alchemy_auto_brew`. |
| [`features/crafting/craft_progress.rpy`](../game/features/crafting/craft_progress.rpy) | `craft_plan` рассчитывает план, `craft_gain` меняет мастерство. |
| [`features/crafting/alchemy.rpy`](../game/features/crafting/alchemy.rpy) | `AlchemyCircle`, `alchemy_match`, `alchemy_analyze` — ввод и проверка геометрии. Закупка — `market_alchemy_quote` и `market_alchemy_buy` в economy/market.rpy. |
| [`features/cooking/food_catalog.rpy`](../game/features/cooking/food_catalog.rpy) | `kitchen_recipes`, `food_satiety` и каталог еды. |
| [`features/cooking/kitchen_logic.rpy`](../game/features/cooking/kitchen_logic.rpy) | `kitchen_purchase_missing` покупает ингредиенты. `KitchenPreparation.finish` завершает готовку через `day_02_cook_breakfast`. Историческое имя используется и за пределами второго дня. |
| [`features/gathering/gathering.rpy`](../game/features/gathering/gathering.rpy) | `ForestGathering` хранит состояние сбора. `forest_gathering_store_loot` передаёт добычу. |

## 6. Мир, время, персонажи и сюжет

| Файл | Что искать |
|---|---|
| [`core/calendar.rpy`](../game/core/calendar.rpy) | `game_calendar` хранит дату и час. `calendar_advance_hour`, `calendar_set_hour`, `calendar_set_period` — переходы времени. `calendar_elapsed_days` — прошедшие дни. |
| [`world/day_cycle.rpy`](../game/world/day_cycle.rpy) | `calendar_sleep_until`, `calendar_sleep_next_day` и внутренний `_calendar_set_datetime`. Смена суток координирует энергию, питание, обучение спутников, уход за отрядом, вылазки и квестовые часы. |
| [`world/locations.rpy`](../game/world/locations.rpy) | `world_state`, `location_database`, `academy_location_available`, `academy_travel_options` — текущая комната, описание, допуск и направления. |
| [`world/academy.rpy`](../game/world/academy.rpy) | label academy_location — вход, сюжетные остановки, звук, `quest_visit`, фон и HUD. Действия справа в `world/location_hud.rpy`, карта и группировка NPC в `world/world_map.rpy`. |
| [`features/academy/academy_schedule.rpy`](../game/features/academy/academy_schedule.rpy) | `academy_current_lesson`, `academy_attendable_slot`, `academy_attend_lesson`, `academy_finish_lesson` — расписание, допуск, урок и зачёт. |
| [`characters/registry.rpy`](../game/characters/registry.rpy) | `character_registry` объединяет описания NPC. Рядом `functions.rpy` содержит `character_data`, `character_sprite`, `character_portrait`. Знакомство — `nyra_meet_character` в player/player.rpy. |
| [`features/relationships/npc_profiles.rpy`](../game/features/relationships/npc_profiles.rpy) | `character_friendship` читает отношение. `character_change_friendship` принимает ID героя, активности и изменение. `character_give_food` — угощение. Расписание в `relationship_schedules.rpy`. |
| [`features/events/alive.rpy`](../game/features/events/alive.rpy) | `alive_available_events` фильтрует события, `alive_roll_event` выбирает встречу. |
| [`features/quests/quest_catalog.rpy`](../game/features/quests/quest_catalog.rpy) | `quest_definitions` — шаблоны заданий. Отдельно `reward_budget.rpy` вычисляет `quest_reward`, `bonus_goals.rpy` обрабатывает дополнительные цели. |
| [`features/quests/quest_logic.rpy`](../game/features/quests/quest_logic.rpy) | `quest_runs` — прохождения. `quest_accept` или `quest_begin_story` → `quest_event` и `quest_visit` → `quest_status` → `quest_claim` для сдачи. Для сценарного закрытия см. `quest_complete_story`. Указатель — `quest_waypoint`. |
| [`features/quests/last_bus.rpy`](../game/features/quests/last_bus.rpy) | `bus_queue` назначает срок, `bus_ready` проверяет завершение паучьей ветки и наступление дня через >=. Сцены `last_bus_5` … `last_bus_14` в `story/last_bus/route.rpy`. |
| [`features/achievements/achievements.rpy`](../game/features/achievements/achievements.rpy) | `achievement_event` и `achievement_evaluate` — события и проверка достижений. |

**Сюжетные ориентиры.** Вступление — `story/day_01/day_01.rpy`, тренировка — `story/day_02/training_dungeon.rpy`, слизень и травы — `story/day_03/beginner_forest_route.rpy`, пауки — `story/day_04/web_contract.rpy`. Для продолжения истории см. [STORY.md](story/STORY.md). Для нового квеста проверь принятие, отложенный старт, повторный визит и сдачу с полной сумкой.

## 7. Сервисы и проверка

| Файл | Что искать |
|---|---|
| [`core/save_load.rpy`](../game/core/save_load.rpy) | label after_load и регистрация callback. До правки сохранений проверь `require_current_game`, `migrate_magic_control`, синхронизацию MP, часы квестов и рынок. Сохраняй порядок init, имена store и точки возврата. |
| [`core/game_music.rpy`](../game/core/game_music.rpy) | `start_game_music` запускает общий плейлист. Списки в `options.rpy`, меню в `screens.rpy`, сюжетный `bus_score` в `core/last_bus_audio.rpy`. Папки battle и boss пока зарезервированы. |
| [`features/dungeons/dungeon_audio.rpy`](../game/features/dungeons/dungeon_audio.rpy) | `dungeon_room_sound` выбирает окружение, `dungeon_ambience` управляет шумами отдельно от музыки. Для локаций см. `core/campus_audio.rpy` и `core/game_sounds.rpy`. |
| [`debug/cheat_menu.rpy`](../game/debug/cheat_menu.rpy) | `academy_cheat_menu` — читы для отладки. Наложение состояний — `debug/combat_effects.rpy`. Не вводить обязательную зависимость релизного кода от debug. |

Переводы — `tl/english/`. Сценарии проверок — `tests/`. Поиск определения и вызывающих мест из корня проекта, например `git grep -n -w inventory_add -- 'game/*.rpy'`. Правила — [AGENTS.md](architecture/AGENTS.md), подробные связи — [MODULE_DEPENDENCIES.md](architecture/MODULE_DEPENDENCIES.md).

## 8. Результаты проверки и границы изменений

- **Объединено.** В трёх ремёслах повторялись резервирование, оплата, вставка и события. Теперь общие операции — `inventory_resource_draft` и `market_buy_resources`. Проверки Ren’Py — `cib_atomic_purchase`, `rpg_market`, `rpg_forge_purchase`.
- **Оставлено отдельно намеренно.** Получение нового предмета, возврат со склада и обмен инструмента на добычу различаются событиями и метаданными. Правила размещения у них общие. Не объединять эти сценарии простым циклом выдач.
- **Риск для следующей проверки.** В `quest_claim` после проверки вместимости квест закрывается до выдачи. Возврат False от `inventory_add` не проверяется. Нужен сценарий с ошибочным экземпляром награды и проверкой сохранности сдаваемых предметов. Потеря в игре не подтверждена.
- **Открытый вопрос.** `SquadCombat.finish` сохраняет HP/MP всех союзников. `guild_forest_combat_smoke` ожидает отсутствие временной Аурелии в `squad_expedition_vitals`. До изменения правил временных спутников согласовать ожидаемое поведение.

При смене владельца, публичного имени или порядка событий обновляй соответствующую строку и проверку в том же коммите. Не добавляй сюда перечни спрайтов, диалоги или журнал коммитов.
