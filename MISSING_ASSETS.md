# Недостающая графика игры

Пометка **Предложено** означает, что имя файла ещё не закреплено в Ren’Py. Для таких файлов потребуется подключение к соответствующей сцене или экрану.

## Фоны

Рекомендуемый исходный размер — 1672 × 941 px, как у готовых фонов локаций. Игра вписывает фоны в экран 2560 × 1440 px. Для локации достаточно одного базового PNG. Дополнительное освещение можно положить рядом, добавив к имени суффикс `_morning`, `_day`, `_noon`, `_evening` или `_night`.

### Начальная пещера

| Путь от корня проекта | Что должно быть на изображении | Требование |
| --- | --- | --- |
| `game/images/locations/starter_cave_entrance.png` | Безопасный вход в пещеру, лестница или ворота к площадке. | Полноэкранный фон. Слева место для Найры, в центре для карты, справа для меню. |
| `game/images/locations/starter_cave_ore_corridor.png` | Узкий каменный коридор с металлическими прожилками в стене. | Карта и меню отображают состояние жилы. Оставить место для них и для боевого спрайта справа. |
| `game/images/locations/starter_cave_guardian_hall.png` | Каменный зал мини-босса с просторной площадкой для боя. | Отдельный спрайт стража встаёт справа. |

### Наборы фонов для подземелий

Для всех наборов нужен общий ракурс от входа, одинаковые масштаб стен, линия пола и положение проёмов. Направления считаются относительно камеры. Выход назад находится за камерой. Открытые проёмы должны отчётливо читаться. Там, где прохода нет, рисуйте сплошную стену. Оставляйте место для спрайта слева, карты по центру и действий справа.

Имя сочетает тип подземелья и набор открытых направлений. Одинаковые суффиксы во всех темах позволяют выбирать фон по схеме комнаты. У учебного подземелья уже заданы пути `plain_forward.png`, `plain_right.png` и `plain_left.png`.

#### Обычное каменное подземелье

Серо-бурый камень, естественные трещины и тёплый свет факелов.

| Путь от корня проекта | Проходы |
| --- | --- |
| `game/images/locations/dungeons/plain_dead_end.png` · **Предложено** | Тупик, выход за камерой. |
| `game/images/locations/dungeons/plain_forward.png` | Проход по центру. |
| `game/images/locations/dungeons/plain_left.png` | Проход слева. |
| `game/images/locations/dungeons/plain_right.png` | Проход справа. |
| `game/images/locations/dungeons/plain_left_right.png` · **Предложено** | Проходы слева и справа. |
| `game/images/locations/dungeons/plain_forward_left.png` · **Предложено** | Проходы по центру и слева. |
| `game/images/locations/dungeons/plain_forward_right.png` · **Предложено** | Проходы по центру и справа. |
| `game/images/locations/dungeons/plain_forward_left_right.png` · **Предложено** | Проходы по центру, слева и справа. |

#### Кислотное подземелье

Тёмный камень, зелёные испарения и кислотные лужи по краям проходимого пола.

| Путь от корня проекта | Проходы |
| --- | --- |
| `game/images/locations/dungeons/acid_dead_end.png` · **Предложено** | Тупик, выход за камерой. |
| `game/images/locations/dungeons/acid_forward.png` · **Предложено** | Проход по центру. |
| `game/images/locations/dungeons/acid_left.png` · **Предложено** | Проход слева. |
| `game/images/locations/dungeons/acid_right.png` · **Предложено** | Проход справа. |
| `game/images/locations/dungeons/acid_left_right.png` · **Предложено** | Проходы слева и справа. |
| `game/images/locations/dungeons/acid_forward_left.png` · **Предложено** | Проходы по центру и слева. |
| `game/images/locations/dungeons/acid_forward_right.png` · **Предложено** | Проходы по центру и справа. |
| `game/images/locations/dungeons/acid_forward_left_right.png` · **Предложено** | Проходы по центру, слева и справа. |

#### Кристаллическое подземелье

Кристаллические жилы, холодные блики и свободный проход между друзами.

