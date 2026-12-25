# Недостающая графика Unlucky Dungeon Adventure Academy

Для отсутствующих изображений используется [фиолетовая карточка с вопросом](../../game/gui/shared/missing.svg). В реестре `required_poses` перечисляет нужные позы. Каждая поза требует своего файла. Нейтральная поза, другой портрет и фон другой локации не подставляются. Для зелий используется путь `images/items/small/tonic_<характеристика>.webp`. Пустые слоты без предмета сохраняют оформление слота.

## Враги и энциклопедия

В таблицах ниже перечислены недостающие боевые кадры и портреты. Сверка мимика и ядовитого паука от 19 декабря 2026 года.

- **Боевой спрайт.** Прозрачный PNG 1024 × 1024 px (1:1) с одним существом целиком, без декораций, надписей и рамки. Стиль существующих спрайтов игры — фэнтези-иллюстрация с выразительным силуэтом, чёткими контурами и умеренной детализацией. Для наземных существ держи ступни или нижний край тела у нижней границы. Игра вписывает рисунок в область 515 × 590 px. Приоритет высокий для проверки плотного состава в новом боевом UI. До добавления используются существующие заглушки.
- **Портрет.** Квадратный прозрачный PNG 384 × 384 px (1:1) для энциклопедии и очереди ходов. Сохраняй окраску и формы боевого спрайта. Размещай голову или основной силуэт по центру, оставляя запас по краям. Приоритет средний. До добавления очередь показывает общую карточку.

### Боевые спрайты и портреты

#### Базальтовый голем

Тяжёлый двуногий конструкт из почти чёрных базальтовых плит, с прямыми плечами и слабо светящимися медными швами. На одной ноге заметен кольцевой шов вокруг колена. Расставь ступни и оставь ногу видимой целиком. Для портрета выдели плоское лицо, глаза и угловатые наплечники.

| Путь от корня проекта | Кадр |
| --- | --- |
| `game/images/characters/basalt_construct/sprites/combat/basalt_construct_combat.png` | Весь противник в боевой стойке. |
| `game/images/ui/encyclopedia/basalt_construct.png` | Крупный план для портрета. |

#### Пепельная саламандра

Массивная длиннохвостая амфибия на коротких мощных лапах. По белёсой пепельной коже идут крупные тёмные пятна, вдоль спины выступают невысокие раскалённые пластины. Из ноздрей поднимается тонкая струйка дыма. Для портрета покажи широкую голову и красные пластины за шеей.

| Путь от корня проекта | Кадр |
| --- | --- |
| `game/images/characters/ash_salamander/sprites/combat/ash_salamander_combat.png` | Весь противник в боевой стойке. |
| `game/images/ui/encyclopedia/ash_salamander.png` | Крупный план для портрета. |

### Дополнительные боевые позы

**План.** Этим позам потребуется подключение в Ren’Py. Для каждой позы используй нейтральный спрайт того же врага как референс. Сохраняй размер холста, ракурс, масштаб и точку опоры. Экспортируй прозрачный PNG с тем же разрешением и отношением сторон, что у нейтрального спрайта. Для врагов, чей спрайт ещё отсутствует, ориентир 1024 × 1024 px (1:1). Для летучей мыши сохраняй положение корпуса на холсте 1330 × 1330 px. Приоритет средний.

| Путь от корня проекта | Кадр |
| --- | --- |
| `game/images/characters/stone_guardian/sprites/stone_guardian_windup.png` | Страж поднимает целый кулак над плечом перед тяжёлым ударом. Каменные стопы остаются на тех же местах. |
| `game/images/characters/cave_bat/sprites/cave_bat_attack.png` | Мышь подаёт морду и лапы вперёд, чуть складывает крылья для броска. |
| `game/images/characters/slime/sprites/slime_windup.png` | Бирюзовое тело сплющено и собрано к центру перед прыжком, глаза напряжённо прищурены. |
| `game/images/characters/cave_beetle/sprites/cave_beetle_attack.png` | Жук выдвигает голову вперёд, разводит челюсти, передние лапы согнуты для выпада. |
| `game/images/characters/cave_beetle/sprites/cave_beetle_guard.png` | Жук слегка поджимает лапы и закрывает голову передним краем синего панциря. Кадр рассчитан на будущую механику защиты. |
| `game/images/characters/cave_mimic/sprites/cave_mimic_reveal.png` | Крышка резко откидывается, из тёмного сундука выступают зубы и кончик языка. Положение основания сундука сохраняется. |
| `game/images/characters/crystal_crab/sprites/crystal_crab_part_broken.png` | Крупная клешня повреждена, на месте облома кварцевые осколки. Малая клешня и корпус сохраняют вид нейтрального спрайта. |
| `game/images/characters/basalt_construct/sprites/basalt_construct_part_broken.png` | Одна нога с расколотой пластиной у колена, голем переносит вес на целую ногу. |
| `game/images/characters/acid_centipede/sprites/acid_centipede_part_broken.png` | Крупная передняя ходильная нога обломана у сустава, передняя часть тела наклонена вниз. |

