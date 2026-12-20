# План архитектурного рефакторинга UDAA

Статический аудит коммита `9ae6b18` на ветке `main`. План подготовлен для согласования. Все изменения исходников, запуск сборок и создание коммитов относятся к этапу после подтверждения.

## 1. Текущая архитектура

Проверены 137 версионируемых скриптов Ren’Py. Из них 82 игровых скрипта, 32 скрипта локализации и 23 файла smoke-тестов с 84 `testcase`. Инвентаризация охватывает объявления, сценарные переходы, экранные действия, зависимости через общий store, init и миграции. Для интерпретации порядка загрузки использованы исходники и CLI-справка установленного SDK Ren’Py 8.5.3. Отдельно проверены правила сборки и расположение ресурсов.

`game/data` одновременно содержит каталоги, модели состояния, экономику, боевые формулы и генерацию. `game/systems` содержит как доменные операции, так и ATL/постановку. В корне `game` смешаны точки входа Ren’Py, экраны отдельных механик и тесты. `story/day_01` в основном состоит из корректно расположенных сцен. В `story/day_02` вместе с обучением находятся повторяемые контроллеры, общие экраны и совместимость боевых сохранений.

В рабочей копии есть пользовательский `UDAA_progression_ideas.md` и локальные игнорируемые артефакты, включая `game/saves`, `game/cache` и скомпилированные скрипты. Среди проверенных `.rpyc` действующей копии сирот без исходника на момент аудита не обнаружено. `game/saves/.backups` содержит исторические копии скриптов, в том числе локальные эксперименты. Их исключили из инвентаря текущих исходников. В `game/saves` есть 88 локальных `.save`. Версии, состояния и загрузка этих сохранений ещё не проверены. Git-правила игнорируют `.rpyc`, поэтому текущая рабочая копия не задаёт совместимость со всеми ранее собранными версиями.

## 2. Проблемы и границы изменений

| Наблюдение | Архитектурное решение и граница |
| --- | --- |
| `morning.rpy` владеет кухней после обучения, включая состав ингредиентов, списание с откатом при переполнении, подбор рецепта, тайминг и запись прогресса. `KitchenPreparation.finish` вызывает `day_02_cook_breakfast`. | Передать игровой модуль кухни в `features/cooking` с текущими публичными именами и saved globals. Сюжет выдаёт стартовые ингредиенты, задаёт режим обучения и реагирует на итог. Прежний `dormitory_5_cook` остаётся входом/обвязкой обучения. Сохранить одинаковые уведомления, порядок списания и число взаимодействий. |
| `squad_battle.rpy` управляет боем, запущенным и из учебной пещеры, и из стартовой. В `training_dungeon.rpy` лежат `dungeon_combat`, общий вход и старые точки возврата. `combat_save_migration.rpy` содержит глобальный `after_load`. | Объединить боевые точки входа по владельцу, держать текущие legacy label, классы и store. Сюжет подготавливает сцену/урок и обрабатывает итог боя. `after_load` остаётся единственной глобальной точкой, вызовы преобразования живут у боя. |
| `starter_cave.rpy` в story содержит повторяемые вылазки, действия над находками и экран карты обеих пещер. Генерация уже находится в `data/starter_cave.rpy`, где смешана с шаблонами, выдачей добычи, восстановлением и фонами. | Контроллер, экран, общий вид карты, генерацию и каталог собрать в `features/dungeons`. Отделить навигацию/доступность действий от их показа. Оставить локальную геометрию, состав маркеров и визуальные подписи в UI. |
| `academy_cycle.rpy` хранит цены, учёт уроков и вылазок, сделки, характеристики противников, отдых и старый заказ. `academy_shop_sale_offer` живёт в файле UI магазина, `academy_sell_item` вызывает `academy_shop_sale_offer`. Столовая отдельно проверяет баланс, кладёт предмет и списывает золото. | В `features/economy` собрать покупку, продажу, оценку, остатки и цены. Покупка столовой сохраняет свой контракт. В текущей реализации она не эмитит `buy`, в отличие от `academy_buy_item`. Уроки, вылазка, отдых, формулы и совместимость старого заказа распределяются по владельцам. |
| Кузница и кухня независимо моделируют добавление покупок в черновик ресурсных слотов, списывают цену и отправляют одинаковую последовательность `buy` и `obtain`. Инвентарь уже владеет `_inventory_place`. | Переиспользовать текущую примитивную операцию размещения. Общую транзакционную часть выделять только после проверки эквивалентности. Кухня учитывает порции, метаданные, текущую вместимость, отсутствие товара и сверку предложения. Кузница сравнивает единицы, имеет свой ассортимент и допускает свой набор доступных материалов. Сохранить порядок, результат при заполненной сумке и `retain_after_load()`. |
| Пакетная обработка добычи в `training_finish` и `starter_cave_collect_loot` повторяет доставку предметов. Победное начисление уже общее через `dungeon_reward_victory`. Формулы старого одиночного прогноза, обхода и отрядного боя различаются. | Сохранить один текущий путь начисления победы, использовать `dungeon_deliver_item` для одинакового шага доставки. Учебная слизь, ожидающая добыча и обработка поражения сохраняют различия. Формулы и число обращений к RNG остаются прежними. |
| `inventory_screen.rpy` содержит функции, которые потребляют еду/зелья и пишут в игровой store. `forge_screen.rpy` содержит автозаполнение, которое напрямую вызывает `forge_purchase_missing` из игровой логики. `squad_battle_screen.rpy` содержит UI-фильтрацию групп команд и вызовы прогноза. | Инвентарь и кузница владеют составными действиями через текущие функции. UI вызывает их по действию пользователя. Для боевых экранов перенести только правила применимости, если они вычисляются в UI и дублируют механику. `SetScreenVariable`, визуальная сортировка, прогноз без мутаций, геометрия и доступность кнопок на основе запроса к модели остаются в UI. |
| `alive_pick_event` проверяет прогресс конкретных дней. `academy_location` знает о сценах короткого перерыва, звонке, обучении Момо и запуске случайных сцен. `character_friendship` читает флаг знакомства с Аурелией, бой читает её аспект из story. | Существующие условия переходят в сюжетную обвязку, которая передаёт расчёту событий результат проверок. Связанный с боем аспект принадлежит отношениям. Стартовое значение дружбы передаётся из состояния знакомства с тем же значением и моментом проверки. Связь локаций с ID сцен остаётся данными/адаптером, а не доменной логикой сюжетных переходов. |
| `day_01/assets.rpy` предоставляет общий поиск спрайтов, фонов и звука. `day01_add_momo_contact` вызывают отношения, debug и тесты. `day01_register_at_academy` используется как выдача состояния конкретного пролога. | Общие функции ресурсов и добавление контакта вынести по владельцам. Регистрацию и открытие стартовых локаций как событие оставить с прологом, с тем же существующим входом для debug. |
| `data/data` содержит единственный `locations.rpy`. `ui_helpers.rpy` содержит только ASCII-комментарии. У `room_rest` не найден исполняемый вызов поиском прямых обращений. Старые `dungeon_combat_round`, `dungeon_combat_enemy_turn`, `_call_academy_intro` и прочие return labels могут требоваться для загрузки. | Упростить путь локаций. `ui_helpers.rpy` оставить на месте. Сохранить `room_rest` в новом владельце до отдельного подтверждения его статуса. Legacy anchors, defaults и экраны сохраняются независимо от количества прямых ссылок. |

## 3. Владельцы и карта зависимостей

Стрелки текущих зависимостей ниже означают, что вызывающий модуль читает состояние или вызывает операцию другого модуля. В Ren’Py это связи через общий store и именованные сценарные переходы. Импорты Python между перечисленными файлами не требуются.

| Текущая связность | Целевая граница |
| --- | --- |
| Inventory ↔ Equipment ↔ Squad/Player. `inventory_add` вызывает конструирование экипировки, проверка переносимости проверяет надетые вещи, а экипировка читает и изменяет слоты. | Inventory владеет формой стека и операциями слотов. Equipment владеет снаряжением, признаками занятости и его изменением через API inventory. Для операций сумки, требующих сведений о loadout, использовать переданные данные или подключённый запрос. Данные строя/экипировки бойца передаются как вход при расчёте. |
| Inventory → Quests через `quest_event`, Quests → Inventory через чтение, доставку и выдачу. Inventory/Economy ↔ Achievements через изменение золота и `achievement_observe_gold`. Player ↔ Achievements через событие прогресса и чтение статистики. | Отправку существующих игровых событий подключает композиция. Quests и Achievements читают нужные данные через их текущих владельцев. Производители получают подключённые вызовы с прежними аргументами и выполняют их синхронно в прежней точке. Сохранить, в частности, вызов `obtain` внутри успешного добавления и порядок относительно `buy`, уведомлений и начислений. |
| Calendar → Player, Dungeons, Quests, Achievements, которые обращаются к календарю. Quests → Crafting/Cooking/World через прогресс и указатели, а эти механики отправляют события в Quests. | Переход календаря передаёт последующие действия в композицию `world/day_cycle`, в том же порядке. Запросы заданий читают состояние через запросы владельцев, а реакции на события подключаются один раз при init. Для расчёта дат календарь не импортирует игровые механики. |
| Cave → Squad для групп врагов, Squad → Cave для сохранённых групп и данных комнаты. Combat ↔ Dungeons через параметры встречи, визуальные очистки и часть текущих хранилищ. | Генерация/запрос поддержки принадлежит подземелью. Оставить существующее публичное имя `squad_cave_pack` в `cave_packs.rpy` вместе с `squad_generate_cave_packs`. Контроллер пещеры готовит снимок входа, убирает свою постановку либо передаёт её как действие на входе и обрабатывает результат. Боевой цикл не должен читать конкретную комнату или учёт вылазки напрямую. |
| Cooking и Crafting → UI через общие функции форматирования/автозаполнения; Cooking → Crafting через мастерство. Экраны инвентаря, кузницы и кухни используют общий вид слота. | Игровые операции лежат у владельца, текст предмета в Items. `craft_progress.rpy` предоставляет общее состояние мастерства, обе профессии его потребляют. Переиспользуемый слот инвентаря может вызываться UI других модулей, игровые расчёты от экранов не зависят. |
| World ↔ Story через label и условия. Events ↔ Story через доступность конкретных сцен. | Переходы по сценам и точные флаги конкретного дня берёт на себя сюжетная композиция, вызываемая из общего цикла входа. Каталог условий остаётся сюжетным, состояние rolls в Events. Story вызывает публичные операции и задаёт политику запуска. |
| Items на init собирает каталоги Equipment, Cooking, Crafting, а их исполняемая логика читает `item_database`. | Листовые каталоги предоставляют исходные записи на раннем init, `items.rpy` собирает индекс, игровой код читает его после init. Направление проверяется на уровне каталога и логики, поскольку на уровне папок это даёт видимость обратного ребра. |

Целевая схема связей на уровне ролей. Регистрация существующих обратных вызовов касается только указанных циклов. Для этого достаточно Ren’Py `init python`, функций и текущих store-объектов. Составление списка задач, эффектов и событий остаётся в существующих местах до проверки эквивалентности.

