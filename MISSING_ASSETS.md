# Недостающая графика Unlucky Dungeon Adventure Academy

Сверка от 16 декабря 2026 года по файлам игры и каталогам Ren’Py 8.5.3. В списке **343 пути к недостающим изображениям**, включая будущие ресурсы. **План** означает, что картинку предстоит подключить. Пути указаны от корня проекта.

Для первого прохода возьмите боевые спрайты трёх союзников, фоны текущих боёв и портреты врагов. Размеры и требования приведены рядом с путями.

| Раздел | Путей |
| --- | ---: |
| [Бой и союзники](#бой-и-союзники) | 7 |
| [Враги и энциклопедия](#враги-и-энциклопедия) | 44 |
| [Персонажи и диалоги](#персонажи-и-диалоги) | 40 |
| [Интерфейс, карта и задания](#интерфейс-карта-и-задания) | 28 |
| [Кухня и инвентарь](#кухня-и-инвентарь) | 34 |
| [Кузня, экипировка и материалы](#кузня-экипировка-и-материалы) | 150 |
| [Фоны и подземелья](#фоны-и-подземелья) | 29 |
| [Иллюстрации и мини-игры](#иллюстрации-и-мини-игры) | 11 |

Игровые задачи ведутся в [общем чек-листе](docs/udaa_daily_routine.md).

## Бой и союзники

### Боевые спрайты Найры

Основной полнофигурный спрайт Найры уже есть. [Текущий PNG 1024 × 1536 px](game/images/characters/nyra/sprites/combat/nyra_combat.png). Квадратная версия по тому же пути остаётся возможным обновлением. Для новых поз сохраняйте точку опоры базового кадра.

PNG на прозрачном фоне. Для вариантов сохранять размер холста, масштаб, направление взгляда и положение точки опоры.

### Квадратные боевые спрайты союзников

Прозрачные PNG 1024 × 1024 px. Фигура целиком на общей линии опоры. Между кадрами сохраняй масштаб персонажа и прозрачные поля.

Союзники смотрят вправо. Момо использует нейтральный спрайт. Для Аурелии и Айронклад игра выводит инициалы, пока подходящего изображения нет.

| Путь от корня проекта | Боевая поза | Приоритет |
| --- | --- | --- |
| `game/images/characters/momo/sprites/combat/momo_combat.png` | Момо в лёгкой стойке разведчицы, с розовыми деталями костюма и узнаваемыми ушами. | Высокий |
| `game/images/characters/aurelia/sprites/combat/aurelia_combat.png` | Аурелия в стойке паладина, с белым плащом и читаемым силуэтом. Щит оставляет лицо открытым. | Высокий |
| `game/images/characters/ironclad/sprites/combat/ironclad_combat.png` | Айронклад в устойчивой стойке, видны молот, наплечники и ступни. | Высокий |

## Враги и энциклопедия

Для 19 противников нужны 15 боевых спрайтов и 19 портретов. У четырёх из них уже есть базовая боевая графика.

- **Боевой спрайт.** Прозрачный PNG 1024 × 1024 px (1:1) с одним существом целиком, без декораций, надписей и рамки. Стиль существующих спрайтов игры — фэнтези-иллюстрация с выразительным силуэтом, чёткими контурами и умеренной детализацией. Для наземных существ держи ступни или нижний край тела у нижней границы. Игра вписывает рисунок в область 515 × 590 px. Приоритет высокий для проверки плотного состава в новом боевом UI. До добавления используются существующие заглушки.
- **Портрет.** Квадратный прозрачный PNG 384 × 384 px (1:1) для энциклопедии и очереди ходов. Сохраняй окраску и формы боевого спрайта. Размещай голову или основной силуэт по центру, оставляя запас по краям. Приоритет средний. До добавления очередь использует первые буквы имени.

### Боевые спрайты и портреты

#### Мимик

Раскрытый оживший сундук из тёмного дерева с потёртыми латунными уголками. Крышка служит верхней челюстью, изнутри видны два ряда неровных зубов и короткий бордовый язык. Замочная скважина и петли хорошо читаются в силуэте. Для портрета покажи пасть, замок и один угол крышки.

| Путь от корня проекта | Кадр |
| --- | --- |
| `game/images/characters/cave_mimic/sprites/combat/cave_mimic_combat.png` | Весь противник в боевой стойке. |
| `game/images/ui/encyclopedia/cave_mimic.png` | Крупный план для портрета. |

Для показа мимика в комнате пещеры загрузчик также ищет `game/images/characters/cave_mimic/sprites/cave_mimic_neutral.png`. Для этого кадра можно использовать ту же иллюстрацию, что для боя.

#### Ядовитый паук

Приземистый паук с восемью длинными лапами, матовым угольным панцирем и грушевидным брюшком. Спереди четыре янтарных глаза и широкие хелицеры с каплями зеленоватого яда. В стойке передняя пара лап поднята, остальные упираются в землю. Для портрета оставь голову, передние лапы и край брюшка.

| Путь от корня проекта | Кадр |
| --- | --- |
| `game/images/characters/venom_spider/sprites/combat/venom_spider_combat.png` | Весь противник в боевой стойке. |
| `game/images/ui/encyclopedia/venom_spider.png` | Крупный план для портрета. |

#### Угольная ящерица

Низкая четырёхлапая ящерица с длинным хвостом и сухой серой чешуёй, похожей на обгоревшую кору. Вдоль хребта тлеют мелкие оранжевые щели, подбородок припорошен сажей. Для портрета покажи узкую морду и первые тлеющие щитки.

| Путь от корня проекта | Кадр |
| --- | --- |
| `game/images/characters/ember_lizard/sprites/combat/ember_lizard_combat.png` | Весь противник в боевой стойке. |
| `game/images/ui/encyclopedia/ember_lizard.png` | Крупный план для портрета. |

#### Сумеречный мотылёк

Мохнатое светло-лиловое тело, два перистых усика и широкие серповидные крылья цвета индиго. На концах крыльев серебристые глазчатые пятна, вдоль нижней кромки несколько частиц холодной пыльцы. В портрете сохрани усики и симметричные пятна.

| Путь от корня проекта | Кадр |
| --- | --- |
| `game/images/characters/cave_moth/sprites/combat/cave_moth_combat.png` | Весь противник в боевой стойке. |
| `game/images/ui/encyclopedia/cave_moth.png` | Крупный план для портрета. |

#### Моховой слизень

Длинный тёмно-оливковый моллюск с плоской подошвой и двумя длинными щупальцами с глазами. Спину покрывают мягкие подушки мха, маленькие папоротники и участки влажной кожи между ними. Для портрета покажи щупальца и переднюю часть мшистой спины.

| Путь от корня проекта | Кадр |
| --- | --- |
| `game/images/characters/moss_slug/sprites/combat/moss_slug_combat.png` | Весь противник в боевой стойке. |
| `game/images/ui/encyclopedia/moss_slug.png` | Крупный план для портрета. |

#### Серый падальщик

Крупная худая пещерная крыса с вздыбленной серой шерстью, тёмной полосой по хребту и длинным голым хвостом. Одно ухо надорвано, выступают жёлтые резцы и светлые усы. Низкая настороженная стойка. Для портрета выдели морду, уши и резцы.

| Путь от корня проекта | Кадр |
| --- | --- |
| `game/images/characters/cave_rat/sprites/combat/cave_rat_combat.png` | Весь противник в боевой стойке. |
| `game/images/ui/encyclopedia/cave_rat.png` | Крупный план для портрета. |

#### Корневик

Коренастое существо из переплетённых корней. Две руки заканчиваются короткими развилками веток, ноги образованы узловатыми корнями. В трещине берестяной маски видны янтарные глаза, на плече два бледных листа. Для портрета покажи лицо из коры и переплетение корней вокруг шеи.

| Путь от корня проекта | Кадр |
| --- | --- |
| `game/images/characters/rootling/sprites/combat/rootling_combat.png` | Весь противник в боевой стойке. |
| `game/images/ui/encyclopedia/rootling.png` | Крупный план для портрета. |

#### Морозный ползун

Плоский ползун на шести коротких лапах. Вытянутый сегментированный панцирь светло-синий, края покрыты белым инеем. Над пастью две бледно-голубые точки глаз, на загнутом хвосте ледяные пластинки. Для портрета возьми голову и несколько сегментов хребта.

| Путь от корня проекта | Кадр |
| --- | --- |
| `game/images/characters/frost_crawler/sprites/combat/frost_crawler_combat.png` | Весь противник в боевой стойке. |
| `game/images/ui/encyclopedia/frost_crawler.png` | Крупный план для портрета. |

#### Хрустальный краб

Тяжёлый краб с округлым бирюзовым панцирем, тёмными суставами и кварцевыми кристаллами на спине. Одна клешня заметно крупнее другой. Покажи её целиком, отдельно от корпуса, чтобы цель атаки хорошо читалась. Для портрета включи глаза на стебельках и крупную клешню.

| Путь от корня проекта | Кадр |
| --- | --- |
| `game/images/characters/crystal_crab/sprites/combat/crystal_crab_combat.png` | Весь противник в боевой стойке. |
| `game/images/ui/encyclopedia/crystal_crab.png` | Крупный план для портрета. |

#### Манный светляк

Парящий светляк с небольшим полупрозрачным телом, двумя парами тонких крыльев и ярким голубым ядром внутри брюшка. Свет сосредоточен вокруг тела, снизу тянется короткий след из частиц. Для портрета сохрани ядро и узнаваемый силуэт крыльев.

| Путь от корня проекта | Кадр |
| --- | --- |
| `game/images/characters/mana_wisp/sprites/combat/mana_wisp_combat.png` | Весь противник в боевой стойке. |
| `game/images/ui/encyclopedia/mana_wisp.png` | Крупный план для портрета. |

#### Споровик

Ходячий гриб с широкой тёмно-бордовой шляпкой, бежевой волокнистой ножкой и короткими конечностями из грибницы. Под краем шляпки видны светлые пластинки и два бледных глаза. Вокруг края несколько зелёных спор. Для портрета покажи шляпку и лицо под ней.

| Путь от корня проекта | Кадр |
| --- | --- |
| `game/images/characters/sporecap/sprites/combat/sporecap_combat.png` | Весь противник в боевой стойке. |
| `game/images/ui/encyclopedia/sporecap.png` | Крупный план для портрета. |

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

#### Теневой охотник

Худой четвероногий хищник с графитовой шерстью, высокими лопатками и длинным хвостом. Передние лапы заканчиваются плоскими когтями цвета обсидиана, будто лезвиями, а узкие глаза светятся холодным сиреневым. Для портрета включи морду и одну вынесенную вперёд лапу.

| Путь от корня проекта | Кадр |
| --- | --- |
| `game/images/characters/blade_stalker/sprites/combat/blade_stalker_combat.png` | Весь противник в боевой стойке. |
| `game/images/ui/encyclopedia/blade_stalker.png` | Крупный план для портрета. |

#### Кислотная многоножка

Удлинённое тело изгибается дугой, тёмные сегменты разделены тонкими жёлто-зелёными полосами. У головы две изогнутые челюсти и капля кислоты. Одна передняя ходильная нога крупнее соседних и отделена от них просветом. Для портрета покажи голову, челюсти и первые сегменты.

| Путь от корня проекта | Кадр |
| --- | --- |
| `game/images/characters/acid_centipede/sprites/combat/acid_centipede_combat.png` | Весь противник в боевой стойке. |
| `game/images/ui/encyclopedia/acid_centipede.png` | Крупный план для портрета. |

### Портреты врагов с готовыми спрайтами

#### Слизень

Низкий полупрозрачный бирюзовый купол с широкой растёкшейся подошвой, двумя овальными тёмными глазами, светлыми бликами и мелкими пузырьками внутри.

[Готовый боевой спрайт для референса](game/images/characters/slime/sprites/slime_neutral.png).

| Путь от корня проекта | Кадр |
| --- | --- |
| `game/images/ui/encyclopedia/slime.png` | Крупный план для портрета. |

#### Пещерный жук

Тёмно-синие гладкие надкрылья с фиолетовыми кристаллами на спине, сегментированные усики, крупные фиолетовые глаза и две широкие челюсти. В портрете хорошо читаются голова и передняя часть панциря.

[Готовый боевой спрайт для референса](game/images/characters/cave_beetle/sprites/cave_beetle_neutral.png).

| Путь от корня проекта | Кадр |
| --- | --- |
| `game/images/ui/encyclopedia/beetle.png` | Крупный план для портрета. |

#### Пещерная летучая мышь

Фиолетовая шерсть, светлый пушистый воротник, крупные заострённые уши, маленькие клыки и сиреневые перепонки крыльев. В квадратном портрете покажи морду, уши и основания крыльев.

[Готовый боевой спрайт для референса](game/images/characters/cave_bat/sprites/cave_bat_neutral.png).

| Путь от корня проекта | Кадр |
| --- | --- |
| `game/images/ui/encyclopedia/cave_bat.png` | Крупный план для портрета. |

#### Каменный страж

Крупные серо-фиолетовые валуны, массивные кулаки, аметистовые кристаллы, зелёный плющ и светящаяся спиральная руна на груди. Для портрета возьми каменное лицо с фиолетовыми глазами, плечи и край руны.

[Готовый боевой спрайт для референса](game/images/characters/stone_guardian/sprites/stone_guardian_neutral.png).

| Путь от корня проекта | Кадр |
| --- | --- |
| `game/images/ui/encyclopedia/stone_guardian.png` | Крупный план для портрета. |

### Дополнительные боевые позы

**План.** Этим позам потребуется подключение в Ren’Py. Для каждой позы используй нейтральный спрайт того же врага как референс. Сохраняй размер холста, ракурс, масштаб и точку опоры. Для летучей мыши сохраняй положение корпуса на холсте 1330 × 1330 px.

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

У мыши полный цикл ожидания. Крылья вверх → нейтральный кадр → крылья вниз → нейтральный кадр. Все три PNG используют холст 1330 × 1330 px. ATL выравнивает нижнюю фазу по положению корпуса. [Папка спрайтов мыши](game/images/characters/cave_bat/sprites/).

У Стража есть нейтральный спрайт, тяжёлый удар, сломанная рука и слой для низкого HP. Дополнительный кадр замаха из таблицы выше показывает подготовку к удару. [Папка спрайтов Стража](game/images/characters/stone_guardian/sprites/).

## Персонажи и диалоги

### Сюжетные спрайты

Прозрачные PNG. Существующий загрузчик ищет `<персонаж>_<эмоция>.png` в папке `sprites/` персонажа и её подпапках, вписывает рисунок в область 960 × 1020 px и выравнивает по нижнему краю. Сохраняйте масштаб и якорь относительно нейтрального спрайта того же персонажа. По умолчанию загрузчик отражает спрайты собеседников по горизонтали.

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

#### Момо

| Путь от корня проекта | Поза или выражение |
| --- | --- |
| `game/images/characters/momo/sprites/momo_very_happy.png` | Очень радостное выражение для первой встречи в холле. |
| `game/images/characters/momo/sprites/momo_waving.png` | Машет рукой при встрече или на прощание. |
| `game/images/characters/momo/sprites/momo_worried.png` | Встревоженное выражение. |

#### Аурелия, инструктор и торговец

| Путь от корня проекта | Поза и требование |
| --- | --- |
| `game/images/characters/aurelia/sprites/aurelia_neutral.png` | Аурелия стоит в полный рост в спокойной позе, слегка смущённо улыбается. Белый плащ на плечах, в руках закрытый конспект. Спрайт используется в комнате отдыха. |
| `game/images/characters/aurelia/sprites/aurelia_seated.png` · **План** | Аурелия сидит за обеденным столом с чашкой, улыбается немного смущённо. Белый плащ лежит у неё на руке. Позу можно подключить для знакомства и разговора за столом. |
| `game/images/characters/instructor/sprites/instructor_neutral.png` · **План** | Преподаватель академии в спокойной объясняющей позе. Один спрайт должен подходить для ориентирования, основ магии, монстроведения и инструктажа на площадке. |
| `game/images/characters/merchant/sprites/merchant_neutral.png` · **План** | Торговец академии в нейтральной позе для разговора о покупке зелий и продаже слизи. |

### Портреты NPC для диалогов и отряда

Квадратные прозрачные PNG с читаемым лицом в области 250 × 250 px справа. Стандартный загрузчик связывает имя `<id>.png` и папку персонажа с тегом его реплик.

| Путь от корня проекта | Что должно быть на изображении |
| --- | --- |
| `game/images/characters/momo/avatars/momo.png` | Лицо Момо с открытой дружелюбной улыбкой. |
| `game/images/characters/director/avatars/director.png` | Портрет директора для деловых и дружелюбных реплик в кабинете. |
| `game/images/characters/tv_presenter/avatars/tv_presenter.png` | Портрет ведущей, совпадающий с её обликом в прологе. |
| `game/images/characters/instructor/avatars/instructor.png` | Портрет преподавателя для занятий и инструктажа. |
| `game/images/characters/merchant/avatars/merchant.png` | Портрет торговца академии для реплик в магазине. |
| `game/images/characters/aurelia/avatars/aurelia.png` | Доброжелательная Аурелия Фоксблейд с чуть смущённой улыбкой, как при знакомстве в столовой. |
| `game/images/characters/ironclad/avatars/ironclad.png` | Лицо и наплечники Айронклад по центру. Квадрат 384 × 384 px для диалогов, карточки бойца и очереди ходов. |

## Интерфейс, карта и задания

### Задания академии

| Путь от корня проекта | Формат и размер | Что нарисовать |
| --- | --- | --- |
| `game/images/ui/quests/board.png` | Прозрачный PNG 256 × 256 px | Деревянная академическая доска с листком приказа. Иконка рядом с названием выбранного задания. |
| `game/images/ui/quests/tracked.png` | Прозрачный PNG 128 × 128 px | Контрастная закладка или метка отслеживания. Иконка рядом с названием активного задания. |

### Значок Каменного стража на карте

| Путь от корня проекта | Кадр |
| --- | --- |
| `game/images/ui/starter_cave/boss.png` | Каменная маска Стража в форме ромба с парой ярких фиолетовых глаз. Прозрачный PNG, силуэт должен читаться в области 34 × 34 px. |

### Карточки подземелий

В карточках Учебного подземелья и Начальной пещеры уже используются фоны входов. Следующие рисунки предлагаются для двух закрытых карточек и кнопки ожидания. Рамку, подпись и замок рисует интерфейс.

| Путь от корня проекта | Что нарисовать |
| --- | --- |
| `game/images/ui/dungeons/toxic_dungeon.png` · **План** | Квадратный кадр входа с зелёной дымкой и тёмным камнем. |
| `game/images/ui/dungeons/lava_dungeon.png` · **План** | Квадратный кадр вулканического входа со свечением в разломах. |
| `game/images/ui/dungeons/wait_until_noon.png` | Квадратная прозрачная иконка часов. Сейчас на кнопке текст «12:00». |

### Панель заданий и действия академии

Прозрачные PNG 256 × 256 px. Оставьте одинаковые отступы вокруг рисунка. Подпись и рамку выводит интерфейс. Для кнопки ожидания используется путь из раздела карточек подземелий.

| Путь от корня проекта | Что нарисовать |
| --- | --- |
| `game/images/ui/hud/hud_quests.png` | Журнал или свиток заданий для верхней панели. |
| `game/images/ui/hud/hud_quests_hover.png` | Подсвеченный кадр той же иконки. |
| `game/images/ui/academy/room_bed.png` | Кровать Найры с подушкой. |
| `game/images/ui/academy/room_computer.png` | Монитор с открытой энциклопедией. |
| `game/images/ui/academy/room_bookshelf.png` | Несколько книг на полке. |
| `game/images/ui/academy/kitchen_counter.png` | Кухонный столик с доской и ножом. |
| `game/images/ui/academy/academy_timetable_open.png` | Лист расписания с сеткой уроков. |
| `game/images/ui/academy/academy_visit_lesson.png` | Раскрытая учебная тетрадь. |
| `game/images/ui/academy/academy_short_break.png` | Звонок на перемену. |
| `game/images/ui/academy/expedition_trade.png` | Дорожная сумка и монеты. |
| `game/images/ui/academy/academy_trade.png` | Прилавок и мешочек монет. |
| `game/images/ui/academy/academy_order.png` | Доска с прикреплёнными объявлениями. Используется в главном корпусе и на площади. |
| `game/images/ui/academy/ironclad_visit.png` | Молот и наковальня Айронклад. |
| `game/images/ui/academy/academy_use_alchemy.png` | Алхимическая колба и ступка. |
| `game/images/ui/academy/academy_lunch_buy.png` | Поднос с едой и монета. |
| `game/images/ui/academy/academy_lunch_sit.png` | Стол со стулом. |
| `game/images/ui/academy/academy_lunch_wait.png` | Песочные часы до начала занятия. |
| `game/images/ui/academy/training_briefing.png` | Свиток с картой тренировочной площадки. |
| `game/images/ui/academy/training_claim.png` | Мешочек с добычей учебного подземелья. |
| `game/images/ui/academy/starter_cave_claim.png` | Ящик с добычей из Начальной пещеры. |
| `game/images/ui/academy/momo_visit.png` | Портрет Момо для разговора. |
| `game/images/ui/academy/aurelia_visit.png` | Портрет Аурелии для разговора. |

### Графика, которую уже использует игра

На месте 87 из 253 иконок предметов, включая недавно добавленные ингредиенты и блюда. Остальные 166 перечислены в разделах кухни, экипировки и материалов. У энциклопедии есть монитор, поиск и обе звезды знаний. Иконки диалога, основных боевых команд, осмотра, замка, жил и находок в Начальной пещере на месте. Сундук голема использует рисунок сундука Стража. Комната Найры использует готовые дневной, вечерний и ночной фоны. Для обычных проходов в пещере уже есть восемь шаблонов, дополнительные варианты с номерами остаются необязательными.

## Кухня и инвентарь

### Элементы интерфейса

Прозрачные PNG. Иконки продуктов перечислены ниже. Для мастерства используются готовые активная и пустая звёзды энциклопедии.

| Путь от корня проекта | Размер | Назначение и вид | Приоритет |
| --- | --- | --- | --- |
| `game/images/ui/kitchen/pot.png` | 1024 × 1024 | Кастрюля с крышкой и видимыми ручками, ракурс три четверти. | Высокий |
| `game/images/ui/kitchen/station.png` | 1024 × 1024 | Кухонная столешница с местом для кастрюли в центре. | Высокий |
| `game/images/ui/kitchen/recipes.png` | 256 × 256 | Открытая книга с закладкой, кнопка рецептов. | Средний |
| `game/images/ui/kitchen/buy.png` | 256 × 256 | Монеты и корзинка, кнопка покупки ингредиентов. | Средний |
| `game/images/ui/inventory/tab_resources.png` | 256 × 256 | Материалы и припасы | Средний |
| `game/images/ui/inventory/tab_equipment.png` | 256 × 256 | Доспех | Средний |
| `game/images/ui/inventory/tab_quest.png` | 256 × 256 | Свиток задания | Средний |
| `game/images/ui/inventory/tab_keys.png` | 256 × 256 | Связка ключей | Средний |
| `game/images/ui/inventory/sort_name.png` | 256 × 256 | Сортировка по алфавиту | Средний |
| `game/images/ui/inventory/sort_price.png` | 256 × 256 | Монета | Средний |
| `game/images/ui/inventory/sort_quantity.png` | 256 × 256 | Три предмета в стопке | Средний |
| `game/images/ui/inventory/sort_ascending.png` | 256 × 256 | Стрелка вверх | Средний |
| `game/images/ui/inventory/sort_descending.png` | 256 × 256 | Стрелка вниз | Средний |

### Ингредиенты

| Путь от корня проекта | Внешний вид |
| --- | --- |
| `game/images/items/small/cooked_chicken.png` | Нарезанная отварная курица на маленькой тарелке. |

### Готовые блюда

| Путь от корня проекта | Внешний вид |
| --- | --- |
| `game/images/items/small/trail_sandwich.png` | Походный бутерброд с сыром и солёным огурцом. |
| `game/images/items/small/plum_compote.png` | Стакан красно-фиолетового компота с дольками сливы. |
| `game/images/items/small/mint_lemonade.png` | Стакан светлого лимонада с мятой и лимоном. |
| `game/images/items/small/berry_dessert.png` | Десерт в стакане с клубникой и молочным кремом. |
| `game/images/items/small/strawberry_pancakes.png` | Стопка блинчиков с половинками клубники. |
| `game/images/items/small/cabbage_stew.png` | Тушёная капуста с морковью в томатном соусе. |
| `game/images/items/small/pepper_chicken.png` | Курица с красным перцем и луком на тарелке. |
| `game/images/items/small/rosemary_potatoes.png` | Румяные картофельные дольки с розмарином. |
| `game/images/items/small/cheese_flatbread.png` | Круглая лепёшка с подрумяненным сыром. |

### Новые блюда и свитки

| Путь от корня проекта | Внешний вид |
| --- | --- |
| `game/images/items/small/kitchen_recipe_scroll.png` | Свёрнутый кухонный рецепт с бечёвкой и маленьким знаком ложки на печати. |
| `game/images/items/small/apple_oat_crumble.png` | Печёные яблоки под румяной овсяной крошкой в керамической форме. |
| `game/images/items/small/pear_walnut_salad.png` | Ломтики груши, сыр и грецкие орехи на светлой тарелке. |
| `game/images/items/small/forest_cream_soup.png` | Миска сливочного супа с грибами и каплями сливок. |
| `game/images/items/small/chickpea_chowder.png` | Густая томатная похлёбка с нутом, картофелем и розмарином. |
| `game/images/items/small/hunter_pita.png` | Сложенная лепёшка с курицей, огурцом и перцем. |
| `game/images/items/small/lemon_fish_salad.png` | Копчёная рыба, свежий огурец и лимон на тарелке. |
| `game/images/items/small/blueberry_curd.png` | Крем с черникой в стеклянном стаканчике. |
| `game/images/items/small/plum_cheese_toast.png` | Тост с сыром, ломтиками сливы и струйкой мёда. |
| `game/images/items/small/tomato_flatbread.png` | Круглая лепёшка с томатной пастой, сыром и розмарином. |
| `game/images/items/small/berry_herbal_tea.png` | Чашка ягодного чая с лимоном и веточкой мяты. |

## Кузня, экипировка и материалы

Указанные пути уже подключены в игре. Иконки нужны квадратные, с прозрачным фоном и без надписей или рамок. Длинные предметы можно расположить по диагонали.

### Помещения и Айронклад

| Путь от корня проекта | Что нарисовать |
| --- | --- |
| `game/images/locations/academy_workshop_hall.png` | Холл мастерских в нижнем этаже академии. Лестница вверх и две различимые двери, одна к горну, другая к алхимии. Широкий фон 16:9. |
| `game/images/locations/academy_forge.png` | Каменная академическая кузня с горном, наковальней и стойкой инструментов. Справа оставить место для спрайта преподавателя. Широкий фон 16:9. |
| `game/images/locations/academy_alchemy.png` | Алхимическая аудитория со столом, сосудами и вытяжкой. Широкий фон 16:9. |
| `game/images/ui/forge/forge_timing_background.png` | Крупный план рабочего места кузнеца с тёмной спокойной областью в центре для отметок ударов. Вписывается в окно 2250 × 1140 px. |
| `game/images/characters/ironclad/sprites/ironclad_neutral.png` | Мускулистая девушка-кенгуру, взрослая преподавательница кузнечного дела. Крепкая стойка, рабочий фартук и закатанные рукава. Полнофигурный спрайт на прозрачном фоне. |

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

**План.** Фоны для будущих тематических наборов. Рекомендуемый исходный размер — 1672 × 941 px, при выводе Ren’Py вписывает фон в 2560 × 1440 px. Для одного набора используйте общий ракурс, одинаковый масштаб стен и положение проёмов. Направления считаются относительно камеры. Выход назад находится за камерой. Оставляйте место для Найры слева, карты по центру и меню действий справа.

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

**План.** Иллюстрации для свободного режима. Телепередача из пролога уже использует фон комнаты и готовый спрайт ведущей. Здесь перечислены кадры для будущего просмотра телевизора в свободном режиме и отдельная иллюстрация для душевых.

| Путь от корня проекта | Что должно быть на изображении | Требование |
| --- | --- | --- |
| `game/images/ui/tv/tv_news.png` · **План** | Кадр новостей академии или студия для уже готового спрайта ведущей. | Для просмотра телевизора в свободном режиме. Текст выводится поверх изображения внизу. |
| `game/images/ui/tv/tv_film.png` · **План** | Кадр внутриигрового фильма. | Оставить нижнюю часть спокойной для текста программы. |
| `game/images/ui/tv/tv_anime.png` · **План** | Кадр внутриигрового аниме. | Оставить нижнюю часть спокойной для текста программы. |
| `game/images/locations/dormitory_05_bathroom_wash_eyes.png` · **План** | Найра у раковины в душевых общежития № 5, смачивает глаза водой. | Отдельная иллюстрация для действия «Намочить глазки». Оставить место для реплики внизу. |

### Обложки книг

Четыре реквизитных изображения для стартовой книжной полки. Показываются в списке книг. Названия выводит интерфейс, а обложки различаются цветом или рисунком.

| Путь от корня проекта | Что должно быть на изображении | Требование |
| --- | --- | --- |
| `game/images/ui/books/book_01.png` · **План** | Обложка первой стартовой книги. | Название выводит интерфейс. Четыре книги должны различаться в списке. |
| `game/images/ui/books/book_02.png` · **План** | Обложка второй стартовой книги. | Тот же формат и ракурс, что у первой. |
| `game/images/ui/books/book_03.png` · **План** | Обложка третьей стартовой книги. | Тот же формат и ракурс, что у первой. |
| `game/images/ui/books/book_04.png` · **План** | Обложка четвёртой стартовой книги. | Тот же формат и ракурс, что у первой. |

### Игра с Момо в три миски

В игре уже есть текстовый выбор из трёх мисок и результат. Для показа самих мисок предлагаются следующие файлы.

| Путь от корня проекта | Что должно быть на изображении | Требование |
| --- | --- | --- |
| `game/images/ui/minigames/cookie_bowl_covered.png` · **План** | Перевёрнутая миска, скрывающая место под ней. | Один PNG с прозрачным фоном для всех трёх кликабельных позиций. До выбора позиции выглядят одинаково. |
| `game/images/ui/minigames/cookie_bowl_empty.png` · **План** | Поднятая миска, под которой пусто. | Прозрачный PNG. Тот же холст и якорь, что у закрытого состояния. |
| `game/images/ui/minigames/cookie_bowl_revealed.png` · **План** | Поднятая миска с видимым печеньем под ней. | Прозрачный PNG. Тот же холст и якорь, что у закрытого состояния. |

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