### Уже есть у мыши и Стража

У мыши полный цикл ожидания. Крылья вверх → нейтральный кадр → крылья вниз → нейтральный кадр. Все три PNG используют холст 1330 × 1330 px. ATL выравнивает нижнюю фазу по положению корпуса. [Папка спрайтов мыши](../../game/images/characters/cave_bat/sprites/).

У Стража есть нейтральный спрайт, тяжёлый удар, сломанная рука и слой для низкого HP. Дополнительный кадр замаха из таблицы выше показывает подготовку к удару. [Папка спрайтов Стража](../../game/images/characters/stone_guardian/sprites/).

## Персонажи и диалоги

### Сюжетные спрайты

У сюжетных спрайтов средний приоритет. Для диалоговых спрайтов ориентируйтесь на Момо. Каждый персонаж и каждая поза экспортируются отдельным файлом.

- **Исходник для генерации** — вертикальный PNG (RGBA) **1086 × 1448 px, 3:4**, прозрачный фон, стиль аниме с cel shading. Кадр от макушки или ушей до середины бедра. Если видна кисть, на ней четыре пальца и один большой.
- **Экспорт в игру** — квадратный PNG (RGBA) **1300 × 1300 px** на прозрачном фоне. В Photoshop уменьшите исходник пропорционально, затем расширьте холст прозрачными полями. Сохраняйте масштаб и положение корпуса между эмоциями, чтобы фигура оставалась на месте при смене позы.

Загрузчик ищет `<персонаж>_<эмоция>.png` в папке `sprites/` персонажа и её подпапках, вписывает рисунок в область 960 × 1020 px и выравнивает по нижнему краю. Сохраняйте масштаб и якорь относительно нейтрального спрайта того же персонажа. По умолчанию загрузчик отражает спрайты собеседников по горизонтали.

#### Найра

| Путь от корня проекта | Что должно быть на изображении |
| --- | --- |
| `game/images/characters/nyra/sprites/special/nyra_equipment.png` | Найра в полный рост, стоит прямо лицом к игроку. Прозрачный PNG без рамки и фона. Нужен запас над ушами и под ступнями. Игра вписывает рисунок в центральную область 372 × 482 px на вкладке экипировки. |

#### Директор

| Путь от корня проекта | Поза или выражение |
| --- | --- |
| `game/images/characters/director/sprites/director_amused.png` | Сдержанно смеётся над ответом Найры. |
| `game/images/characters/director/sprites/director_curious.png` | С интересом слушает, слегка наклонив голову. |
| `game/images/characters/director/sprites/director_deadpan.png` | Невозмутимое лицо для сухой шутки. |
| `game/images/characters/director/sprites/director_explaining.png` | Объясняет правила, подчёркивая мысль жестом. |
| `game/images/characters/director/sprites/director_giving_key.png` | Протягивает Найре ключ от её комнаты. |
| `game/images/characters/director/sprites/director_reading.png` | Читает бумаги в кабинете, взгляд опущен. |
| `game/images/characters/director/sprites/director_serious.png` | Серьёзный внимательный взгляд. |
| `game/images/characters/director/sprites/director_strict.png` | Строгое выражение при предупреждении. |
| `game/images/characters/director/sprites/director_warm_smile.png` | Тёплая прощальная улыбка. |

### Портреты NPC для диалогов и отряда

Прозрачные PNG 384 × 384 px (1:1) с читаемым лицом в области 250 × 250 px справа. Приоритет средний. Стандартный загрузчик связывает имя `<id>.png` и папку персонажа с тегом его реплик.

| Путь от корня проекта | Что должно быть на изображении |
| --- | --- |
| `game/images/characters/director/avatars/director.png` | Портрет директора для деловых и дружелюбных реплик в кабинете. |
| `game/images/characters/tv_presenter/avatars/tv_presenter.png` | Портрет ведущей, совпадающий с её обликом в прологе. |
| `game/images/characters/instructor/avatars/instructor.png` | Портрет преподавателя для занятий и инструктажа. |
| `game/images/characters/merchant/avatars/merchant.png` | Портрет торговца академии для реплик в магазине. |
| `game/images/characters/aurelia/avatars/aurelia.png` | Доброжелательная Аурелия Фоксблейд с чуть смущённой улыбкой, как при знакомстве в столовой. |
| `game/images/characters/ironclad/avatars/ironclad.png` | Лицо и наплечники Айронклад по центру. Квадрат 384 × 384 px для диалогов, карточки бойца и очереди ходов. |

## Интерфейс, карта и задания

### Панель заданий и действия академии

Прозрачные PNG или WebP 256 × 256 px (1:1), средний приоритет. Иконки квадратных кнопок локаций хранятся в `game/images/ui/actions/`. Для WebP используйте то же имя с расширением `.webp`. Оставьте одинаковые отступы вокруг рисунка. Подпись и рамку выводит интерфейс.