```mermaid
flowchart TD
    Story["Сюжет и композиция"] --> World["Мир и цикл дня"]
    Story --> UI["Экраны и HUD"]
    Story --> Save["Глобальное восстановление"]
    Story --> Events["Выбор случайных событий"]
    Story --> Dungeon["Контроллеры вылазок"]
    World --> Clock["Календарь"]
    World --> Academy["Учебные механики"]
    World --> Observers["Задания и достижения"]
    Save --> Combat["Бой и legacy-совместимость"]
    Dungeon --> Combat
    Dungeon --> Loot["Добыча, сундуки и замки"]
    Combat --> Squad["Состав отряда"]
    Combat --> Player["Состояние игрока"]
    Combat --> Relations["Отношения и аспекты NPC"]
    Dungeon --> Player
    Loot --> Inventory["Инвентарь"]
    UI --> Services["Кухня, кузница, экипировка, торговля"]
    Services --> Inventory
    Services --> Items["Общая база предметов"]
    Items --> Catalogs["Исходные каталоги предметов"]
    Services --> CraftProgress["Прогресс ремёсел"]
    Observers --> Inventory
    Observers --> Player
    Observers --> Clock
    Events --> Clock
```

## 4. Совместимость Ren’Py

1. Снять эталон фактически выполненного порядка init, определений и регистраций. В SDK равный приоритет сохраняет порядок загрузки путей. `gui.rpy` использует offset −2, `screens.rpy` −1, большинство игровых файлов 0, `academy_shop.rpy` +5, музыка +10, достижения −1/+1/+20, индекс событий +20, регистрации спрайтов `init 1 python hide`. Особо сверить eager-выражения `item_database` после `nyra_equipment_items`, `expanded_food_items`, `kitchen_scroll_items` и `forge_material_items`; `expedition_shop_buy_stock` после `item_database`; `academy_shop_buy_icon` после `inventory_art`; `quest_definitions` после `academy_order_slime` и `academy_order_gold`; `alive_events_by_location` после каталога и функции. Изображения, вычисляемые через `day01_sprite`, `day01_background` и `dungeon_enemy_placeholder`, проверить в фазе деклараций `image` на +500 для файлов без offset и отдельно от программных регистраций на +1. Индекс `achievement_events` на +1 должен увидеть весь `achievement_catalog`. При необходимости явно упорядочить минимальные группы и проверить результат чистой компиляции.
2. Снять упорядоченный список `config.after_load_callbacks`, `start_callbacks`, overlay и аудиоканалов до и после. Особенно важны календарь и энергия, инвентарь и миграция варенья, три callbacks игрока, пассивы, две миграции стартовой пещеры, энциклопедия, задания, очистка меню/нотификаций, музыка и достижения. Перенос путей меняет порядок внутри нулевого init. Размещение регистраций или явные приоритеты должны воспроизвести прежнюю последовательность. Единственный `label after_load` и текущие `renpy.pop_call()`, `_return`, `pending_command`, `renpy.block_rollback()` остаются на семантически тех же позициях.
3. Сохранять идентификаторы классов в store, включая `SquadCombat`, `LockpickingSession`, `KitchenPreparation`, `KitchenTiming`, `ForgeSession` и используемые Displayable. Сохранить типы revertable-объектов, имена `default`, порядок записи и форму вложенных структур, идентификаторы вещей, комнат, тем, заданий и достижений. Проверить сохранённые `persistent` и размещение сейвов через текущий `config.save_directory`. Сохранить вызовы `renpy.random`, количество и порядок выборок, `retain_after_load`, паузы, checkpoint и положение возвратов.
4. Имя label и стабильный `call ... from ...` сохраняют только часть адресации. В установленном `renpy/script.py` новые имена безымянных узлов зависят от исходного пути. При компиляции SDK восстанавливает имена совпавших узлов из `old-game/<соответствующий путь>.rpyc` и текущего `.rpyc` у нового расположения. До переноса заархивировать актуальные `.rpyc` и, если доступны, `.rpyc` релиза сохранений. Для переноса целого файла посеять эталон по пути назначения в отдельной копии проекта. Сверить назначенные имена, отсутствие дублей и доступность сохранённых инструкций, прежде чем удалять старый активный артефакт.
5. Для деления файла один эталонный `.rpyc`, скопированный в несколько путей, не гарантирует однозначного соответствия: одинаковые узлы могут унаследовать совпадающие имена. Сначала извлекать блоки, которые не меняют сценарный стек. Для блоков с выполняемыми label подготовить отображение старых узлов по непересекающимся участкам и проверить его на реальных сохранениях, включая адреса `dungeon_legacy_action_return`, `dungeon_legacy_target_return` и их `.next`. Проверить сквозное продолжение между соседними label, все именованные `from` и горячие загрузки во время `call screen`. Если соответствие для блока не доказано, сохранить его исполнительный маршрут и прежние узлы до решения, зафиксировать блокировку этапа. Не заменять рабочие return points произвольным jump и не обновлять эталон `old-game` необратимо до проверки.
6. `game/tl/english` и `game/tl/None/common.rpym` сохраняют пути. Для русского используется исходный текст. Сверить `translate english` ID, `old/new`, явные `id`, интерполяцию, `_()`, контекстные маркеры и работу переключения языка в сохраняемом состоянии. Комментарии в переводах с прежними путями допустимы. После перемещения проверить lint на сиротские ID и сравнить покрытие строк. Перегенерацию выполнять только в тестовой копии для сверки.
7. `options.rpy` содержит общие исключения, а текущие smoke-файлы не имеют отдельного правила исключения. При переносе в `game/tests` сохранить текущую видимость и состав сборки до отдельного решения по упаковке тестов. Проверить файлы отчёта сборки и симметрию PC/Android. Снимки существующих smoke-тестов пишутся в `game/saves`; этот путь не привязан к месту самих скриптов. Переезды исходников не требуют перемещения изображений, аудио, GUI или изменения `android.json`.
8. Перед запуском обновлённой сборки удалять из рабочего `game/` только подтверждённые сиротские `.rpyc` старых путей этапа после сохранения эталонов. Скомпилированные копии под `old-game/` остаются эталонами вне активного дерева. После штатной компиляции отдельно проверить сборку из свежей рабочей копии с документированными эталонами.

## 5. Проверки и порядок исполнения

В этой итерации выполнен статический аудит. Ren’Py Lint, smoke, запуск, старые и новые сохранения, rollback, русский/английский и сборки PC/Android ещё не проверялись. SDK и каталог RAPT присутствуют. Работоспособность Android toolchain, наличие подходящей копии релиза и доступность устройства/эмулятора предстоит подтвердить. Сенсорный вариант на Windows покрывает интерфейс, а проверка APK на устройстве остаётся отдельной.

После согласования сохранить рабочие изменения пользователя. Повторить `git status --short --branch`, создать отдельную ветку `refactor/feature-architecture` в изолированной рабочей копии на согласованном HEAD и учесть возможные новые изменения пользователя. Использовать копии сохранений в отдельном профиле через `RENPY_PATH_TO_SAVES`, а для диагностических игр отдельные `basedir`. Эталон Lint и smoke снимать на том же SDK до исходных изменений. Команды PowerShell для копии проекта:

```powershell
& $udaaSdkExe $udaaProject lint
& $udaaSdkExe $udaaProject test --report-detailed --report-skipped
& $udaaSdkExe $udaaProject test combat_redesign_save_smoke --report-detailed
```

| Этап | Работа | Проверки до следующего этапа |
| --- | --- | --- |
| 0. Эталон | Зафиксировать SHA, исходный lint, все 84 smoke, набор UI и снимков, порядок init/callbacks и инвентарь переводов, старые скомпилированные блоки и тестовые копии сохранений. | Сверить полный запуск на PC и доступность эталонов. В протоколе отделить воспроизводимые исходные дефекты от регрессий. Проверить достижимость заранее согласованных точек загрузки. |
| 1. Каталоги и общий слой | Перенести ui/world helpers, исходные каталоги, предметы, состояние игрока/энергию, календарь, базовый инвентарь и экипировку. Изменения разбить по владельцам и снимать соответствие файлов. | Чистый compile и lint, порядок init, русские и английские меню, `creation_tutorial_smoke`, `dialogue_skip_smoke`, оборудование, инвентарь и старые стеки. Проверить цикл дня, профили, сейвы из пролога. |
| 2. Торговля, кухня, крафт | Собрать магазины и столовую, выделить кухню из утра, переместить кузницу, алхимию и модели составных действий. Сохранить возвраты обучения. | Все тесты файлов food trade, forge и cooking/inventory/battle. Вручную пройти вступительный завтрак и свободную кухню, покупки с полной сумкой, неудачу/успех ковки и ремонт. Сохранение/rollback посреди тайминга и при использовании предмета. |
| 3. Бой, отряд, две пещеры, добыча и замки | Перенести боевой цикл, legacy anchors, собрать отряд, контроллеры пещер, карту, генерацию и выпадение. Сначала подтвердить перенос целых файлов с выполняемыми label, затем извлекать участки. | Все тесты combat, squad, cave, dungeon, lockpicking, equipment. Реальные сейвы прежнего одиночного боя при выборе действия и цели, текущий бой до/после команды, обе пещеры, сейв с замком, победа/отступление/поражение, RNG и rollback. |
| 4. Мир, академия, отношения, события, задания, достижения | Собрать сценарные адаптеры, убрать зависимости алгоритмов от дня, перенести энциклопедию и обработчики интеграции. Инструменты debug перенести после их зависимостей. | Весь пролог и второй день, повторное посещение академии, сон, класс, столовая, встречи Момо и Аурелии, расписания, условия случайных событий, старый заказ и сроки заданий. Целевые smoke alive, aurelia, momo, ironclad, quest, achievements и cheat. |
| 5. Приёмка и документация | Перенести все smoke в `game/tests`, проверить обнаружение и состав сборки, создать или обновить `ARCHITECTURE.md`, `PROJECT_TREE.md`, `MODULE_DEPENDENCIES.md`, `REFACTOR_REPORT.md`, `AGENTS.md`. | Полный lint, полный набор smoke, сравнение ID/диалогов, старые и новые сохранения и rollback, ПК и Android в пределах среды. Для Android при доступном toolchain собрать APK и запустить на доступном устройстве/эмуляторе, проверить touch, возврат из меню, загрузку и переключение языка. Отдельно записать непройденные и недоступные проверки. |

Для каждого завершённого модуля сначала проверять обычные входы, diff, сигнатуры/ID, соответствие блоков, порядок init, миграции, локализацию, контрольные сейвы и профильные тесты. Затем проверять отсутствие сирот, снимать lint и создавать отдельный коммит этапа. В чистых переносах использовать `git mv` и проверять определение переименования через `git diff -M`. Извлечения фиксировать отдельно и проверять историю сохранившегося основного файла и перенесённых участков. Нерешённая ошибка текущего этапа блокирует следующий.

Минимальная матрица сейвов включает диалог или меню пролога, обучение Момо и кухню, активный отрядный бой, legacy бой с именованным возвратом, обе пещеры с ожидающей добычей, сундук в lockpicking, кузницу, заказ со сроком и локализованное меню. Для каждого соответствующего состояния проверить продолжение с того же места, новый сейв/повторную загрузку, rollback доступного участка и совпадение состояния/NPC/предметов/награды с эталоном. Если старой версии или конкретного сейва нет, зафиксировать точное ограничение и не заявлять совместимость этой версии по результату свежего сейва.