| Путь от корня проекта | Проходы |
| --- | --- |
| `game/images/locations/dungeons/crystal_dead_end.png` · **Предложено** | Тупик, выход за камерой. |
| `game/images/locations/dungeons/crystal_forward.png` · **Предложено** | Проход по центру. |
| `game/images/locations/dungeons/crystal_left.png` · **Предложено** | Проход слева. |
| `game/images/locations/dungeons/crystal_right.png` · **Предложено** | Проход справа. |
| `game/images/locations/dungeons/crystal_left_right.png` · **Предложено** | Проходы слева и справа. |
| `game/images/locations/dungeons/crystal_forward_left.png` · **Предложено** | Проходы по центру и слева. |
| `game/images/locations/dungeons/crystal_forward_right.png` · **Предложено** | Проходы по центру и справа. |
| `game/images/locations/dungeons/crystal_forward_left_right.png` · **Предложено** | Проходы по центру, слева и справа. |

#### Лавовое подземелье

Вулканический камень, лавовые потоки по краям и тёплая подсветка проёмов.

| Путь от корня проекта | Проходы |
| --- | --- |
| `game/images/locations/dungeons/lava_dead_end.png` · **Предложено** | Тупик, выход за камерой. |
| `game/images/locations/dungeons/lava_forward.png` · **Предложено** | Проход по центру. |
| `game/images/locations/dungeons/lava_left.png` · **Предложено** | Проход слева. |
| `game/images/locations/dungeons/lava_right.png` · **Предложено** | Проход справа. |
| `game/images/locations/dungeons/lava_left_right.png` · **Предложено** | Проходы слева и справа. |
| `game/images/locations/dungeons/lava_forward_left.png` · **Предложено** | Проходы по центру и слева. |
| `game/images/locations/dungeons/lava_forward_right.png` · **Предложено** | Проходы по центру и справа. |
| `game/images/locations/dungeons/lava_forward_left_right.png` · **Предложено** | Проходы по центру, слева и справа. |

### Иллюстрации к действиям из TODO

| Путь от корня проекта | Что должно быть на изображении | Требование |
| --- | --- | --- |
| `game/images/ui/tv/tv_news.png` · **Предложено** | Кадр новостей академии или студия для уже готового спрайта ведущей. | Для просмотра телевизора в свободном режиме. Текст выводится поверх изображения внизу. |
| `game/images/ui/tv/tv_film.png` · **Предложено** | Кадр внутриигрового фильма. | Оставить нижнюю часть спокойной для текста программы. |
| `game/images/ui/tv/tv_anime.png` · **Предложено** | Кадр внутриигрового аниме. | Оставить нижнюю часть спокойной для текста программы. |
| `game/images/locations/dormitory_05_bathroom_wash_eyes.png` · **Предложено** | Найра у раковины в душевых общежития № 5, смачивает глаза водой. | Отдельная иллюстрация для действия «Намочить глазки». Оставить место для реплики внизу. |

## Спрайты

Прозрачные PNG. Существующий загрузчик ищет `<персонаж>_<эмоция>.png` в папке `sprites/` персонажа и её подкаталогах, вписывает рисунок в область 960 × 1020 px и выравнивает по нижнему краю. Сохраняйте масштаб и якорь относительно нейтрального спрайта того же персонажа. Спрайты собеседников и монстров этот загрузчик отражает по горизонтали при выводе.

### Директор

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

### Момо

| Путь от корня проекта | Поза или выражение |
| --- | --- |
| `game/images/characters/momo/sprites/momo_affectionate.png` | Мягкая, дружеская улыбка. |
| `game/images/characters/momo/sprites/momo_awkward.png` | Неловко отводит взгляд. |
| `game/images/characters/momo/sprites/momo_celebrating.png` | Радостно вскидывает руки. |
| `game/images/characters/momo/sprites/momo_curious.png` | С любопытством наклоняет голову. Поза нужна в прологе, утром второго дня, на переменах и при знакомстве с Аурелией. |
| `game/images/characters/momo/sprites/momo_holding_cookie.png` | Держит печенье в руке. |
| `game/images/characters/momo/sprites/momo_holding_phone.png` | Держит телефон экраном к себе. |
| `game/images/characters/momo/sprites/momo_laughing.png` | Открыто смеётся. |
| `game/images/characters/momo/sprites/momo_offering_cookie.png` | Протягивает печенье Найре. |
| `game/images/characters/momo/sprites/momo_pointing.png` | Показывает направление или предмет во время экскурсии. |
| `game/images/characters/momo/sprites/momo_presenting.png` | Представляет комнату широким жестом. |
| `game/images/characters/momo/sprites/momo_proud.png` | Довольная собой, с гордой улыбкой. |
| `game/images/characters/momo/sprites/momo_showing_phone.png` | Поворачивает экран телефона к Найре. |
| `game/images/characters/momo/sprites/momo_smile.png` | Лёгкая повседневная улыбка. |
| `game/images/characters/momo/sprites/momo_surprised.png` | Широко раскрывает глаза от неожиданности. |
| `game/images/characters/momo/sprites/momo_teasing.png` | Лукавая улыбка, поддразнивает Найру. |
| `game/images/characters/momo/sprites/momo_thinking.png` | Задумчивое выражение, рука у подбородка. |
| `game/images/characters/momo/sprites/momo_very_happy.png` | Очень радостное выражение для первой встречи в холле. |
| `game/images/characters/momo/sprites/momo_waving.png` | Машет рукой при встрече или на прощание. |
| `game/images/characters/momo/sprites/momo_worried.png` | Встревоженное выражение. |