| Путь от корня проекта | Что нарисовать |
| --- | --- |
| `game/images/ui/hud/hud_quests.png` | Журнал или свиток заданий для верхней панели. |
| `game/images/ui/hud/hud_quests_hover.png` | Подсвеченный кадр той же иконки. |
| `game/images/ui/actions/room_bed.png` | Кровать Найры с подушкой. |
| `game/images/ui/actions/room_computer.png` | Монитор с открытой энциклопедией. |
| `game/images/ui/actions/room_bookshelf.png` | Несколько книг на полке. |
| `game/images/ui/actions/kitchen_counter.png` | Кухонный столик с доской и ножом. |
| `game/images/ui/actions/academy_timetable_open.png` | Лист расписания с сеткой уроков. |
| `game/images/ui/actions/academy_visit_lesson.png` | Раскрытая учебная тетрадь. |
| `game/images/ui/actions/academy_short_break.png` | Звонок на перемену. |
| `game/images/ui/actions/expedition_trade.png` | Дорожная сумка и монеты. |
| `game/images/ui/actions/academy_trade.png` | Прилавок и мешочек монет. |
| `game/images/ui/actions/ironclad_visit.png` | Молот и наковальня Айронклад. |
| `game/images/ui/actions/academy_use_alchemy.png` | Алхимическая колба и ступка. |
| `game/images/ui/actions/academy_lunch_buy.png` | Поднос с едой и монета. |
| `game/images/ui/actions/academy_lunch_sit.png` | Стол со стулом. |
| `game/images/ui/actions/academy_lunch_wait.png` | Песочные часы до начала занятия. |
| `game/images/ui/actions/academy_wait_until_noon.png` | Квадратная прозрачная иконка часов. Сейчас на кнопке текст «12:00». |
| `game/images/ui/actions/training_briefing.png` | Свиток с картой тренировочной площадки. |
| `game/images/ui/actions/training_claim.png` | Мешочек с добычей учебного подземелья. |
| `game/images/ui/actions/starter_cave_claim.png` | Ящик с добычей из Начальной пещеры. |
| `game/images/ui/actions/momo_visit.png` | Портрет Момо для разговора. |
| `game/images/ui/actions/aurelia_visit.png` | Портрет Аурелии для разговора. |

### Графика, которую уже использует игра

Текущие пробелы в графике предметов перечислены в разделах кухни, экипировки и материалов. У энциклопедии есть монитор, поиск и обе звезды знаний. Иконки диалога, основных боевых команд, осмотра, замка, жил и находок в Начальной пещере на месте. Сундук голема использует рисунок сундука Стража. Комната Найры использует готовые дневной, вечерний и ночной фоны. Для обычных проходов в пещере уже есть восемь шаблонов, дополнительные варианты с номерами остаются необязательными.

## Кухня и инвентарь

### Элементы интерфейса

Квадратные прозрачные PNG (1:1). Статус всех строк раздела — **Отсутствует**. Иконки продуктов и свитков имеют размер 256 × 256 px, средний приоритет и используются в кухне и инвентаре. Для мастерства используются готовые активная и пустая звёзды энциклопедии.

| Путь от корня проекта | Размер | Назначение и вид | Приоритет |
| --- | --- | --- | --- |
| `game/images/ui/inventory/tab_quest.png` | 256 × 256 | Свиток задания | Средний |
| `game/images/ui/inventory/tab_keys.png` | 256 × 256 | Связка ключей | Средний |
| `game/images/ui/inventory/sort_name.png` | 256 × 256 | Сортировка по алфавиту | Средний |
| `game/images/ui/inventory/sort_price.png` | 256 × 256 | Монета | Средний |
| `game/images/ui/inventory/sort_quantity.png` | 256 × 256 | Три предмета в стопке | Средний |
| `game/images/ui/inventory/sort_ascending.png` | 256 × 256 | Стрелка вверх | Средний |
| `game/images/ui/inventory/sort_descending.png` | 256 × 256 | Стрелка вниз | Средний |

### Готовые блюда

| Путь от корня проекта | Внешний вид |
| --- | --- |
| `game/images/items/small/trail_sandwich.png` | Походный бутерброд с сыром и солёным огурцом. |
| `game/images/items/small/cabbage_stew.png` | Тушёная капуста с морковью в томатном соусе. |

### Новые блюда и свитки

| Путь от корня проекта | Внешний вид |
| --- | --- |
| `game/images/items/small/kitchen_recipe_scroll.png` | Свёрнутый кухонный рецепт с бечёвкой и маленьким знаком ложки на печати. |
| `game/images/items/small/pear_walnut_salad.png` | Ломтики груши, сыр и грецкие орехи на светлой тарелке. |
| `game/images/items/small/berry_herbal_tea.png` | Чашка ягодного чая с лимоном и веточкой мяты. |

### Подключённые ресурсы

Для кнопок и еды принят размер 256 × 256 px. Кастрюля и плита экспортированы в 1254 × 1254 px и масштабируются интерфейсом кухни.

## Кузня, экипировка и материалы