## 6. Карта скриптов и миграции

Пути в таблицах относительно `game/`. **Перенос** означает перенос целого файла по владельцу, с сохранением объявлений и проверкой порядка init. **Деление** отмечает извлечение блоков, в том числе из файлов, чей исходный путь сохраняется. **Оставить** означает сохранить файл по текущему пути. В последнем столбце перечислены состояние, зависимости и риски, которые определяют порядок и проверку данного файла. Обычный `init python` имеет приоритет 0 без специального offset.

| Текущий путь | Целевой путь | Решение | Ответственность и причина | Состояние, зависимости и проверки |
| --- | --- | --- | --- | --- |
| `academy.rpy` | `world/academy.rpy`<br>`story/day_01/academy_intro.rpy`<br>`story/world_events.rpy` | Деление | Переходы, фон и HUD остаются в контроллере мира, пролог и условия событий дня вызывает сюжетный контроллер. | world_state, выборы/переходы; locations, HUD, story, alive, quests · `init python` |
| `academy_shop.rpy` | `features/economy/shop_screen.rpy`<br>`features/economy/shop.rpy` | Деление | Каталог, цены, оценка и операции магазина переходят в логику; оба экрана используют её. | inventory, items, equipment, shop stock; offset +5 · `init offset = 5`, `init python` |
| `achievement_screen.rpy` | `features/achievements/achievement_screen.rpy` | Перенос | Журнал, карточки, уведомления и формат ранга составляют UI модуля. | achievement state, combat widgets · `init python` |
| `character_creation.rpy` | `features/player/character_creation.rpy` | Перенос | Создание, предварительные параметры и руководство принадлежат игроку; связанные экраны остаются вместе. | player, characters, passives, gui; player до завершения пролога · `init python` |
| `cheat_menu.rpy` | `debug/cheat_menu.rpy` | Перенос | Горячая клавиша, overlay, выдача ресурсов и переходы отладки остаются единым инструментом. | store игровых модулей и сценариев; порядок overlay · `init python` |
| `combat_controls.rpy` | `features/combat/combat_controls.rpy` | Перенос | Общие боевые виджеты, прогноз как текст и справка принадлежат бою. | bestiary, encyclopedia, экран боя, HUD · `init python` |
| `data/academy_cycle.rpy` | `features/academy/academy_cycle.rpy`<br>`features/dungeons/training_run.rpy`<br>`features/dungeons/expedition.rpy`<br>`features/combat/dungeon_combat.rpy`<br>`features/player/player.rpy`<br>`features/economy/shop.rpy`<br>`features/quests/legacy_order.rpy` | Деление | Разнести расписание, тренировочный забег, общий жизненный цикл вылазки, характеристики врагов, отдых и восстановление, торговлю и старый заказ по владельцам. | training_permit/run/daily_progress/waiting_slime, academy_last_lesson_date, room_last_rest_date, academy_slime_order_done; player, inventory, cave, time, quests · `init python` |
| `data/academy_schedule.rpy` | `features/academy/academy_schedule.rpy` | Перенос | Недельный график, окна обеда и завершение предметов остаются вместе. | calendar, lesson state, XP, quests, world unlocks; ID сцен · `init python` |
| `data/alive_events.rpy` | `story/alive_event_catalog.rpy` | Перенос | Реестр конкретных сцен и условий принадлежит сюжету, движок выбора получает входы через сюжетный контроллер. | flags day_01/day_02, NPC/aspect, ironclad; индекс на +20 |
| `data/calendar.rpy` | `core/calendar.rpy`<br>`world/day_cycle.rpy` | Деление | Календарь владеет датой и арифметикой. Смена игрового дня, сон и связанные эффекты оформляются как координация мира без изменения порядка вызовов. | game_calendar, _calendar_migrate_save; energy, dungeon reset, food, quest clock, achievements · `init python` |
| `data/cave_bestiary.rpy` | `features/dungeons/cave_bestiary.rpy`<br>`features/loot/dungeon_rewards.rpy` | Деление | Определения врагов остаются в бестиарии, dungeon_roll_material переносится в выдачу добычи. | таблицы боёв и материалов, RNG; используют бой и энциклопедия · `init python` |
| `data/characters.rpy` | `features/player/characters.rpy`<br>`features/combat/combat_passives.rpy` | Деление | Персонажи, аватары и таланты остаются у игрока, таблица combat_passives лежит рядом с её логикой. | player/squad/creation, пассивы и боевые тесты · `init python` |
| `data/chests.rpy` | `features/loot/chests.rpy` | Перенос | Таблицы профилей сундуков рядом с генерацией и выдачей. | loot profile IDs, key/item IDs, шанс бонуса |
| `data/combat_passives.rpy` | `features/combat/combat_passives.rpy` | Перенос | Боевые пассивы и кража ключей вместе с совместимостью сохранений. | 3 default, combat_migrate_passives, inventory, player, lock/chest context · `init python` |
| `data/data/locations.rpy` | `world/locations.rpy` | Перенос | Убрать повторное data и собрать граф, маршрутизацию и состояние локации. | world_state, academy schedule, calendar, ID сцен/путей · `init python` |
| `data/dungeon_combat.rpy` | `features/combat/dungeon_combat.rpy` | Перенос | Общие боевые константы и расчёты рядом с отрядным боем и прежними точками восстановления. | combat_charging и ресурсы персонажа; init +1 image registration · `init python`, `init 1 python hide` |
| `data/energy.rpy` | `features/player/energy.rpy` | Перенос | Энергия, капсулы и напитки относятся к состоянию игрока. | nyra_energy, _energy_migrate_save, inventory, quests · `init python` |
| `data/equipment.rpy` | `features/equipment/catalog.rpy`<br>`features/equipment/equipment.rpy`<br>`features/loot/dungeon_rewards.rpy` | Деление | Таблицы вещей, оснащение и бросок выпадения имеют разных владельцев. | 5 default, кортежи с серийным ID и прочностью, squad, inventory; каталог нужен items при init · `init python` |
| `data/food_catalog.rpy` | `features/cooking/food_catalog.rpy`<br>`features/cooking/kitchen_logic.rpy` | Деление | Таблицы блюд и свитков остаются каталогом, расчёт бонуса и его текст переходят к логике кухни. | expanded_food_items, kitchen_scroll_items до items; качество еды читают inventory/player · `init python` |
| `data/forge_catalog.rpy` | `features/crafting/forge_catalog.rpy` | Перенос | Материалы, инструменты, тиры, кузница и алхимия образуют один каталог. | forge_material_items до items; цены и ID рецептов |
| `data/inventory.rpy` | `features/inventory/inventory.rpy`<br>`features/economy/wallet.rpy` | Деление | Хранилище, совместимость стеков и операции сумки сохраняются вместе; денежные операции получают владельца экономики и продолжают использовать inventory gold. | inventory и его схема, две миграции, equipment, items, quest hooks · `init python`, `init python` |
| `data/items.rpy` | `features/items/items.rpy` | Перенос | Единая база предметов по-прежнему объединяет определения источников и справочные таблицы. | Вычисление при init словаря из food/equipment/forge; порядок ключей и ID |
| `data/momo_dialogues.rpy` | `story/momo_dialogues.rpy` | Перенос | Реплики и темы Момо относятся к сюжету. | ID тем, быстрый просмотр и EN |
| `data/monster_encyclopedia.rpy` | `features/encyclopedia/monster_encyclopedia.rpy` | Перенос | Справочные данные и операции раскрытия фактов образуют один модуль. | состояние знаний, _encyclopedia_restore_lesson_facts, bestiary/academy · `init python` |
| `data/player.rpy` | `features/player/player.rpy` | Перенос | Прогрессия, HP/MP, таланты, статистика и бонусы игрока остаются в одном файле. | 5 default, 3 load callbacks; equipment, inventory, achievements, contacts · `init python` |
| `data/quests.rpy` | `features/quests/quest_catalog.rpy` | Перенос | Описания заданий и строковые ссылки на сюжетные сцены рядом с обработчиком. | ID, локализация, значения legacy order при init |
| `data/squad.rpy` | `features/squad/squad.rpy`<br>`features/dungeons/cave_packs.rpy`<br>`features/combat/squad_battle_controller.rpy` | Деление | Состав, построение, экипировка и здоровье отряда принадлежат squad; популяция комнат принадлежит подземелью. | squad_members, squad_formation, squad_equipped, squad_expedition_vitals; squad_battle/rewards см. боевой контроллер · `init python` |
| `data/squad_combat.rpy` | `features/combat/squad_combat.rpy` | Перенос | Класс разрешения ходов, эффектов, таймлайна и целей принадлежит combat. | store.SquadCombat, пассивы, игрок, отряд, способность Аурелии, RNG; сигнатуры и схема объекта · `init python` |
| `data/starter_cave.rpy` | `features/dungeons/starter_cave.rpy`<br>`features/dungeons/starter_cave_catalog.rpy`<br>`features/dungeons/starter_cave_view.rpy` | Деление | Развести статические шаблоны, процедурную генерацию/выдачу и выбор фонов. Выбор случайного фона остаётся частью генерации по прежнему порядку RNG. | 3 cave default, lock/profile callbacks, room graph; inventory, loot, combat, squad, calendar · `init python` |
| `dialogue.rpy` | `ui/dialogue.rpy` | Перенос | Диалоговые портреты, панель и быстрые действия используются общим интерфейсом. | eager NPC portrait scan, screens/gui, player · `init python` |
| `equipment_screen.rpy` | `features/equipment/equipment_screen.rpy` | Перенос | Положение слотов, карточки и подбор снаряжения образуют UI модуля. | loadout, inventory widgets, squad; display-only · `init python` |
| `forge_screen.rpy` | `features/crafting/forge_screen.rpy`<br>`features/crafting/forge_logic.rpy` | Деление | Перенести операции выбора работы и автозаполнения в кузницу; Displayable, формы и интерфейс мини-игры оставить вместе. | ForgeCircle, ForgeSession, bench state, retain, economy, inventory · `init python` |
| `gui.rpy` | `gui.rpy` | Оставить | Движковая конфигурация GUI расположена у стандартной точки входа. | offset -2, preferences, window fitting, Android touch variants · init offset = -2, `init python`, `init python`, `init python` | |
| `hud.rpy` | `ui/hud.rpy`<br>`world/location_hud.rpy` | Деление | Общий HUD и полосы ресурсов отделяются от маршрутов, расписания и локальных действий, включая экранные адаптеры сюжета. | hud_collapsed, location and lesson state, Jump actions, quest hints, tutorial gates · `init python` |
| `inventory_screen.rpy` | `features/inventory/inventory_screen.rpy`<br>`features/inventory/item_actions.rpy` | Деление | Операции употребления и составные действия со стеком получают игрового владельца; drag/drop геометрия и UI остаются рядом. | slots, retain, player/cooking/equipment; inventory_art нужен shop до +5 · `init python` |
| `kitchen_screen.rpy` | `features/cooking/kitchen_screen.rpy` | Перенос | Рабочее место и выбор рецепта уже образуют UI кухни. | kitchen state/actions, economy, inventory widgets |
| `kitchen_timing_screen.rpy` | `features/cooking/kitchen_timing_screen.rpy` | Перенос | Отрисовка тайминга кухни остаётся рядом с механикой. | KitchenDial, KitchenTiming, inventory art, touch · `init python` |
| `lockpicking_screen.rpy` | `features/lockpicking/lockpicking_screen.rpy` | Перенос | Экран и перетаскиваемый объект принадлежат мини-игре. | LockpickingDrag, session, audio, inventory widgets · `init python` |
| `monster_encyclopedia_screen.rpy` | `features/encyclopedia/monster_encyclopedia_screen.rpy` | Перенос | Поиск, список, факты и карточка энциклопедии остаются вместе. | состояние раскрытых фактов, каталог, меню |
| `options.rpy` | `options.rpy` | Оставить | Стабильные настройки запуска, сборки и каталога сохранений остаются в корне. | config, game_music_tracks, build, desktop/mobile · `init python` |
| `player_panels.rpy` | `features/player/player_panels.rpy`<br>`ui/player_panel.rpy`<br>`features/relationships/contacts_screen.rpy` | Деление | Переиспользуемая рамка отделяется от сборки листа персонажа; содержимое контактов относится к отношениям. | sheet local state, tabs, inventory/equipment/squad/achievements, npc profiles |
| `quest_board.rpy` | `features/quests/quest_board.rpy` | Перенос | Доска, журнал и HUD-трекер связаны одним UI заданий. | quest_tracker_collapsed, waypoint, labels and items · `init python` |
| `screens.rpy` | `screens.rpy` | Оставить | Стандартные меню, стили, маршрутизация UI, выборы и сохранения уже находятся в общей точке входа. | offset -1, gui, dialog, notifications/music callbacks, PC/touch · init offset = -1, `init python`, `init python`, `init python`, `init python` |
| `script.rpy` | `script.rpy`<br>`core/game_music.rpy` | Деление | start и старый возврат остаются в исходном пути; игровой музыкальный цикл и Continue выделяются. | persistent.last_game_music_start, init +10, save/music/Continue; create_nyra · `init 10 python` |
| `squad_battle_screen.rpy` | `features/combat/squad_battle_screen.rpy` | Перенос | Боевое поле, панель действий и предпросмотр образуют UI combat. | SquadCombat, battle_visuals, controls, stats and target selection · `init python` |
| `squad_screen.rpy` | `features/squad/squad_screen.rpy` | Перенос | Формирование отряда и живучесть вне боя принадлежат squad. | members, formation, contacts, equipment UI |
| `story/alive_events.rpy` | `story/alive_events.rpy` | Оставить | Постановка событий, выборы и сценические эффекты уже правильно расположены. | событийный прогресс, конкретные награды, inventory/forge/relationships |
| `story/aurelia_aspect.rpy` | `story/aurelia_aspect.rpy`<br>`features/relationships/aurelia_state.rpy` | Деление | Разговоры остаются в сюжете; состояние и функция аспекта, которыми пользуется combat, принадлежат персонажу вне сюжетных скриптов. | аспект, календарь, 4 default, совместимость эффекта боя · `init python` |
| `story/day_01/academy_arrival.rpy` | `story/day_01/academy_arrival.rpy` | Оставить | Встреча у академии и путь к директору реализуют сюжет пролога. | scene/call IDs, world_state, choices |
| `story/day_01/academy_director.rpy` | `story/day_01/academy_director.rpy` | Оставить | Кабинет, регистрация и сценический выбор используют API пролога и игры. | scene/call IDs, traits, регистрация/локация |
| `story/day_01/assets.rpy` | `story/day_01/assets.rpy`<br>`ui/scene_assets.rpy` | Деление | Общие day01_play_sound, day01_background и day01_sprite используются всей игрой. Сценические декларации и регистрации пролога остаются в сюжете. | image tags, early definitions, +1 hidden registry, asset lookup · `init python`, `init 1 python hide` |
| `story/day_01/day_01.rpy` | `story/day_01/day_01.rpy`<br>`features/relationships/contacts.rpy` | Деление | Пролог и регистрация во время пролога остаются сюжетными; player_contacts и day01_add_momo_contact используются вне дня и получают владельца отношений. | day_01_completed, контакты; debug, NPC, тесты, сцены · `init python` |
| `story/day_01/dormitory_arrival.rpy` | `story/day_01/dormitory_arrival.rpy` | Оставить | Прибытие и первая встреча с Момо являются сценами. | world_state, calendar, assets, next scene |
| `story/day_01/dormitory_tour.rpy` | `story/day_01/dormitory_tour.rpy` | Оставить | Экскурсия, дружба и выборы используют общие действия и сохраняют сюжет. | contacts, personality, world_state, scene anchors |
| `story/day_01/nyra_room.rpy` | `story/day_01/nyra_room.rpy` | Оставить | Комната, телевидение и сон завершают пролог. | дата, персонаж, выборы и переход дня |
| `story/day_02/academy_activities.rpy` | `story/day_02/academy_activities.rpy`<br>`world/rest_controller.rpy` | Деление | Уроки, вводный разговор и старый заказ остаются в сюжете; повторяемый сон, покрытие перехода времени и экран кровати принадлежат миру. | label fallthrough, named return points, trader intro, calendar, academy |
| `story/day_02/cafeteria.rpy` | `story/day_02/cafeteria.rpy`<br>`features/economy/cafeteria_shop.rpy`<br>`features/academy/cafeteria_screen.rpy` | Деление | Сцены обеда и доступность персонажа остаются в story; каталог и покупка в экономике, экраны столовой у академии. | lunch state, menu price, food gift and inventory; purchase path has its own effects · `init python` |
| `story/day_02/combat_save_migration.rpy` | `core/save_load.rpy`<br>`features/combat/legacy_migration.rpy` | Деление | Единый after_load делегирует преобразование и старые точки возврата модулю combat, сохраняя текущий стек и порядок. | 17 legacy default, _return, pop_call, pending command, rollback block, return anchors + .next · `init python` |
| `story/day_02/momo_morning_guide.rpy` | `story/day_02/momo_morning_guide.rpy` | Оставить | Обучение Момо, его флаги и ошибки остаются сюжетным адаптером к кухне, миру и заданиям. | momo_morning_stage/mistakes, quest and arrival routes · `init python` |
| `story/day_02/morning.rpy` | `story/day_02/morning.rpy`<br>`story/kitchen_entry.rpy`<br>`features/cooking/kitchen_logic.rpy`<br>`features/cooking/kitchen_controller.rpy`<br>`features/cooking/kitchen_ingredients_screen.rpy` | Деление | Оставить завтрак и выдачу его ингредиентов в story. Барьер обучения обрабатывает сюжетный вход, обычная кухня владеет слотами, завершением попытки и интерфейсом. | 4 default, старые breakfast labels/screens, KitchenPreparation/Timing, retain; всплывающий результат и checkpoint order · `init python` |
| `story/day_02/school_day.rpy` | `story/day_02/school_day.rpy`<br>`story/momo_rps.rpy` | Деление | Постановку первого школьного дня оставить на месте; повторяемый матч Момо держать как переиспользуемую сюжетную сцену. | day flags, RNG draws, translation IDs, caller from lounge · `init python` |
| `story/day_02/squad_battle.rpy` | `features/combat/squad_battle_controller.rpy`<br>`story/combat_intro.rpy` | Деление | Перенести боевой цикл и восстановление, вводные реплики вынести в сюжетную постановку с эквивалентными точками возврата. | squad_command_used, squad_battle, pending command, quick_menu, dungeon_combat_taught, battle RNG and checkpoints |
| `story/day_02/starter_cave.rpy` | `features/dungeons/starter_cave_controller.rpy`<br>`features/dungeons/starter_cave_screen.rpy`<br>`features/dungeons/dungeon_map.rpy` | Деление | Повторные вылазки, их UI и общая карта обслуживают обе пещеры; сцены вылазки сохраняют текст и точки продолжения в контроллере. | 6 labels, 7 screens, cave store, named calls, image tags; legacy loads |
| `story/day_02/training_dungeon.rpy` | `story/day_02/training_dungeon.rpy`<br>`features/dungeons/training_run.rpy`<br>`features/dungeons/training_screen.rpy`<br>`features/combat/squad_battle_controller.rpy` | Деление | Вводное объяснение и учебные сцены остаются в story, данные/бизнес-операции лабиринта, UI и универсальный вход боя с legacy anchors уходят к владельцам. | training_navigation_taught, dungeon_combat_taught, 17 labels; карта, изображения, old return targets · `init python` |
| `story/ironclad.rpy` | `story/ironclad.rpy`<br>`features/crafting/forge_controller.rpy`<br>`features/equipment/equipment.rpy` | Деление | Разговоры, армрестлинг и сценарные условия остаются у NPC. Рабочие циклы кузницы/алхимии и выбор пригодного к ремонту предмета получают владельцев. | контакты, отношения, forge recipe/service, worn equipment; legacy return · `init python` |
| `story/momo_free_roam.rpy` | `story/momo_free_roam.rpy`<br>`features/relationships/contacts.rpy`<br>`features/relationships/relationship_schedules.rpy`<br>`features/relationships/npc_profiles_screen.rpy` | Деление | Визиты, разговоры, темы и игра с мисками остаются сценами. Расписание, доступность и обёртки дружбы используются отношениями. | player_contacts, npc_action_dates, calendar, RPS, scenes · `init python` |
| `story/npc_profiles.rpy` | `features/relationships/npc_profiles.rpy`<br>`features/relationships/npc_profiles_screen.rpy`<br>`story/npc_food_gifts.rpy` | Деление | Справочник, дружба, расписание и экран профиля относятся к relationships, постановка подарка и реплики остаются в story. | npc_action_dates, previous state fallback, inventory, gift IDs; читается squad/HUD · `init python` |
| `systems/achievements.rpy` | `features/achievements/achievements.rpy` | Перенос | Условия, ранги, учёт прогресса и миграция составляют одну механику. | 4 default, init -1/+1/+20, achievement_restore, producer stats · `init -1 python`, `init 1 python`, `init 20 python` |
| `systems/alive.rpy` | `features/events/alive.rpy`<br>`story/alive_event_catalog.rpy` | Деление | Cooldown, шанс, выбор и сохранённые ID принадлежат events; проверка прогресса дней и конкретный реестр передаются посредством сюжетной обвязки. | 5 default, renpy.random, define +20, NPC schedules, scene gates · `init python` |
| `systems/battle_visuals.rpy` | `features/combat/battle_visuals.rpy` | Перенос | Анимации и применение визуального результата принадлежат combat. | visual state, timing, controller and field screen · `init python` |
| `systems/chest_loot.rpy` | `features/loot/chest_loot.rpy` | Перенос | Выпадение и изъятие содержимого рядом с таблицами сундуков. | inventory, items, lock rarity, equipment/food drops; RNG · `init python` |
| `systems/forge_logic.rpy` | `features/crafting/forge_logic.rpy`<br>`features/crafting/craft_progress.rpy`<br>`features/items/item_text.rpy`<br>`features/loot/dungeon_rewards.rpy`<br>`features/relationships/npc_profiles.rpy` | Деление | Общая для кузницы и кухни прогрессия крафта отделяется от кузницы. Форматирование предметов, бросок материалов и начальное отношение Айронклада уходят к своим владельцам. | 6 default, ForgeSession, названия предметов, экономика, задания, достижения, порядок обратных вызовов · `init python` |
| `systems/kitchen_logic.rpy` | `features/cooking/kitchen_logic.rpy` | Перенос | Рецепты, покупка, KitchenPreparation и тайминг принадлежат кухне. | 3 default, RevertableObject, inventory, quest and craft hooks, RNG · `init python` |
| `systems/lockpicking_config.rpy` | `features/lockpicking/lockpicking_config.rpy` | Перенос | Конфигурация замка, звука и геометрии остаётся единым блоком. | rarity/tuning and asset paths needed by minigame and loot |
| `systems/lockpicking_logic.rpy` | `features/lockpicking/lockpicking_logic.rpy` | Перенос | Сессия, инструменты, открытие и звук составляют одну механику. | LockpickingSession, RNG, callbacks, chest/lock IDs, retain · `init python` |
| `systems/lockpicking_transforms.rpy` | `features/lockpicking/lockpicking_transforms.rpy` | Перенос | Движение и ATL остаются рядом с мини-игрой. | math helpers, config and session · `init python` |
| `systems/personality.rpy` | `features/player/personality.rpy` | Перенос | История выборов и характеристики личности относятся к игроку. | player_personality, player_choice_history; сюжет сохраняет вызовы · `init python` | |
| `systems/quest_logic.rpy` | `features/quests/quest_logic.rpy` | Перенос | Состояние, статус, события, выдача и восстановление принадлежат quests. | 5 default, quest_restore, inventory, clock, location/scene IDs · `init python` |
| `systems/sprite_animations.rpy` | `ui/sprite_animations.rpy` | Перенос | Переиспользуемые ATL-анимации и выходы спрайтов относятся к общей постановке. | transforms, show/hide tags and scene assets · `init python` |
| `travel_ui.rpy` | `world/travel_ui.rpy` | Перенос | Кнопки перехода используются картой и контроллерами перемещения. | assets, styles, screen IDs, touch |
| `ui_helpers.rpy` | `ui_helpers.rpy` | Оставить | Пустой по содержимому шаблон ASCII-комментариев. Удаление лишнего файла вынести за рамки миграции. | отсутствуют исполняемые объявления |
| `world_map.rpy` | `world/world_map.rpy` | Перенос | Интерфейс мировой карты относится к миру. | location_database, world_state, quests, menus, touch |