### Аурелия, инструктор и торговец

| Путь от корня проекта | Поза и требование |
| --- | --- |
| `game/images/characters/aurelia/sprites/aurelia_neutral.png` · **Предложено** | Аурелия сидит за обеденным столом с чашкой, улыбается немного смущённо. Белый плащ можно показать у неё на руке после того, как она освободила стул. Спрайт нужен для знакомства и разговора за столом. |
| `game/images/characters/instructor/sprites/instructor_neutral.png` · **Предложено** | Преподаватель академии в спокойной объясняющей позе. Один спрайт должен подходить для ориентирования, основ магии, монстроведения и инструктажа на площадке. |
| `game/images/characters/merchant/sprites/merchant_neutral.png` · **Предложено** | Торговец академии в нейтральной позе для разговора о покупке зелий и продаже слизи. |

### Монстры учебного подземелья

| Путь от корня проекта | Что должно быть на изображении |
| --- | --- |
| `game/images/characters/slime/sprites/slime_neutral.png` | Слизень целиком, у земли. Используется в бою и на демонстрации в классе на монстроведении. |
| `game/images/characters/cave_beetle/sprites/cave_beetle_neutral.png` | Пещерный жук целиком, в нейтральной боевой позе. |

### Монстры Начальной пещеры

| Путь от корня проекта | Что должно быть на изображении |
| --- | --- |
| `game/images/characters/cave_bat/sprites/cave_bat_neutral.png` | Летучая мышь в полёте с раскрытыми крыльями. Прозрачный PNG, целиком помещается в боевую область 960 × 1020 px. |
| `game/images/characters/stone_guardian/sprites/stone_guardian_neutral.png` | Массивный каменный страж с отчётливым силуэтом и тяжёлыми кулаками. Прозрачный PNG, целиком помещается в боевую область 960 × 1020 px. |

## Портреты NPC для диалогов

Квадратные прозрачные PNG с читаемым лицом в области 250 × 250 px справа. Стандартный загрузчик связывает имя `<id>.png` и папку персонажа с тегом его реплик.

| Путь от корня проекта | Что должно быть на изображении |
| --- | --- |
| `game/images/characters/momo/avatars/momo.png` | Лицо Момо с открытой дружелюбной улыбкой. |
| `game/images/characters/director/avatars/director.png` | Портрет директора для деловых и дружелюбных реплик в кабинете. |
| `game/images/characters/tv_presenter/avatars/tv_presenter.png` | Портрет ведущей, совпадающий с её обликом в прологе. |
| `game/images/characters/instructor/avatars/instructor.png` | Портрет преподавателя для занятий и инструктажа. |
| `game/images/characters/merchant/avatars/merchant.png` | Портрет торговца академии для реплик в магазине. |
| `game/images/characters/aurelia/avatars/aurelia.png` | Доброжелательная Аурелия Фоксблейд с чуть смущённой улыбкой, как при знакомстве в столовой. |

## Иконки предметов и готовки

### Книжная полка и мини-игра из TODO