Указанные пути уже подключены в игре. Для графики предметов нужны PNG 256 × 256 px (1:1), прозрачный фон, без надписей или рамок. Средний приоритет для экипировки и материалов подземелий. Длинные предметы можно расположить по диагонали.

### Помещения и Айронклад

Высокий приоритет. Фоны помещений экспортируются как непрозрачные PNG 2560 × 1440 px (16:9), спрайт персонажа — как прозрачный PNG 1300 × 1300 px (1:1).

| Путь от корня проекта | Что нарисовать |
| --- | --- |
| `game/images/locations/academy_workshop_hall.png` | Холл мастерских в нижнем этаже академии. Лестница вверх и две различимые двери, одна к горну, другая к алхимии. Широкий фон 16:9. |
| `game/images/locations/academy_forge.png` | Каменная академическая кузня с горном, наковальней и стойкой инструментов. Справа оставить место для спрайта преподавателя. Широкий фон 16:9. |
| `game/images/locations/academy_alchemy.png` | Алхимическая аудитория со столом, сосудами и вытяжкой. Широкий фон 16:9. |
| `game/images/characters/ironclad/sprites/ironclad_neutral.png` | Мускулистая девушка-кенгуру, взрослая преподавательница кузнечного дела. Крепкая стойка, рабочий фартук и закатанные рукава. Кадр до середины бедра для диалогов в кузне. Исходник 1086 × 1448 px, экспорт в игру 1300 × 1300 px с прозрачным фоном. |

### Экипировка повышенной редкости

| Путь от корня проекта | Внешний вид |
| --- | --- |
| `game/images/items/small/gear_bronze_helm.png` | Бронзовый шлем с узкой прорезью. Зелёная редкость. |
| `game/images/items/small/gear_ranger_boots.png` | Кожаные сапоги следопыта с цепкой подошвой. Зелёная редкость. |
| `game/images/items/small/gear_silver_buckler.png` | Круглый щит с серебряной накладкой. Зелёная редкость. |
| `game/images/items/small/gear_hunters_gloves.png` | Перчатки из мягкой кожи с широкими манжетами. Зелёная редкость. |
| `game/images/items/small/gear_azure_rapier.png` | Тонкая рапира с синей эмалью на гарде. Синяя редкость. |
| `game/images/items/small/gear_sapphire_ring.png` | Серебряное кольцо с крупным синим сапфиром. Синяя редкость. |
| `game/images/items/small/gear_watch_cloak.png` | Сложенный плащ дозорного с двойной подкладкой. Синяя редкость. |
| `game/images/items/small/gear_prospectors_pack.png` | Рюкзак старателя с мягкими ремнями и наружными карманами. Синяя редкость. |
| `game/images/items/small/gear_basalt_vest.png` | Жилет с тёмными базальтовыми пластинами. Фиолетовая редкость. |
| `game/images/items/small/gear_ember_amulet.png` | Амулет с тлеющим углём в металлической клетке. Фиолетовая редкость. |
| `game/images/items/small/gear_moonweave_legs.png` | Поножи из переливающейся ткани с гибкими вставками. Фиолетовая редкость. |
| `game/images/items/small/gear_obsidian_shoulders.png` | Пара чёрных обсидиановых наплечников с гранёной кромкой. Фиолетовая редкость. |
| `game/images/items/small/gear_starblade.png` | Светлый клинок со светящейся линией вдоль лезвия. Золотая редкость. |
| `game/images/items/small/gear_suncrest_amulet.png` | Золотой круглый амулет в форме солнечного венца. Золотая редкость. |
| `game/images/items/small/gear_nightmantle.png` | Сложенная полупрозрачная мантия с дымчатым краем. Золотая редкость. |
| `game/images/items/small/gear_echo_ring.png` | Тёмное кольцо со светящейся зелёной полосой внутри. Золотая редкость. |

#### Новые звенья цепочек улучшений

| Путь от корня проекта | Что нарисовать |
| --- | --- |
| `game/images/items/small/gear_bronze_sword.png` | Бронзовый меч с широкой гардой. |
| `game/images/items/small/gear_bronze_charm.png` | Янтарный оберег в бронзовой оправе. |
| `game/images/items/small/gear_bronze_ring.png` | Широкое бронзовое кольцо с янтарём. |
| `game/images/items/small/gear_ranger_cloak.png` | Сложенный плащ следопыта с плотной тихой подкладкой. |
| `game/images/items/small/gear_leather_pack.png` | Кожаный рюкзак на прочных ремнях. |
| `game/images/items/small/gear_bronze_vest.png` | Льняной жилет с бронзовыми пластинами. |
| `game/images/items/small/gear_leather_legs.png` | Кожаные поножи с усиленными коленями. |
| `game/images/items/small/gear_bronze_shoulders.png` | Пара широких наплечников на кожаных ремнях. |
| `game/images/items/small/gear_quartz_charm.png` | Оберег с ледяным кварцем в серебряной проволоке. |
| `game/images/items/small/gear_blue_vest.png` | Жилет с синими стальными пластинами. |
| `game/images/items/small/gear_blue_legs.png` | Поножи со вставками из синей стали. |
| `game/images/items/small/gear_blue_shoulders.png` | Стальные наплечники с кристаллическими накладками. |
| `game/images/items/small/gear_darksteel_rapier.png` | Тёмная рапира со светлой мифриловой кромкой. |
| `game/images/items/small/gear_moonweave_cloak.png` | Сложенный плащ с серебряной тесьмой и лунным отливом. |
| `game/images/items/small/gear_ember_ring.png` | Мифриловое кольцо с рубином, светящимся как уголёк. |

