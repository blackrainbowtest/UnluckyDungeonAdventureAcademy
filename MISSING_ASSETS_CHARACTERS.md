# Недостающая графика персонажей

Здесь собраны спрайты и портреты персонажей. [Графика врагов](MISSING_ASSETS_ENEMIES.md) вынесена в отдельный файл.

## Спрайты

Прозрачные PNG. Существующий загрузчик ищет `<персонаж>_<эмоция>.png` в папке `sprites/` персонажа и её подпапках, вписывает рисунок в область 960 × 1020 px и выравнивает по нижнему краю. Сохраняйте масштаб и якорь относительно нейтрального спрайта того же персонажа. По умолчанию загрузчик отражает спрайты собеседников по горизонтали.

### Найра

| Путь от корня проекта | Что должно быть на изображении |
| --- | --- |
| `game/images/characters/nyra/sprites/special/nyra_equipment.png` | Найра в полный рост, стоит прямо лицом к игроку. Прозрачный PNG без рамки и фона. Нужен запас над ушами и под ступнями. Игра вписывает рисунок в центральную область 372 × 482 px на вкладке экипировки. |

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
| `game/images/characters/aurelia/sprites/aurelia_neutral.png` | Аурелия стоит в полный рост в спокойной позе, слегка смущённо улыбается. Белый плащ на плечах, в руках закрытый конспект. Спрайт используется в комнате отдыха. |
| `game/images/characters/aurelia/sprites/aurelia_seated.png` · **Предложено** | Аурелия сидит за обеденным столом с чашкой, улыбается немного смущённо. Белый плащ лежит у неё на руке. Позу можно подключить для знакомства и разговора за столом. |
| `game/images/characters/instructor/sprites/instructor_neutral.png` · **Предложено** | Преподаватель академии в спокойной объясняющей позе. Один спрайт должен подходить для ориентирования, основ магии, монстроведения и инструктажа на площадке. |
| `game/images/characters/merchant/sprites/merchant_neutral.png` · **Предложено** | Торговец академии в нейтральной позе для разговора о покупке зелий и продаже слизи. |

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

## Боевые спрайты союзников

Полнофигурные PNG 1024 × 1536 px (2:3) с прозрачным фоном. Все союзники смотрят вправо. Ступни у нижней границы кадра, вокруг силуэта небольшой равномерный отступ. Высокий приоритет для приёмки боевого поля.

| Путь от корня проекта | Что нарисовать |
| --- | --- |
| `game/images/characters/momo/sprites/special/momo_combat.png` | Лёгкая стойка разведчицы, сохраняющая розовые детали костюма и узнаваемые уши. На поле временно используется существующий нейтральный спрайт. |
| `game/images/characters/aurelia/sprites/special/aurelia_combat.png` | Белый плащ, открытые руки перед произнесением заклинания, читаемый силуэт. На поле временно выводятся инициалы. |
| `game/images/characters/ironclad/sprites/special/ironclad_combat.png` | Устойчивая защитная стойка, отчётливые наплечники и видимые стопы. На поле временно выводятся инициалы. |

Для очереди ходов и карточки бойца нужны прозрачные портреты 384 × 384 px (1:1). Момо и Аурелия уже перечислены в списке портретов выше. Для Айронклада нужен `game/images/characters/ironclad/avatars/ironclad.png` с лицом и наплечниками по центру. Приоритет средний. До добавления игра может использовать существующий профильный портрет или инициалы.