| Путь от корня проекта | Что должно быть на изображении | Требование |
| --- | --- | --- |
| `game/images/ui/books/book_01.png` · **Предложено** | Обложка первой стартовой книги. | Название выводит интерфейс. Четыре книги должны различаться в списке. |
| `game/images/ui/books/book_02.png` · **Предложено** | Обложка второй стартовой книги. | Тот же формат и ракурс, что у первой. |
| `game/images/ui/books/book_03.png` · **Предложено** | Обложка третьей стартовой книги. | Тот же формат и ракурс, что у первой. |
| `game/images/ui/books/book_04.png` · **Предложено** | Обложка четвёртой стартовой книги. | Тот же формат и ракурс, что у первой. |
| `game/images/ui/minigames/cookie_bowl_covered.png` · **Предложено** | Перевёрнутая миска, скрывающая место под ней. | Один PNG с прозрачным фоном для всех трёх кликабельных позиций. До выбора позиции выглядят одинаково. |
| `game/images/ui/minigames/cookie_bowl_empty.png` · **Предложено** | Поднятая миска, под которой пусто. | Прозрачный PNG. Тот же холст и якорь, что у закрытого состояния. |
| `game/images/ui/minigames/cookie_bowl_revealed.png` · **Предложено** | Поднятая миска с видимым печеньем под ней. | Прозрачный PNG. Тот же холст и якорь, что у закрытого состояния. |

## Компьютер Найры и энциклопедия монстров

Экран уже рисует поле поиска, карточки и кнопки. В фоне монитора оставить область сайта `(290, 160)` размером 1980 × 1120 px свободной от нарисованных элементов интерфейса.

| Путь от корня проекта | Размер PNG | Что должно быть на изображении |
| --- | --- | --- |
| `game/images/ui/encyclopedia/monitor.png` | 2560 × 1440 px | Фон монитора за панелью сайта. |
| `game/images/ui/encyclopedia/slime.png` | 384 × 384 px | Портрет слизня по центру на прозрачном фоне, вместо знака вопроса. |
| `game/images/ui/encyclopedia/beetle.png` | 384 × 384 px | Портрет пещерного жука по центру на прозрачном фоне, вместо знака вопроса. Имя соответствует ID монстра в энциклопедии. |
| `game/images/ui/encyclopedia/cave_bat.png` | 384 × 384 px | Портрет пещерной летучей мыши на прозрачном фоне. |
| `game/images/ui/encyclopedia/stone_guardian.png` | 384 × 384 px | Портрет каменного стража на прозрачном фоне. |
| `game/images/ui/encyclopedia/search.png` | 64 × 64 px | Лупа на прозрачном фоне, вместо символа `⌕` в кнопке поиска. |
| `game/images/ui/encyclopedia/star_filled.png` | 64 × 64 px | Заполненная звезда знаний на прозрачном фоне, вместо `★`. |
| `game/images/ui/encyclopedia/star_empty.png` | 64 × 64 px | Пустой контур звезды на прозрачном фоне, вместо `☆`. Центр и размер совпадают с заполненной звездой. |

Портреты выводятся в области 146 × 146 px на карточке и 235 × 235 px в записи. Лупа выводится в области 45 × 45 px, звёзды — 40 × 40 px.

## Карта Начальной пещеры

Карта состоит из отдельных элементов. Их положение задают координаты и связи комнат.

| Путь от корня проекта | Что должно быть на изображении | Требование |
| --- | --- | --- |
| `game/images/ui/starter_cave/boss.png` | Знак или маска каменного стража. | Прозрачный PNG, область 34 × 34 px в верхнем углу клетки зала. Значок исчезает после победы. |
| `game/images/ui/starter_cave/ore_vein.png` | Небольшой кластер медной руды. | Прозрачный PNG, область 34 × 34 px в нижнем углу клетки. После добычи игра приглушает ту же иконку. |
| `game/images/ui/starter_cave/player_marker.png` · **Предложено** | Зелёный круг с читаемым контуром. | Прозрачный PNG. Маркер размером около 46 × 46 px располагается по центру активной клетки. |
| `game/images/ui/starter_cave/room_idle.png` · **Предложено** | Квадрат клетки комнаты с обычной обводкой. | 112 × 112 px, одинаковая геометрия с активной клеткой. |
| `game/images/ui/starter_cave/room_current.png` · **Предложено** | Квадрат текущей комнаты с выделенной обводкой. | 112 × 112 px, место для маркера Найры и угловых иконок. |
| `game/images/ui/starter_cave/passage.png` · **Предложено** | Полоса соединения между комнатами. | Должна растягиваться вдоль прохода. Текущая толщина линии 6 px. |