### Материалы из подземелий

Минералы рисовать необработанными, кроме слитков и проволоки. Пыль, споры, смолу и гель показывать небольшими порциями. Детали монстров показывать отдельно, без тела и фона.

| Путь от корня проекта | Предмет |
| --- | --- |
| `game/images/items/small/slime_gel.png` | Слизистый гель |
| `game/images/items/small/acid_salt.png` | Кислотная соль |
| `game/images/items/small/slime_core.png` | Ядро слизи |
| `game/images/items/small/clear_membrane.png` | Прозрачная мембрана |
| `game/images/items/small/soft_resin.png` | Мягкая смола |
| `game/images/items/small/living_drop.png` | Живая капля |
| `game/images/items/small/chitin.png` | Хитин |
| `game/images/items/small/beetle_shell.png` | Панцирь жука |
| `game/images/items/small/beetle_horn.png` | Рог жука |
| `game/images/items/small/beetle_wax.png` | Воск жука |
| `game/images/items/small/obsidian.png` | Обсидиан |
| `game/images/items/small/black_flint.png` | Чёрный кремень |
| `game/images/items/small/bat_membrane.png` | Перепонка мыши |
| `game/images/items/small/bat_fang.png` | Клык мыши |
| `game/images/items/small/bat_fur.png` | Мех летучей мыши |
| `game/images/items/small/echo_stone.png` | Камень эха |
| `game/images/items/small/phosphor_dust.png` | Фосфорная пыль |
| `game/images/items/small/guano.png` | Гуано |
| `game/images/items/small/iron_ore.png` | Железная руда |
| `game/images/items/small/stone.png` | Камень |
| `game/images/items/small/granite.png` | Гранит |
| `game/images/items/small/guardian_core.png` | Ядро стража |
| `game/images/items/small/rune_shard.png` | Осколок руны |
| `game/images/items/small/iron_ingot.png` | Железный слиток |
| `game/images/items/small/wood.png` | Древесина |
| `game/images/items/small/brass_hinge.png` | Латунная петля |
| `game/images/items/small/mimic_tooth.png` | Зуб мимика |
| `game/images/items/small/lock_spring.png` | Пружина замка |
| `game/images/items/small/worn_leather.png` | Потёртая кожа |
| `game/images/items/small/silver_wire.png` | Серебряная проволока |
| `game/images/items/small/spider_silk.png` | Паучий шёлк |
| `game/images/items/small/venom_gland.png` | Ядовитая железа |
| `game/images/items/small/spider_eye.png` | Паучий глаз |
| `game/images/items/small/silk_cocoon.png` | Шёлковый кокон |
| `game/images/items/small/spider_fang.png` | Паучье жало |
| `game/images/items/small/cave_hair.png` | Паучья щетина |
| `game/images/items/small/ember_scale.png` | Огненная чешуя |
| `game/images/items/small/ember_gland.png` | Огненная железа |
| `game/images/items/small/cinder_bone.png` | Угольная кость |
| `game/images/items/small/sulfur.png` | Сера |
| `game/images/items/small/charcoal.png` | Древесный уголь |
| `game/images/items/small/fire_opal.png` | Огненный опал |
| `game/images/items/small/moth_wing.png` | Крыло мотылька |
| `game/images/items/small/moth_powder.png` | Пыльца мотылька |
| `game/images/items/small/moonstone.png` | Лунный камень |
| `game/images/items/small/silver_thread.png` | Серебряная нить |
| `game/images/items/small/fine_down.png` | Тонкий пух |
| `game/images/items/small/moth_antenna.png` | Усик мотылька |
| `game/images/items/small/moss.png` | Пещерный мох |
| `game/images/items/small/peat.png` | Торф |
| `game/images/items/small/slick_gel.png` | Скользкий гель |
| `game/images/items/small/wet_clay.png` | Влажная глина |
| `game/images/items/small/limestone.png` | Известняк |
| `game/images/items/small/algae_fiber.png` | Волокно водорослей |
| `game/images/items/small/rat_hide.png` | Крысиная шкура |
| `game/images/items/small/rat_tail.png` | Крысиный хвост |
| `game/images/items/small/rat_whisker.png` | Крысиный ус |
| `game/images/items/small/bone_fragment.png` | Костяной осколок |
| `game/images/items/small/rough_twine.png` | Грубая бечёвка |
| `game/images/items/small/discarded_nail.png` | Старый гвоздь |
| `game/images/items/small/ash_wood.png` | Древесина ясеня |
| `game/images/items/small/root_fiber.png` | Корневое волокно |
| `game/images/items/small/amber.png` | Янтарь |
| `game/images/items/small/tree_sap.png` | Древесный сок |
| `game/images/items/small/ironbark.png` | Железная кора |
| `game/images/items/small/deep_seed.png` | Подземное семя |
| `game/images/items/small/frost_scale.png` | Морозная чешуя |
| `game/images/items/small/ice_quartz.png` | Ледяной кварц |
| `game/images/items/small/blue_clay.png` | Синяя глина |
| `game/images/items/small/frost_gland.png` | Морозная железа |
| `game/images/items/small/snow_crystal.png` | Снежный кристалл |
| `game/images/items/small/cold_iron.png` | Холодное железо |
| `game/images/items/small/lapis_lazuli.png` | Лазурит |
| `game/images/items/small/quartz.png` | Кварц |
| `game/images/items/small/amethyst.png` | Аметист |
| `game/images/items/small/crystal_claw.png` | Хрустальная клешня |
| `game/images/items/small/calcite.png` | Кальцит |
| `game/images/items/small/salt_crystal.png` | Кристалл соли |
| `game/images/items/small/mana_dust.png` | Пыль маны |
| `game/images/items/small/wisp_core.png` | Ядро светляка |
| `game/images/items/small/ghost_glass.png` | Призрачное стекло |
| `game/images/items/small/silver_ore.png` | Серебряная руда |
| `game/images/items/small/mica.png` | Слюда |
| `game/images/items/small/spark_fragment.png` | Осколок искры |
| `game/images/items/small/fungal_spores.png` | Грибные споры |
| `game/images/items/small/fungal_cap.png` | Грибная шляпка |
| `game/images/items/small/mycelium.png` | Грибница |
| `game/images/items/small/toxic_pollen.png` | Ядовитая пыльца |
| `game/images/items/small/fungal_fiber.png` | Грибное волокно |
| `game/images/items/small/glow_lichen.png` | Светящийся лишайник |
| `game/images/items/small/basalt.png` | Базальт |
| `game/images/items/small/mithril_ore.png` | Мифриловая руда |
| `game/images/items/small/mithril_ingot.png` | Мифриловый слиток |
| `game/images/items/small/golem_rivet.png` | Заклёпка голема |
| `game/images/items/small/black_marble.png` | Чёрный мрамор |
| `game/images/items/small/lodestone.png` | Магнитный камень |
| `game/images/items/small/ash_scale.png` | Пепельная чешуя |
| `game/images/items/small/magma_pearl.png` | Магмовая жемчужина |
| `game/images/items/small/pumice.png` | Пемза |
| `game/images/items/small/fire_ruby.png` | Огненный рубин |
| `game/images/items/small/magma_ash.png` | Вулканический пепел |
| `game/images/items/small/molten_glass.png` | Вулканическое стекло |
| `game/images/items/small/stalker_claw.png` | Коготь охотника |
| `game/images/items/small/shadow_hide.png` | Теневая шкура |
| `game/images/items/small/onyx.png` | Оникс |
| `game/images/items/small/darksteel.png` | Тёмная сталь |
| `game/images/items/small/stalker_tendon.png` | Сухожилие охотника |
| `game/images/items/small/shadow_silk.png` | Теневой шёлк |
| `game/images/items/small/acid_chitin.png` | Кислотный хитин |
| `game/images/items/small/acid_venom.png` | Кислотный яд |
| `game/images/items/small/centipede_leg.png` | Нога многоножки |
| `game/images/items/small/malachite.png` | Малахит |
| `game/images/items/small/verdigris.png` | Медная патина |
| `game/images/items/small/corrosive_crystal.png` | Едкий кристалл |