### Smoke-тесты

Все 23 файла переносятся целиком. Сохраняются `testcase`, setup label, данные/экраны, на которые они ссылаются, идентификаторы из `click id` и `assert id`, а также временный store/test session. Проверить как автоматическое обнаружение всего набора, так и запуск каждого указанного ID. Сценарии используют штатный init Ren’Py и состояния проверяемых механик.

| Текущий путь → целевой путь | Сценарии и зависимости |
| --- | --- |
| `zz_alive_smoke.rpy` → `tests/zz_alive_smoke.rpy` | `alive_dispute_smoke`, `alive_ore_smoke`, `alive_snack_smoke` |
| `zz_aurelia_aspect_smoke.rpy` → `tests/zz_aurelia_aspect_smoke.rpy` | `aurelia_alive_smoke`, `aurelia_aspect_combat_smoke`, `aurelia_aspect_smoke` |
| `zz_cave_depth_smoke.rpy` → `tests/zz_cave_depth_smoke.rpy` | `cave_aggression_smoke`, `cave_depth_smoke`, `cave_effect_smoke`, `cave_two_bosses_smoke` |
| `zz_cheat_items_smoke.rpy` → `tests/zz_cheat_items_smoke.rpy` | `cheat_items_smoke` |
| `zz_combat_achievements_smoke.rpy` → `tests/zz_combat_achievements_smoke.rpy` | `cpa_achievement_migration`, `cpa_achievements_journal`, `cpa_achievements_rollback`, `cpa_asset_paths`, `cpa_combat_input`, `cpa_visual_results` |
| `zz_combat_action_budget_smoke.rpy` → `tests/zz_combat_action_budget_smoke.rpy` | `combat_action_budget_equipment`, `combat_action_budget_ui` |
| `zz_combat_controls_smoke.rpy` → `tests/zz_combat_controls_smoke.rpy` | `combat_controls_desktop`, `combat_controls_touch`, `combat_enemy_inspection`, `combat_redesign_save_smoke`, `ui13_rollback_smoke` |
| `zz_combat_passives_smoke.rpy` → `tests/zz_combat_passives_smoke.rpy` | `combat_passives_smoke` |
| `zz_cooking_inventory_battle_smoke.rpy` → `tests/zz_cooking_inventory_battle_smoke.rpy` | `cib_atomic_purchase`, `cib_battle_background`, `cib_inventory`, `cib_inventory_migration`, `cib_kitchen_progress`, `cib_recipe_experiment`, `cib_rollback`, `cib_window_aspects` |
| `zz_creation_tutorial_smoke.rpy` → `tests/zz_creation_tutorial_smoke.rpy` | `creation_tutorial_smoke` |
| `zz_dialogue_skip_smoke.rpy` → `tests/zz_dialogue_skip_smoke.rpy` | `dialogue_skip_smoke`, `redesign_choice_modes_smoke` |
| `zz_dungeon_reveal_smoke.rpy` → `tests/zz_dungeon_reveal_smoke.rpy` | `dungeon_reveal_smoke` |
| `zz_dungeon_talents_smoke.rpy` → `tests/zz_dungeon_talents_smoke.rpy` | `dungeon_mimic_smoke`, `dungeon_quick_dash_smoke`, `dungeon_talent_combat`, `dungeon_talent_creation`, `dungeon_talents_world`, `training_invisibility_smoke` |
| `zz_equipment_smoke.rpy` → `tests/zz_equipment_smoke.rpy` | `equipment_defeat_smoke`, `equipment_shop_smoke`, `equipment_smoke`, `equipment_speed_smoke`, `hard_enemy_magic_smoke` |
| `zz_food_trade_smoke.rpy` → `tests/zz_food_trade_smoke.rpy` | `cooking_and_trade_smoke`, `equipment_drop_ranks_smoke`, `food_tutorial_portions_smoke`, `kitchen_scroll_quality_smoke` |
| `zz_forge_smoke.rpy` → `tests/zz_forge_smoke.rpy` | `forge_purchase_smoke`, `forge_quality_smoke`, `forge_rules_smoke`, `forge_workshop_smoke` |
| `zz_ironclad_character_smoke.rpy` → `tests/zz_ironclad_character_smoke.rpy` | `ironclad_character_smoke`, `ironclad_forgebreaker_smoke` |
| `zz_lockpicking_smoke.rpy` → `tests/zz_lockpicking_smoke.rpy` | `boss_key_drop_smoke`, `chest_loot_full_bag`, `lockpicking_key_smoke`, `lockpicking_rules_smoke`, `lockpicking_save_smoke` |
| `zz_momo_morning_smoke.rpy` → `tests/zz_momo_morning_smoke.rpy` | `momo_morning_guide_smoke` |
| `zz_momo_rps_smoke.rpy` → `tests/zz_momo_rps_smoke.rpy` | `cafeteria_aurelia_profile_smoke`, `contact_profile_smoke`, `dormitory_guests_smoke`, `momo_monday_kitchen_smoke`, `momo_rps_smoke` |
| `zz_quest_system_smoke.rpy` → `tests/zz_quest_system_smoke.rpy` | `quest_board_smoke`, `quest_copper_source_smoke`, `quest_inventory_period_smoke`, `quest_legacy_order_smoke`, `quest_reward_types_smoke`, `quest_rollback_smoke`, `quest_save_deadline_smoke` |
| `zz_squad_smoke.rpy` → `tests/zz_squad_smoke.rpy` | `squad_cave_group_smoke`, `squad_management_battle_smoke`, `squad_timeline_smoke`, `ui13_compositions_smoke`, `ui13_downed_ally_smoke` |
| `zz_starter_cave_random_smoke.rpy` → `tests/zz_starter_cave_random_smoke.rpy` | `daily_food_smoke`, `starter_cave_random_smoke`, `starter_cave_trap_ore_smoke` |