## Фоны и подземелья

### Отдельные боевые сцены

Непрозрачные PNG 2560 × 1440, 16:9. Камера фиксирована. Передний план и центр свободны для бойцов. На фоне нет персонажей. Лес и арена зарезервированы в конфигурации. Для текущих боёв игра может использовать фон комнаты.

| Путь от корня проекта | Назначение и композиция | Приоритет |
| --- | --- | --- |
| `game/images/locations/battle/stone_dungeon.png` | Учебное подземелье. Ровный каменный пол, стены и факелы по краям. | Высокий |
| `game/images/locations/battle/cave.png` | Начальная пещера. Каменное дно, своды и кристаллы вдоль стен. | Высокий |
| `game/images/locations/battle/boss_room.png` | Зал босса. Просторная площадка, дальний свод и акцентный свет. | Высокий |
| `game/images/locations/battle/forest.png` | Лесные бои. Поляна с деревьями по дальнему и боковым краям. | Низкий |
| `game/images/locations/battle/academy_arena.png` | Арена. Песчаная площадка и дальние трибуны без фигур. | Низкий |

### Тематические наборы подземелий

**План.** Фоны для будущих тематических наборов. Формат — непрозрачный PNG, низкий приоритет. Экспорт 2560 × 1440 px (16:9), рекомендуемый исходник 1672 × 941 px. Для одного набора используйте общий ракурс, одинаковый масштаб стен и положение проёмов. Направления считаются относительно камеры. Выход назад находится за камерой. Оставляйте место для Найры слева, карты по центру и меню действий справа.

#### Кислотное подземелье

Тёмный камень, зелёные испарения и кислотные лужи по краям проходимого пола.

| Путь от корня проекта | Проходы |
| --- | --- |
| `game/images/locations/dungeons/acid_dead_end.png` | Тупик, выход за камерой. |
| `game/images/locations/dungeons/acid_forward.png` | Проход по центру. |
| `game/images/locations/dungeons/acid_left.png` | Проход слева. |
| `game/images/locations/dungeons/acid_right.png` | Проход справа. |
| `game/images/locations/dungeons/acid_left_right.png` | Проходы слева и справа. |
| `game/images/locations/dungeons/acid_forward_left.png` | Проходы по центру и слева. |
| `game/images/locations/dungeons/acid_forward_right.png` | Проходы по центру и справа. |
| `game/images/locations/dungeons/acid_forward_left_right.png` | Проходы по центру, слева и справа. |

#### Кристаллическое подземелье

Кристаллические жилы, холодные блики и свободный проход между друзами.

| Путь от корня проекта | Проходы |
| --- | --- |
| `game/images/locations/dungeons/crystal_dead_end.png` | Тупик, выход за камерой. |
| `game/images/locations/dungeons/crystal_forward.png` | Проход по центру. |
| `game/images/locations/dungeons/crystal_left.png` | Проход слева. |
| `game/images/locations/dungeons/crystal_right.png` | Проход справа. |
| `game/images/locations/dungeons/crystal_left_right.png` | Проходы слева и справа. |
| `game/images/locations/dungeons/crystal_forward_left.png` | Проходы по центру и слева. |
| `game/images/locations/dungeons/crystal_forward_right.png` | Проходы по центру и справа. |
| `game/images/locations/dungeons/crystal_forward_left_right.png` | Проходы по центру, слева и справа. |

#### Лавовое подземелье

Вулканический камень, лавовые потоки по краям и тёплая подсветка проёмов.

| Путь от корня проекта | Проходы |
| --- | --- |
| `game/images/locations/dungeons/lava_dead_end.png` | Тупик, выход за камерой. |
| `game/images/locations/dungeons/lava_forward.png` | Проход по центру. |
| `game/images/locations/dungeons/lava_left.png` | Проход слева. |
| `game/images/locations/dungeons/lava_right.png` | Проход справа. |
| `game/images/locations/dungeons/lava_left_right.png` | Проходы слева и справа. |
| `game/images/locations/dungeons/lava_forward_left.png` | Проходы по центру и слева. |
| `game/images/locations/dungeons/lava_forward_right.png` | Проходы по центру и справа. |
| `game/images/locations/dungeons/lava_forward_left_right.png` | Проходы по центру, слева и справа. |

## Иллюстрации и мини-игры

### Иллюстрации игровых действий

**План.** Непрозрачные PNG 2560 × 1440 px (16:9), низкий приоритет. Иллюстрации для свободного режима. Телепередача из пролога уже использует фон комнаты и готовый спрайт ведущей. Здесь перечислены кадры для будущего просмотра телевизора в свободном режиме и отдельная иллюстрация для душевых.

| Путь от корня проекта | Что должно быть на изображении | Требование |
| --- | --- | --- |
| `game/images/ui/tv/tv_news.png` · **План** | Кадр новостей академии или студия для уже готового спрайта ведущей. | Для просмотра телевизора в свободном режиме. Текст выводится поверх изображения внизу. |
| `game/images/ui/tv/tv_film.png` · **План** | Кадр внутриигрового фильма. | Оставить нижнюю часть спокойной для текста программы. |
| `game/images/ui/tv/tv_anime.png` · **План** | Кадр внутриигрового аниме. | Оставить нижнюю часть спокойной для текста программы. |
| `game/images/locations/dormitory_05_bathroom_wash_eyes.png` · **План** | Найра у раковины в душевых общежития № 5, смачивает глаза водой. | Отдельная иллюстрация для действия «Намочить глазки». Оставить место для реплики внизу. |

### Обложки книг

Четыре прозрачных PNG 384 × 512 px (3:4) низкого приоритета для стартовой книжной полки. Показываются в списке книг. Названия выводит интерфейс, а обложки различаются цветом или рисунком.

| Путь от корня проекта | Что должно быть на изображении | Требование |
| --- | --- | --- |
| `game/images/ui/books/book_01.png` · **План** | Обложка первой стартовой книги. | Название выводит интерфейс. Четыре книги должны различаться в списке. |
| `game/images/ui/books/book_02.png` · **План** | Обложка второй стартовой книги. | Тот же формат и ракурс, что у первой. |
| `game/images/ui/books/book_03.png` · **План** | Обложка третьей стартовой книги. | Тот же формат и ракурс, что у первой. |
| `game/images/ui/books/book_04.png` · **План** | Обложка четвёртой стартовой книги. | Тот же формат и ракурс, что у первой. |