### Локализация

Все 32 скрипта остаются по текущим путям. Английские блоки зависят от ID реплик и исходных строк, общий `.rpym` обслуживает базовый язык Ren’Py. Изменение порядка исходных блоков проверяется сравнением с эталоном.

| Текущий и будущий путь | Покрытие |
| --- | --- |
| `tl/None/common.rpym` | Строки движка для языка по умолчанию |
| `tl/english/academy_day.rpy` | Расписание, интерфейс и учебные действия |
| `tl/english/alive_events.rpy` | Случайные события и общие надписи |
| `tl/english/aurelia_aspect.rpy` | Реплики и аспекты Аурелии |
| `tl/english/calendar.rpy` | Названия времени суток |
| `tl/english/cave_bestiary.rpy` | Бестиарий и факты |
| `tl/english/cheat_menu.rpy` | Инструменты разработчика |
| `tl/english/combat_achievements.rpy` | Бой, эффекты и достижения |
| `tl/english/combat_passives.rpy` | Пассивы и их эффекты |
| `tl/english/combat_redesign.rpy` | Обновлённый UI боя и подсказки |
| `tl/english/common.rpy` | Общие строки Ren’Py и интерфейса |
| `tl/english/cooking_inventory_battle.rpy` | Кухня, сумка и связанные боевые строки |
| `tl/english/equipment.rpy` | Снаряжение, статы и связанные сделки |
| `tl/english/food_trade.rpy` | Еда, кухня и торговля |
| `tl/english/inventory.rpy` | Сумка, стек и действия |
| `tl/english/ironclad.rpy` | Айронклад и кузница |
| `tl/english/lockpicking.rpy` | Замки и действия мини-игры |
| `tl/english/momo_dialogues.rpy` | Темы и реплики Момо |
| `tl/english/momo_free_roam.rpy` | Визиты к Момо и Аурелии |
| `tl/english/npc_profiles.rpy` | Профили и отношения |
| `tl/english/options.rpy` | Отображаемое имя и сведения об игре |
| `tl/english/profile_and_tools.rpy` | Профиль и инструменты |
| `tl/english/quests.rpy` | Задания и журнал |
| `tl/english/screens.rpy` | Общие экраны и меню |
| `tl/english/script.rpy` | Текст главного сценария и общие строки |
| `tl/english/starter_cave.rpy` | Данные и UI стартовой пещеры |
| `tl/english/story/day_02/academy_activities.rpy` | Сценические блоки учебных действий |
| `tl/english/story/day_02/cafeteria.rpy` | Сценические блоки столовой |
| `tl/english/story/day_02/school_day.rpy` | Сценические блоки школьного дня |
| `tl/english/story/day_02/starter_cave.rpy` | Сценические блоки стартовой пещеры |
| `tl/english/story/day_02/training_dungeon.rpy` | Сценические блоки учебной пещеры |
| `tl/english/world_map.rpy` | Мировая карта |

## 7. Предлагаемое дерево

Включены все версионируемые пути проекта, предлагаемые источники и документация, а также пользовательский локальный файл заметок. Деревья неизменяемых ресурсов раскрываются ниже. Локальные сборки, кэш, сохранения и служебное содержимое `.git` вне исходного дерева.

```text
.
├── .vs/
│   └── slnx.sqlite
├── .vscode/
│   └── settings.json
├── docs/
│   ├── ui-redesign/
│   │   ├── comparison.jpg
│   │   ├── forecast.jpg
│   │   ├── touch-en-1280x720.jpg
│   │   ├── touch-en-1600x720.jpg
│   │   └── unified-combat.jpg
│   ├── TODO_ASSETS.md
│   ├── UDAA_Cooking_Inventory_Battle_Update.md
│   ├── udaa_daily_routine.md
│   ├── UDAA_Quest_System_Update.md
│   ├── UDAA_UI_UX_Redesign_Spec.md
│   └── UDAA_UI_UX_Redesign_Spec.pdf
├── game/
│   ├── core/
│   │   ├── calendar.rpy
│   │   ├── game_music.rpy
│   │   └── save_load.rpy
│   ├── debug/
│   │   └── cheat_menu.rpy
│   ├── features/
│   │   ├── academy/
│   │   │   ├── academy_cycle.rpy
│   │   │   ├── academy_schedule.rpy
│   │   │   └── cafeteria_screen.rpy
│   │   ├── achievements/
│   │   │   ├── achievement_screen.rpy
│   │   │   └── achievements.rpy
│   │   ├── combat/
│   │   │   ├── battle_visuals.rpy
│   │   │   ├── combat_controls.rpy
│   │   │   ├── combat_passives.rpy
│   │   │   ├── dungeon_combat.rpy
│   │   │   ├── legacy_migration.rpy
│   │   │   ├── squad_battle_controller.rpy
│   │   │   ├── squad_battle_screen.rpy
│   │   │   └── squad_combat.rpy
│   │   ├── cooking/
│   │   │   ├── food_catalog.rpy
│   │   │   ├── kitchen_controller.rpy
│   │   │   ├── kitchen_ingredients_screen.rpy
│   │   │   ├── kitchen_logic.rpy
│   │   │   ├── kitchen_screen.rpy
│   │   │   └── kitchen_timing_screen.rpy
│   │   ├── crafting/
│   │   │   ├── craft_progress.rpy
│   │   │   ├── forge_catalog.rpy
│   │   │   ├── forge_controller.rpy
│   │   │   ├── forge_logic.rpy
│   │   │   └── forge_screen.rpy
│   │   ├── dungeons/
│   │   │   ├── cave_bestiary.rpy
│   │   │   ├── cave_packs.rpy
│   │   │   ├── dungeon_map.rpy
│   │   │   ├── expedition.rpy
│   │   │   ├── starter_cave_catalog.rpy
│   │   │   ├── starter_cave_controller.rpy
│   │   │   ├── starter_cave_screen.rpy
│   │   │   ├── starter_cave_view.rpy
│   │   │   ├── starter_cave.rpy
│   │   │   ├── training_run.rpy
│   │   │   └── training_screen.rpy
│   │   ├── economy/
│   │   │   ├── cafeteria_shop.rpy
│   │   │   ├── shop_screen.rpy
│   │   │   ├── shop.rpy
│   │   │   └── wallet.rpy
│   │   ├── encyclopedia/
│   │   │   ├── monster_encyclopedia_screen.rpy
│   │   │   └── monster_encyclopedia.rpy
│   │   ├── equipment/
│   │   │   ├── catalog.rpy
│   │   │   ├── equipment_screen.rpy
│   │   │   └── equipment.rpy
│   │   ├── events/
│   │   │   └── alive.rpy
│   │   ├── inventory/
│   │   │   ├── inventory_screen.rpy
│   │   │   ├── inventory.rpy
│   │   │   └── item_actions.rpy
│   │   ├── items/
│   │   │   ├── item_text.rpy
│   │   │   └── items.rpy
│   │   ├── lockpicking/
│   │   │   ├── lockpicking_config.rpy
│   │   │   ├── lockpicking_logic.rpy
│   │   │   ├── lockpicking_screen.rpy
│   │   │   └── lockpicking_transforms.rpy
│   │   ├── loot/
│   │   │   ├── chest_loot.rpy
│   │   │   ├── chests.rpy
│   │   │   └── dungeon_rewards.rpy
│   │   ├── player/
│   │   │   ├── character_creation.rpy
│   │   │   ├── characters.rpy
│   │   │   ├── energy.rpy
│   │   │   ├── personality.rpy
│   │   │   ├── player_panels.rpy
│   │   │   └── player.rpy
│   │   ├── quests/
│   │   │   ├── legacy_order.rpy
│   │   │   ├── quest_board.rpy
│   │   │   ├── quest_catalog.rpy
│   │   │   └── quest_logic.rpy
│   │   ├── relationships/
│   │   │   ├── aurelia_state.rpy
│   │   │   ├── contacts_screen.rpy
│   │   │   ├── contacts.rpy
│   │   │   ├── npc_profiles_screen.rpy
│   │   │   ├── npc_profiles.rpy
│   │   │   └── relationship_schedules.rpy
│   │   └── squad/
│   │       ├── squad_screen.rpy
│   │       └── squad.rpy
│   ├── libs/
│   │   └── libs.txt
│   ├── story/
│   │   ├── day_01/
│   │   │   ├── academy_arrival.rpy
│   │   │   ├── academy_director.rpy
│   │   │   ├── academy_intro.rpy
│   │   │   ├── assets.rpy
│   │   │   ├── day_01.rpy
│   │   │   ├── dormitory_arrival.rpy
│   │   │   ├── dormitory_tour.rpy
│   │   │   └── nyra_room.rpy
│   │   ├── day_02/
│   │   │   ├── academy_activities.rpy
│   │   │   ├── cafeteria.rpy
│   │   │   ├── momo_morning_guide.rpy
│   │   │   ├── morning.rpy
│   │   │   ├── school_day.rpy
│   │   │   └── training_dungeon.rpy
│   │   ├── alive_event_catalog.rpy
│   │   ├── alive_events.rpy
│   │   ├── aurelia_aspect.rpy
│   │   ├── combat_intro.rpy
│   │   ├── ironclad.rpy
│   │   ├── kitchen_entry.rpy
│   │   ├── momo_dialogues.rpy
│   │   ├── momo_free_roam.rpy
│   │   ├── momo_rps.rpy
│   │   ├── npc_food_gifts.rpy
│   │   └── world_events.rpy
│   ├── tests/
│   │   ├── zz_alive_smoke.rpy
│   │   ├── zz_aurelia_aspect_smoke.rpy
│   │   ├── zz_cave_depth_smoke.rpy
│   │   ├── zz_cheat_items_smoke.rpy
│   │   ├── zz_combat_achievements_smoke.rpy
│   │   ├── zz_combat_action_budget_smoke.rpy
│   │   ├── zz_combat_controls_smoke.rpy
│   │   ├── zz_combat_passives_smoke.rpy
│   │   ├── zz_cooking_inventory_battle_smoke.rpy
│   │   ├── zz_creation_tutorial_smoke.rpy
│   │   ├── zz_dialogue_skip_smoke.rpy
│   │   ├── zz_dungeon_reveal_smoke.rpy
│   │   ├── zz_dungeon_talents_smoke.rpy
│   │   ├── zz_equipment_smoke.rpy
│   │   ├── zz_food_trade_smoke.rpy
│   │   ├── zz_forge_smoke.rpy
│   │   ├── zz_ironclad_character_smoke.rpy
│   │   ├── zz_lockpicking_smoke.rpy
│   │   ├── zz_momo_morning_smoke.rpy
│   │   ├── zz_momo_rps_smoke.rpy
│   │   ├── zz_quest_system_smoke.rpy
│   │   ├── zz_squad_smoke.rpy
│   │   └── zz_starter_cave_random_smoke.rpy
│   ├── tl/
│   │   ├── english/
│   │   │   ├── story/
│   │   │   │   └── day_02/
│   │   │   │       ├── academy_activities.rpy
│   │   │   │       ├── cafeteria.rpy
│   │   │   │       ├── school_day.rpy
│   │   │   │       ├── starter_cave.rpy
│   │   │   │       └── training_dungeon.rpy
│   │   │   ├── academy_day.rpy
│   │   │   ├── alive_events.rpy
│   │   │   ├── aurelia_aspect.rpy
│   │   │   ├── calendar.rpy
│   │   │   ├── cave_bestiary.rpy
│   │   │   ├── cheat_menu.rpy
│   │   │   ├── combat_achievements.rpy
│   │   │   ├── combat_passives.rpy
│   │   │   ├── combat_redesign.rpy
│   │   │   ├── common.rpy
│   │   │   ├── cooking_inventory_battle.rpy
│   │   │   ├── equipment.rpy
│   │   │   ├── food_trade.rpy
│   │   │   ├── inventory.rpy
│   │   │   ├── ironclad.rpy
│   │   │   ├── lockpicking.rpy
│   │   │   ├── momo_dialogues.rpy
│   │   │   ├── momo_free_roam.rpy
│   │   │   ├── npc_profiles.rpy
│   │   │   ├── options.rpy
│   │   │   ├── profile_and_tools.rpy
│   │   │   ├── quests.rpy
│   │   │   ├── screens.rpy
│   │   │   ├── script.rpy
│   │   │   ├── starter_cave.rpy
│   │   │   └── world_map.rpy
│   │   └── None/
│   │       └── common.rpym
│   ├── ui/
│   │   ├── dialogue.rpy
│   │   ├── hud.rpy
│   │   ├── player_panel.rpy
│   │   ├── scene_assets.rpy
│   │   └── sprite_animations.rpy
│   ├── world/
│   │   ├── academy.rpy
│   │   ├── day_cycle.rpy
│   │   ├── location_hud.rpy
│   │   ├── locations.rpy
│   │   ├── rest_controller.rpy
│   │   ├── travel_ui.rpy
│   │   └── world_map.rpy
│   ├── audio/ [см. ниже]
│   ├── gui/ [см. ниже]
│   ├── gui.rpy
│   ├── images/ [см. ниже]
│   ├── options.rpy
│   ├── screens.rpy
│   ├── script.rpy
│   └── ui_helpers.rpy
├── .gitignore
├── AGENTS.md
├── android-icon_background.png
├── android-icon_foreground.png
├── android.json
├── android.keystore
├── ARCHITECTURE_REFACTOR_PLAN.md
├── ARCHITECTURE.md
├── bundle.keystore
├── MISSING_ASSETS.md
├── MODULE_DEPENDENCIES.md
├── PROJECT_TREE.md
├── REFACTOR_REPORT.md
├── UDAA_Combat_Polish_Assets_Achievements_Update.md
└── UDAA_progression_ideas.md
```

<details>
<summary>Полное дерево ресурсов game/audio, game/gui и game/images</summary>