### Игра с Момо в три миски

В игре уже есть текстовый выбор из трёх мисок и результат. Экспорт 512 × 512 px (1:1), прозрачный PNG, низкий приоритет. Для показа самих мисок предлагаются следующие файлы.

| Путь от корня проекта | Что должно быть на изображении | Требование |
| --- | --- | --- |
| `game/images/ui/minigames/cookie_bowl_covered.png` · **План** | Перевёрнутая миска, скрывающая место под ней. | Один PNG с прозрачным фоном для всех трёх кликабельных позиций. До выбора позиции выглядят одинаково. |
| `game/images/ui/minigames/cookie_bowl_empty.png` · **План** | Поднятая миска, под которой пусто. | Прозрачный PNG. Тот же холст и якорь, что у закрытого состояния. |
| `game/images/ui/minigames/cookie_bowl_revealed.png` · **План** | Поднятая миска с видимым печеньем под ней. | Прозрачный PNG. Тот же холст и якорь, что у закрытого состояния. |

## Святая Аурелия и канализация академии

Дневные кадры Аурелии лежат в `game/images/characters/aurelia/sprites/`. До появления специальных кадров сценарий использует базовые позы.

| Файл | Сцена |
| --- | --- |
| `aurelia_healing.png` | Бесплатное исцеление Найры. |
| `aurelia_praying.png` | Молитва и разговор о вере. |
| `aurelia_devout.png` | Воодушевлённый рассказ о Свете. |
| `aurelia_holding_food_basket.png` | Сбор еды для приюта. |
| `aurelia_sad.png` | Известие об исчезновении девочки и возвращение после поисков. |
| `aurelia_relieved.png` | Возвращение игрушки, когда девочка в безопасности. |
| `game/images/characters/sewer_weaver/sprites/sewer_weaver_neutral.png` | Облик босса с человеческим торсом и паучьими лапами. |
| `game/images/locations/sewer_corridor.png` | Кирпичный коридор канализации с боковым стоком. |
| `game/images/locations/sewer_weaver_nest.png` | Каменная камера босса с решёткой и паутиной. |
| `game/images/items/small/gear_quiet_prayer.png` | Иконка Венца тихой молитвы. |

## Приложение. Звуки взлома замков

Все файлы в `game/audio/sfx/lockpicking/`. Взлом работает по визуальным подсказкам, пока эти звуки отсутствуют.

| Имя файла | Событие |
| --- | --- |
| `game/audio/sfx/lockpicking/lockpick_hint.ogg` | Тихий металлический звук рядом с подходящим углом. |
| `game/audio/sfx/lockpicking/lock_turn.ogg` | Начало поворота сердцевины. |
| `game/audio/sfx/lockpicking/lockpick_success.ogg` | Успешный щелчок одного этапа. |
| `game/audio/sfx/lockpicking/lock_resistance.ogg` | Короткое сопротивление механизма. |
| `game/audio/sfx/lockpicking/lockpick_break.ogg` | Поломка отмычки. |
| `game/audio/sfx/lockpicking/lockpick_replace.ogg` | Установка новой отмычки. |
| `game/audio/sfx/lockpicking/lock_open.ogg` | Финальное открытие замка. |

### Академия и Момо
- Момо — отсутствует кадр радости `game/images/characters/momo/sprites/momo_happy.webp`. Отдельная поза very_happy уже есть.
- Для разговора с Айронклад нужен `game/images/ui/actions/ironclad_talk.webp`. Рисунок ironclad_visit используется для работы у наковальни.

### Бой у ручья
- Для миниатюр нужны WebP или PNG в `game/images/ui/combat/stats/` (atk, def, spd, matk, mdef, eva) и `effects/` (bleed, freeze, poison, burn, slow, web, shock, armor_break, stun, blind, fear, rally, guard, evade, barrier, hp, mp, ключи характеристик талантов и tonic_*). До поставки используется фиолетовый вопрос.
- В `images/characters/<id>/sprites/combat/` ожидаются <id>_combat и варианты с суффиксами attack, fast_attack, heavy_attack, cast_magic, heal, skill, buff, defend, dodge, hurt, defeated, stunned, frozen, webbed, paralyzed, burning, poisoned, fear, confused, debuff. Образец — Момо.

### Логово пауков и общежитие
- Малая графика предметов в `images/items/small/` с расширением WebP — gear_guild_torch, gear_guild_guard, gear_guild_fists, gear_arachnid_buckler, gear_arachnid_vest, gear_arachnid_boots, queen_eye.
- Для иконок боя см. выше. Для критического удара используется суффикс critical.
- Новые противники — silk_spider и forest_queen, путь `images/characters/<id>/sprites/combat/<id>_combat.webp`. Кнопки леса в `images/ui/actions/` — web_nest и guild_forest_edge.
- Для отдельной иллюстрации утреннего душа зарезервирована сцена web_morning. Пока используется фон душевой.