```text
.
└── game/
    ├── audio/
    │   └── music/
    │       ├── game/
    │       │   ├── game_track_01.ogg
    │       │   ├── game_track_02.ogg
    │       │   └── game_track_03.ogg
    │       └── main_menu/
    │           ├── menu_track_01.ogg
    │           ├── menu_track_02.ogg
    │           └── menu_track_03.ogg
    ├── gui/
    │   ├── bar/
    │   │   ├── bottom.png
    │   │   ├── left.png
    │   │   ├── right.png
    │   │   └── top.png
    │   ├── button/
    │   │   ├── check_foreground.png
    │   │   ├── check_selected_foreground.png
    │   │   ├── choice_hover_background.png
    │   │   ├── choice_idle_background.png
    │   │   ├── hover_background.png
    │   │   ├── idle_background.png
    │   │   ├── quick_hover_background.png
    │   │   ├── quick_idle_background.png
    │   │   ├── radio_foreground.png
    │   │   ├── radio_selected_foreground.png
    │   │   ├── slot_hover_background.png
    │   │   └── slot_idle_background.png
    │   ├── character_creation/
    │   │   └── backgrounds/
    │   │       └── character_creation_bg.webp
    │   ├── confirm/
    │   │   ├── button_hover.png
    │   │   ├── button_idle.png
    │   │   └── confirm_panel.png
    │   ├── file_slots/
    │   │   ├── empty_slot_hover.png
    │   │   ├── empty_slot_idle.png
    │   │   ├── empty_slot_phone_hover.png
    │   │   ├── empty_slot_phone_idle.png
    │   │   ├── page_button_hover.png
    │   │   ├── page_button_idle.png
    │   │   ├── page_button_insensitive.png
    │   │   └── page_button_select.png
    │   ├── game_menu/
    │   │   ├── background.png
    │   │   ├── menu_title_frame.png
    │   │   ├── nav_button_hover.png
    │   │   ├── nav_button_idle.png
    │   │   ├── nav_return_button_hover.png
    │   │   └── nav_return_button_idle.png
    │   ├── main_menu/
    │   │   ├── about_hover.png
    │   │   ├── about_idle.png
    │   │   ├── background.png
    │   │   ├── continue_hover.png
    │   │   ├── continue_idle.png
    │   │   ├── continue_insensitive.png
    │   │   ├── exit_hover.png
    │   │   ├── exit_idle.png
    │   │   ├── help_hover.png
    │   │   ├── help_idle.png
    │   │   ├── load_hover.png
    │   │   ├── load_idle.png
    │   │   ├── logo.png
    │   │   ├── new_game_hover.png
    │   │   ├── new_game_idle.png
    │   │   ├── settings_hover.png
    │   │   └── settings_idle.png
    │   ├── music_player/
    │   │   ├── next.png
    │   │   ├── page_button_hover.png
    │   │   ├── page_button_idle.png
    │   │   ├── page_button_insensitive.png
    │   │   ├── pause.png
    │   │   ├── play.png
    │   │   └── previous.png
    │   ├── overlay/
    │   │   ├── confirm.png
    │   │   ├── game_menu.png
    │   │   └── main_menu.png
    │   ├── phone/
    │   │   ├── bar/
    │   │   │   ├── bottom.png
    │   │   │   ├── left.png
    │   │   │   ├── right.png
    │   │   │   └── top.png
    │   │   ├── button/
    │   │   │   ├── check_foreground.png
    │   │   │   ├── check_selected_foreground.png
    │   │   │   ├── choice_hover_background.png
    │   │   │   ├── choice_idle_background.png
    │   │   │   ├── hover_background.png
    │   │   │   ├── idle_background.png
    │   │   │   ├── radio_foreground.png
    │   │   │   ├── radio_selected_foreground.png
    │   │   │   ├── slot_hover_background.png
    │   │   │   └── slot_idle_background.png
    │   │   ├── overlay/
    │   │   │   ├── game_menu.png
    │   │   │   └── main_menu.png
    │   │   ├── scrollbar/
    │   │   │   ├── horizontal_hover_bar.png
    │   │   │   ├── horizontal_hover_thumb.png
    │   │   │   ├── horizontal_idle_bar.png
    │   │   │   ├── horizontal_idle_thumb.png
    │   │   │   ├── vertical_hover_bar.png
    │   │   │   ├── vertical_hover_thumb.png
    │   │   │   ├── vertical_idle_bar.png
    │   │   │   └── vertical_idle_thumb.png
    │   │   ├── slider/
    │   │   │   ├── horizontal_hover_bar.png
    │   │   │   ├── horizontal_hover_thumb.png
    │   │   │   ├── horizontal_idle_bar.png
    │   │   │   ├── horizontal_idle_thumb.png
    │   │   │   ├── vertical_hover_bar.png
    │   │   │   ├── vertical_hover_thumb.png
    │   │   │   ├── vertical_idle_bar.png
    │   │   │   └── vertical_idle_thumb.png
    │   │   ├── nvl.png
    │   │   └── textbox.png
    │   ├── preferences/
    │   │   ├── checkbox_idle.png
    │   │   ├── checkbox_selected.png
    │   │   ├── radio_idle.png
    │   │   ├── radio_selected.png
    │   │   ├── slider_fill.png
    │   │   ├── slider_thumb.png
    │   │   └── slider_track.png
    │   ├── scrollbar/
    │   │   ├── horizontal_hover_bar.png
    │   │   ├── horizontal_hover_thumb.png
    │   │   ├── horizontal_idle_bar.png
    │   │   ├── horizontal_idle_thumb.png
    │   │   ├── vertical_hover_bar.png
    │   │   ├── vertical_hover_thumb.png
    │   │   ├── vertical_idle_bar.png
    │   │   └── vertical_idle_thumb.png
    │   ├── slider/
    │   │   ├── horizontal_hover_bar.png
    │   │   ├── horizontal_hover_thumb.png
    │   │   ├── horizontal_idle_bar.png
    │   │   ├── horizontal_idle_thumb.png
    │   │   ├── vertical_hover_bar.png
    │   │   ├── vertical_hover_thumb.png
    │   │   ├── vertical_idle_bar.png
    │   │   └── vertical_idle_thumb.png
    │   ├── bubble.png
    │   ├── frame.png
    │   ├── game_menu.png
    │   ├── namebox.png
    │   ├── notify.png
    │   ├── nvl.png
    │   ├── skip.png
    │   ├── textbox.png
    │   ├── thoughtbubble.png
    │   └── window_icon.png
    └── images/
        ├── characters/
        │   ├── aurelia/
        │   │   └── sprites/
        │   │       ├── aurelia_neutral.png
        │   │       └── aurelia_seated.png
        │   ├── cave_bat/
        │   │   └── sprites/
        │   │       ├── cave_bat_neutral.png
        │   │       ├── cave_bat_wings_down.png
        │   │       └── cave_bat_wings_up.png
        │   ├── cave_beetle/
        │   │   └── sprites/
        │   │       └── cave_beetle_neutral.png
        │   ├── director/
        │   │   └── sprites/
        │   │       └── director_neutral.png
        │   ├── instructor/
        │   │   └── sprites/
        │   │       └── instructor_neutral.png
        │   ├── merchant/
        │   │   └── sprites/
        │   │       └── merchant_neutral.png
        │   ├── momo/
        │   │   ├── avatars/
        │   │   │   └── momo.png
        │   │   └── sprites/
        │   │       ├── combat/
        │   │       │   └── momo_combat.png
        │   │       ├── momo_affectionate.png
        │   │       ├── momo_awkward.png
        │   │       ├── momo_celebrating.png
        │   │       ├── momo_confident.png
        │   │       ├── momo_curious.png
        │   │       ├── momo_excited.png
        │   │       ├── momo_explaining.png
        │   │       ├── momo_follow_me.png
        │   │       ├── momo_giggling.png
        │   │       ├── momo_happy.png
        │   │       ├── momo_holding_cookie.png
        │   │       ├── momo_holding_phone.png
        │   │       ├── momo_laughing.png
        │   │       ├── momo_neutral.png
        │   │       ├── momo_offering_cookie.png
        │   │       ├── momo_pointing.png
        │   │       ├── momo_presenting.png
        │   │       ├── momo_proud.png
        │   │       ├── momo_showing_phone.png
        │   │       ├── momo_smile.png
        │   │       ├── momo_surprised.png
        │   │       ├── momo_teasing.png
        │   │       ├── momo_thinking.png
        │   │       ├── momo_very_happy.png
        │   │       ├── momo_waving.png
        │   │       └── momo_worried.png
        │   ├── nyra/
        │   │   ├── avatars/
        │   │   │   ├── nyra_01.png
        │   │   │   ├── nyra_02.png
        │   │   │   └── nyra_03.png
        │   │   └── sprites/
        │   │       ├── basic/
        │   │       │   ├── nyra_confused.png
        │   │       │   ├── nyra_curious.png
        │   │       │   ├── nyra_explaining.png
        │   │       │   ├── nyra_listening.png
        │   │       │   ├── nyra_neutral.png
        │   │       │   ├── nyra_serious.png
        │   │       │   ├── nyra_smile.png
        │   │       │   ├── nyra_talking.png
        │   │       │   ├── nyra_thinking.png
        │   │       │   └── nyra_waiting.png
        │   │       ├── combat/
        │   │       │   ├── nyra_combat_attack.png
        │   │       │   ├── nyra_combat_dark_cast.png
        │   │       │   ├── nyra_combat_guard.png
        │   │       │   ├── nyra_combat_heal_cast.png
        │   │       │   └── nyra_combat.png
        │   │       ├── comedy/
        │   │       │   ├── nyra_awkward.png
        │   │       │   ├── nyra_bored.png
        │   │       │   ├── nyra_deadpan.png
        │   │       │   ├── nyra_exhausted.png
        │   │       │   ├── nyra_facepalm.png
        │   │       │   ├── nyra_innocent.png
        │   │       │   ├── nyra_nervous.png
        │   │       │   ├── nyra_pouting.png
        │   │       │   ├── nyra_shocked.png
        │   │       │   ├── nyra_smug.png
        │   │       │   ├── nyra_surprised.png
        │   │       │   └── nyra_teasing.png
        │   │       ├── negative/
        │   │       │   ├── nyra_angry.png
        │   │       │   ├── nyra_annoyed.png
        │   │       │   ├── nyra_crying.png
        │   │       │   ├── nyra_disappointed.png
        │   │       │   ├── nyra_disgusted.png
        │   │       │   ├── nyra_furious.png
        │   │       │   ├── nyra_guilty.png
        │   │       │   ├── nyra_sad.png
        │   │       │   ├── nyra_scared.png
        │   │       │   ├── nyra_suspicious.png
        │   │       │   ├── nyra_terrified.png
        │   │       │   └── nyra_worried.png
        │   │       ├── positive/
        │   │       │   ├── nyra_confident.png
        │   │       │   ├── nyra_excited.png
        │   │       │   ├── nyra_grateful.png
        │   │       │   ├── nyra_happy.png
        │   │       │   ├── nyra_laughing.png
        │   │       │   ├── nyra_proud.png
        │   │       │   ├── nyra_relieved.png
        │   │       │   └── nyra_victory.png
        │   │       ├── romantic/
        │   │       │   ├── nyra_affectionate.png
        │   │       │   ├── nyra_blushing.png
        │   │       │   ├── nyra_embarrassed.png
        │   │       │   ├── nyra_flirty.png
        │   │       │   ├── nyra_jealous.png
        │   │       │   ├── nyra_loving.png
        │   │       │   ├── nyra_shy.png
        │   │       │   └── nyra_winking.png
        │   │       └── special/
        │   │           ├── nyra_arms_crossed.png
        │   │           ├── nyra_hands_on_hips.png
        │   │           ├── nyra_holding_map.png
        │   │           ├── nyra_looking_down.png
        │   │           ├── nyra_looking_left.png
        │   │           ├── nyra_looking_right.png
        │   │           ├── nyra_looking_up.png
        │   │           ├── nyra_pointing.png
        │   │           ├── nyra_reading.png
        │   │           ├── nyra_ready.png
        │   │           ├── nyra_shrug.png
        │   │           ├── nyra_sneaking.png
        │   │           ├── nyra_stop.png
        │   │           ├── nyra_waving.png
        │   │           └── nyra_yawning.png
        │   ├── slime/
        │   │   └── sprites/
        │   │       └── slime_neutral.png
        │   ├── stone_guardian/
        │   │   └── sprites/
        │   │       ├── stone_guardian_arm_broken.png
        │   │       ├── stone_guardian_heavy_attack.png
        │   │       ├── stone_guardian_low_hp_overlay.png
        │   │       └── stone_guardian_neutral.png
        │   ├── tv_presenter/
        │   │   └── sprites/
        │   │       └── tv_presenter_neutral.png
        │   └── unknown_student/
        │       ├── avatars/
        │       │   └── unknown_student.png
        │       └── sprites/
        │           ├── unknown_student_laughing.png
        │           └── unknown_student_neutral.png
        ├── dialogue/
        │   └── dialogue_window.png
        ├── items/
        │   ├── large/
        │   │   ├── academy_key.png
        │   │   ├── health_potion.png
        │   │   └── mana_potion.png
        │   ├── medium/
        │   │   ├── academy_key.png
        │   │   ├── bread_with_jam.png
        │   │   ├── bread.png
        │   │   ├── health_potion.png
        │   │   ├── mana_potion.png
        │   │   └── strawberry_jam.png
        │   └── small/
        │       ├── academy_key.png
        │       ├── apple_oat_crumble.png
        │       ├── apple.png
        │       ├── baked_apple.png
        │       ├── berry_dessert.png
        │       ├── berry_oatmeal.png
        │       ├── berry_preserves.png
        │       ├── black_pepper.png
        │       ├── blue_steel_ingot.png
        │       ├── blueberries.png
        │       ├── blueberry_curd.png
        │       ├── blueberry_toast.png
        │       ├── bread_with_jam.png
        │       ├── bread.png
        │       ├── bronze_ingot.png
        │       ├── brushwood.png
        │       ├── butter.png
        │       ├── cabbage.png
        │       ├── carrot.png
        │       ├── cheese_flatbread.png
        │       ├── cheese_toast.png
        │       ├── cheese.png
        │       ├── chicken_broth.png
        │       ├── chickpea_chowder.png
        │       ├── chickpea_salad.png
        │       ├── cinnamon.png
        │       ├── cooked_chicken.png
        │       ├── cooked_chickpeas.png
        │       ├── copper_ingot.png
        │       ├── copper_ore.png
        │       ├── cucumber.png
        │       ├── dragon_claw.png
        │       ├── dried_mushrooms.png
        │       ├── energy_drink.png
        │       ├── fire_slime.png
        │       ├── fish_toast.png
        │       ├── flour.png
        │       ├── forest_cream_soup.png
        │       ├── garden_salad.png
        │       ├── gear_buckler.png
        │       ├── gear_canvas_bag.png
        │       ├── gear_copper_ring.png
        │       ├── gear_grip_gloves.png
        │       ├── gear_iron_ring.png
        │       ├── gear_iron_sword.png
        │       ├── gear_leather_helm.png
        │       ├── gear_light_rapier.png
        │       ├── gear_padded_shoulders.png
        │       ├── gear_quartz_amulet.png
        │       ├── gear_soft_boots.png
        │       ├── gear_training_vest.png
        │       ├── gear_travel_cloak.png
        │       ├── gear_travel_trousers.png
        │       ├── gold_ingot.png
        │       ├── health_potion.png
        │       ├── honey_apple.png
        │       ├── honey_oatmeal.png
        │       ├── honey.png
        │       ├── hunter_pita.png
        │       ├── leather_strip.png
        │       ├── lemon_fish_salad.png
        │       ├── lemon.png
        │       ├── linen_cloth.png
        │       ├── mana_potion.png
        │       ├── milk.png
        │       ├── mint_lemonade.png
        │       ├── mushroom_stew.png
        │       ├── oats.png
        │       ├── onion.png
        │       ├── pear.png
        │       ├── pepper_chicken.png
        │       ├── peppermint.png
        │       ├── pickaxe.png
        │       ├── pickled_cucumbers.png
        │       ├── plum_cheese_toast.png
        │       ├── plum_compote.png
        │       ├── plum.png
        │       ├── potato.png
        │       ├── rosemary_potatoes.png
        │       ├── rosemary.png
        │       ├── salt.png
        │       ├── slime.png
        │       ├── smoked_fish.png
        │       ├── spiced_pear.png
        │       ├── spoiled_food.png
        │       ├── strawberries.png
        │       ├── strawberry_jam.png
        │       ├── strawberry_pancakes.png
        │       ├── sweet_pepper.png
        │       ├── tin_ore.png
        │       ├── tomato_flatbread.png
        │       ├── tomato_paste.png
        │       ├── tomato.png
        │       ├── vegetable_soup.png
        │       ├── walnut_porridge.png
        │       └── walnuts.png
        ├── locations/
        │   ├── dungeons/
        │   │   ├── plain_dead_end.png
        │   │   ├── plain_forward_left_right.png
        │   │   ├── plain_forward_left.png
        │   │   ├── plain_forward_right.png
        │   │   ├── plain_forward.png
        │   │   ├── plain_left_right.png
        │   │   ├── plain_left.png
        │   │   └── plain_right.png
        │   ├── academy_classroom.png
        │   ├── academy_corridor.png
        │   ├── academy_courtyard.png
        │   ├── academy_garden.png
        │   ├── academy_left_wing.png
        │   ├── academy_main_hall.png
        │   ├── academy_main_square.png
        │   ├── academy_right_wing.png
        │   ├── bathhouse_spa.png
        │   ├── beach.png
        │   ├── bus_stop.png
        │   ├── dining_hall.png
        │   ├── director_office.png
        │   ├── dormitory_05_bathroom.png
        │   ├── dormitory_05_corridor.png
        │   ├── dormitory_05_exterior.png
        │   ├── dormitory_05_kitchen.png
        │   ├── dormitory_05_laundry.png
        │   ├── dormitory_05_lobby.png
        │   ├── dormitory_05_lounge.png
        │   ├── dormitory_1.png
        │   ├── dormitory_2.png
        │   ├── dormitory_3.png
        │   ├── dormitory_4.png
        │   ├── dormitory_path.png
        │   ├── greenhouse.png
        │   ├── harbor.png
        │   ├── library.png
        │   ├── main_gate.png
        │   ├── nyra_room_day.png
        │   ├── nyra_room_evening.png
        │   ├── nyra_room_night.png
        │   ├── observatory.png
        │   ├── quest_board.png
        │   ├── starter_cave_entrance.png
        │   ├── starter_cave_guardian_hall.png
        │   ├── starter_cave_ore_corridor.png
        │   ├── training_dungeon.png
        │   └── training_grounds.png
        ├── maps/
        │   └── academy_map.png
        └── ui/
            ├── avatar/
            │   └── avatar_bg.png
            ├── combat/
            │   ├── arm.png
            │   ├── attack.png
            │   ├── body.png
            │   ├── guard.png
            │   └── leg.png
            ├── dialogue/
            │   ├── auto.png
            │   ├── back.png
            │   ├── history.png
            │   ├── options.png
            │   ├── quick_load.png
            │   ├── quick_save.png
            │   ├── save.png
            │   └── skip.png
            ├── dungeon_findings/
            │   ├── coin_purse.png
            │   ├── common_chest_empty.png
            │   ├── common_chest_open.png
            │   ├── common_chest.png
            │   ├── guardian_chest_empty.png
            │   ├── guardian_chest_open.png
            │   ├── guardian_chest.png
            │   ├── health_stash.png
            │   ├── inspect.png
            │   ├── lockpick.png
            │   ├── mana_stash.png
            │   ├── ore_vein.png
            │   ├── tin_vein.png
            │   ├── trapped_bundle.png
            │   ├── travelers_skeleton.png
            │   └── unlock_key.png
            ├── encyclopedia/
            │   ├── monitor.png
            │   ├── search.png
            │   ├── star_empty.png
            │   └── star_filled.png
            ├── forge/
            │   ├── basic_hammer.png
            │   ├── basic_tongs.png
            │   ├── heat_anvil.png
            │   ├── steel_hammer.png
            │   └── steel_tongs.png
            ├── hud/
            │   ├── energy/
            │   │   ├── energy_active.png
            │   │   ├── energy_bonus.png
            │   │   ├── energy_empty.png
            │   │   └── energy_unavailable.png
            │   ├── eye_closed_hover.png
            │   ├── eye_closed.png
            │   ├── eye_open_hover.png
            │   ├── eye_open.png
            │   ├── hud_courtyard_hover.png
            │   ├── hud_courtyard.png
            │   ├── hud_hp_bg.png
            │   ├── hud_hp_fill.png
            │   ├── hud_hp_icon.png
            │   ├── hud_inventory_hover.png
            │   ├── hud_inventory.png
            │   ├── hud_map_hover.png
            │   ├── hud_map.png
            │   ├── hud_mp_bg.png
            │   ├── hud_mp_fill.png
            │   ├── hud_mp_icon.png
            │   ├── hud_panel_avatar_bg.png
            │   ├── hud_panel.png
            │   ├── hud_skills_hover.png
            │   ├── hud_skills.png
            │   └── ui_lock.png
            ├── inventory/
            │   ├── drag_handle.png
            │   ├── inventory_panel.png
            │   ├── scrollbar_thumb.png
            │   ├── scrollbar_track.png
            │   ├── shop_buy.png
            │   ├── slot_hover.png
            │   ├── slot_idle.png
            │   ├── tab_equipment.png
            │   └── tab_resources.png
            ├── kitchen/
            │   ├── buy.png
            │   ├── pot.png
            │   ├── recipes.png
            │   └── station.png
            ├── lockpicking/
            │   ├── lock_body.png
            │   ├── lock_core.png
            │   ├── lockpick.png
            │   └── tension_wrench.png
            ├── relationships/
            │   └── heart.png
            └── starter_cave/
                ├── bundle.png
                ├── chest.png
                ├── ore_vein.png
                ├── passage.png
                ├── player_marker.png
                ├── potion.png
                ├── purse.png
                ├── room_current.png
                ├── room_idle.png
                └── skeleton.png
```

</details>
