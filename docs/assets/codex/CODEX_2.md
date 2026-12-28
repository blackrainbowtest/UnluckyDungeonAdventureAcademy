# Codex 2 — Локации, телефон, телевидение, эффекты боя и звуки

Создай недостающие ресурсы из своей таблицы (135 файлов). Работай от корня репозитория. У двух других агентов свои списки.

1. Проверь путь и соседние файлы с тем же именем в других форматах. Готовое пропускай. Если загрузчик явно требует другое расширение, отметь расхождение в отчёте. Не создавай дубль.
2. Используй генератор изображений и стиль готовой графики игры. Ссылки в таблице ведут к исходным описаниям. При нескольких форматах выбран один экспорт. Пометки о подключении относятся к дальнейшей интеграции.
3. Добавляй только файлы из своей таблицы. Не меняй код, документы и чужие ресурсы. Работай сериями, возобновляй с первого отсутствующего файла. Не оставляй заглушек.
4. Проверь декодирование, формат, размер, прозрачность и края каждого результата. В конце сообщи количество созданных и пропущенных файлов, оставшиеся пути и вопросы по интеграции.

## Требования

- Сначала сделай дневной фон каждой локации. Используй его как референс для остальных времён суток. Сохраняй камеру, геометрию, окна, мебель и свободное место под персонажей. Меняй освещение и атмосферу. Фоны непрозрачные, 2560 × 1440, без интерфейса и текста.
- Для телефона и ТВ соблюдай индивидуальные размеры в таблице. Иллюстрации из game/images/ui/tv экспортируй как непрозрачные PNG 2560 × 1440. У рамки оставь прозрачный центр. Для эффектов боя используй прозрачный WebP по образцу game/images/ui/combat/stats. Проверь читаемость при 46 × 46. Дополнительные ключи талантов и tonic_* из [списка](../MISSING_ASSETS.md#L445) уточни по вызовам combat_symbol и перечисли в отчёте.
- Для взлома создай короткие различимые звуки Ogg Vorbis без тишины в начале и без перегрузки. Проверь воспроизведение. Если генератор звука недоступен, отдельно отметь оставшиеся файлы.
- За тобой также закреплены прохожие гильдии из [описания](../ACADEMY_INSTRUCTORS.md#L21) и сцена web_morning из [списка](../MISSING_ASSETS.md#L452). Для них нет точного набора имён. Предложи пути в отчёте.

## Список файлов


### `game/audio/sfx/lockpicking/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `lock_open.ogg` | Финальное открытие замка. | [MISSING_ASSETS](../MISSING_ASSETS.md#L438) |
| `lock_resistance.ogg` | Короткое сопротивление механизма. | [MISSING_ASSETS](../MISSING_ASSETS.md#L435) |
| `lock_turn.ogg` | Начало поворота сердцевины. | [MISSING_ASSETS](../MISSING_ASSETS.md#L433) |
| `lockpick_break.ogg` | Поломка отмычки. | [MISSING_ASSETS](../MISSING_ASSETS.md#L436) |
| `lockpick_hint.ogg` | Тихий металлический звук рядом с подходящим углом. | [MISSING_ASSETS](../MISSING_ASSETS.md#L432) |
| `lockpick_replace.ogg` | Установка новой отмычки. | [MISSING_ASSETS](../MISSING_ASSETS.md#L437) |
| `lockpick_success.ogg` | Успешный щелчок одного этапа. | [MISSING_ASSETS](../MISSING_ASSETS.md#L434) |

### `game/images/locations/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `academy_guild.png` | academy guild | [ACADEMY_INSTRUCTORS](../ACADEMY_INSTRUCTORS.md#L22) |
| `bathhouse_spa_day.webp` | Спа академии, тёплая купель, пар и деревянные настилы · день | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L4) |
| `bathhouse_spa_evening.webp` | Спа академии, тёплая купель, пар и деревянные настилы · вечер | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L5) |
| `bathhouse_spa_morning.webp` | Спа академии, тёплая купель, пар и деревянные настилы · рассвет | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L3) |
| `bathhouse_spa_night.webp` | Спа академии, тёплая купель, пар и деревянные настилы · ночь | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L6) |
| `beach_day.webp` | Песчаный берег у гавани, скалы и линия прибоя · день | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L34) |
| `beach_evening.webp` | Песчаный берег у гавани, скалы и линия прибоя · вечер | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L35) |
| `beach_morning.webp` | Песчаный берег у гавани, скалы и линия прибоя · рассвет | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L33) |
| `beach_night.webp` | Песчаный берег у гавани, скалы и линия прибоя · ночь | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L36) |
| `bus_stop_day.webp` | Навес, скамья и дорога от ворот академии к лесу · день | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L38) |
| `bus_stop_evening.webp` | Навес, скамья и дорога от ворот академии к лесу · вечер | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L39) |
| `bus_stop_morning.webp` | Навес, скамья и дорога от ворот академии к лесу · рассвет | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L37) |
| `bus_stop_night.webp` | Навес, скамья и дорога от ворот академии к лесу · ночь | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L40) |
| `dining_hall_day.webp` | Столовая академии, длинные столы и стойка раздачи · день | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L42) |
| `dining_hall_evening.webp` | Столовая академии, длинные столы и стойка раздачи · вечер | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L43) |
| `dining_hall_morning.webp` | Столовая академии, длинные столы и стойка раздачи · рассвет | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L41) |
| `dining_hall_night.webp` | Столовая академии, длинные столы и стойка раздачи · ночь | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L44) |
| `director_office_day.webp` | Кабинет директора, массивный стол и шкафы с документами · день | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L46) |
| `director_office_evening.webp` | Кабинет директора, массивный стол и шкафы с документами · вечер | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L47) |
| `director_office_morning.webp` | Кабинет директора, массивный стол и шкафы с документами · рассвет | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L45) |
| `director_office_night.webp` | Кабинет директора, массивный стол и шкафы с документами · ночь | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L48) |
| `dormitory_05_bathroom_day.webp` | Душевые общежития № 5, кабинки, зеркала и шкафчики · день | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L50) |
| `dormitory_05_bathroom_evening.webp` | Душевые общежития № 5, кабинки, зеркала и шкафчики · вечер | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L51) |
| `dormitory_05_bathroom_morning.webp` | Душевые общежития № 5, кабинки, зеркала и шкафчики · рассвет | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L49) |
| `dormitory_05_bathroom_night.webp` | Душевые общежития № 5, кабинки, зеркала и шкафчики · ночь | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L52) |
| `dormitory_05_bathroom_wash_eyes.png` | Найра у раковины в душевых общежития № 5, смачивает глаза водой. · Отдельная иллюстрация для действия «Намочить глазки». Оставить место для реплики внизу. | [MISSING_ASSETS](../MISSING_ASSETS.md#L386) |
| `dormitory_05_corridor_day.webp` | Коридор общежития № 5, двери комнат и указатели общих помещений · день | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L54) |
| `dormitory_05_corridor_evening.webp` | Коридор общежития № 5, двери комнат и указатели общих помещений · вечер | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L55) |
| `dormitory_05_corridor_morning.webp` | Коридор общежития № 5, двери комнат и указатели общих помещений · рассвет | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L53) |
| `dormitory_05_corridor_night.webp` | Коридор общежития № 5, двери комнат и указатели общих помещений · ночь | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L56) |
| `dormitory_05_exterior_day.webp` | Фасад пятого общежития, крыльцо и вход · день | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L58) |
| `dormitory_05_exterior_evening.webp` | Фасад пятого общежития, крыльцо и вход · вечер | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L59) |
| `dormitory_05_exterior_morning.webp` | Фасад пятого общежития, крыльцо и вход · рассвет | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L57) |
| `dormitory_05_exterior_night.webp` | Фасад пятого общежития, крыльцо и вход · ночь | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L60) |
| `dormitory_05_kitchen_day.webp` | Кухня общежития № 5, очаг, рабочий стол и полки с посудой · день | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L62) |
| `dormitory_05_kitchen_evening.webp` | Кухня общежития № 5, очаг, рабочий стол и полки с посудой · вечер | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L63) |
| `dormitory_05_kitchen_morning.webp` | Кухня общежития № 5, очаг, рабочий стол и полки с посудой · рассвет | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L61) |
| `dormitory_05_kitchen_night.webp` | Кухня общежития № 5, очаг, рабочий стол и полки с посудой · ночь | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L64) |
| `dormitory_05_laundry_day.webp` | Прачечная общежития № 5, корзины и развешанное бельё · день | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L66) |
| `dormitory_05_laundry_evening.webp` | Прачечная общежития № 5, корзины и развешанное бельё · вечер | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L67) |
| `dormitory_05_laundry_morning.webp` | Прачечная общежития № 5, корзины и развешанное бельё · рассвет | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L65) |
| `dormitory_05_laundry_night.webp` | Прачечная общежития № 5, корзины и развешанное бельё · ночь | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L68) |
| `dormitory_05_lobby_day.webp` | Вестибюль общежития № 5, лестница и стойка дежурного · день | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L70) |
| `dormitory_05_lobby_evening.webp` | Вестибюль общежития № 5, лестница и стойка дежурного · вечер | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L71) |
| `dormitory_05_lobby_morning.webp` | Вестибюль общежития № 5, лестница и стойка дежурного · рассвет | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L69) |
| `dormitory_05_lobby_night.webp` | Вестибюль общежития № 5, лестница и стойка дежурного · ночь | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L72) |
| `dormitory_05_lounge_day.webp` | Гостиная общежития № 5, диван, низкий стол и настольные игры · день | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L74) |
| `dormitory_05_lounge_evening.webp` | Гостиная общежития № 5, диван, низкий стол и настольные игры · вечер | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L75) |
| `dormitory_05_lounge_morning.webp` | Гостиная общежития № 5, диван, низкий стол и настольные игры · рассвет | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L73) |
| `dormitory_05_lounge_night.webp` | Гостиная общежития № 5, диван, низкий стол и настольные игры · ночь | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L76) |
| `dormitory_1_day.webp` | Фасад общежития № 1, вход, вывеска с номером и дорожка · день | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L78) |
| `dormitory_1_evening.webp` | Фасад общежития № 1, вход, вывеска с номером и дорожка · вечер | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L79) |
| `dormitory_1_morning.webp` | Фасад общежития № 1, вход, вывеска с номером и дорожка · рассвет | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L77) |
| `dormitory_1_night.webp` | Фасад общежития № 1, вход, вывеска с номером и дорожка · ночь | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L80) |
| `dormitory_2_day.webp` | Фасад общежития № 2, вход, вывеска с номером и дорожка · день | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L82) |
| `dormitory_2_evening.webp` | Фасад общежития № 2, вход, вывеска с номером и дорожка · вечер | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L83) |
| `dormitory_2_morning.webp` | Фасад общежития № 2, вход, вывеска с номером и дорожка · рассвет | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L81) |
| `dormitory_2_night.webp` | Фасад общежития № 2, вход, вывеска с номером и дорожка · ночь | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L84) |
| `dormitory_3_day.webp` | Фасад общежития № 3, вход, вывеска с номером и дорожка · день | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L86) |
| `dormitory_3_evening.webp` | Фасад общежития № 3, вход, вывеска с номером и дорожка · вечер | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L87) |
| `dormitory_3_morning.webp` | Фасад общежития № 3, вход, вывеска с номером и дорожка · рассвет | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L85) |
| `dormitory_3_night.webp` | Фасад общежития № 3, вход, вывеска с номером и дорожка · ночь | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L88) |
| `dormitory_4_day.webp` | Фасад общежития № 4, вход, вывеска с номером и дорожка · день | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L90) |
| `dormitory_4_evening.webp` | Фасад общежития № 4, вход, вывеска с номером и дорожка · вечер | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L91) |
| `dormitory_4_morning.webp` | Фасад общежития № 4, вход, вывеска с номером и дорожка · рассвет | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L89) |
| `dormitory_4_night.webp` | Фасад общежития № 4, вход, вывеска с номером и дорожка · ночь | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L92) |
| `dormitory_path_day.webp` | Аллея от площади к общежитиям · день | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L94) |
| `dormitory_path_evening.webp` | Аллея от площади к общежитиям · вечер | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L95) |
| `dormitory_path_morning.webp` | Аллея от площади к общежитиям · рассвет | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L93) |
| `dormitory_path_night.webp` | Аллея от площади к общежитиям · ночь | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L96) |
| `forest_bus_interior.png` | Салон автобуса, переднее сиденье и открывающееся окно. | [MISSING_EMOTIONS](../MISSING_EMOTIONS.md#L34), [ACADEMY_INSTRUCTORS](../ACADEMY_INSTRUCTORS.md#L23) |
| `forest_bus_interior_day.webp` | Салон автобуса, сиденья и вид на лес через окна · день | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L98) |
| `forest_bus_interior_evening.webp` | Салон автобуса, сиденья и вид на лес через окна · вечер | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L99) |
| `forest_bus_interior_morning.webp` | Салон автобуса, сиденья и вид на лес через окна · рассвет | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L97) |
| `forest_bus_interior_night.webp` | Салон автобуса, сиденья и вид на лес через окна · ночь | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L100) |
| `greenhouse_day.webp` | Стеклянная оранжерея, грядки лечебных трав и узкие проходы · день | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L102) |
| `greenhouse_evening.webp` | Стеклянная оранжерея, грядки лечебных трав и узкие проходы · вечер | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L103) |
| `greenhouse_morning.webp` | Стеклянная оранжерея, грядки лечебных трав и узкие проходы · рассвет | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L101) |
| `greenhouse_night.webp` | Стеклянная оранжерея, грядки лечебных трав и узкие проходы · ночь | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L104) |
| `harbor_day.webp` | Гавань с деревянными причалами, лодками и портовыми складами · день | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L106) |
| `harbor_evening.webp` | Гавань с деревянными причалами, лодками и портовыми складами · вечер | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L107) |
| `harbor_morning.webp` | Гавань с деревянными причалами, лодками и портовыми складами · рассвет | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L105) |
| `harbor_night.webp` | Гавань с деревянными причалами, лодками и портовыми складами · ночь | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L108) |
| `library_day.webp` | Библиотека, высокие стеллажи, лестница и столы для чтения · день | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L110) |
| `library_evening.webp` | Библиотека, высокие стеллажи, лестница и столы для чтения · вечер | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L111) |
| `library_morning.webp` | Библиотека, высокие стеллажи, лестница и столы для чтения · рассвет | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L109) |
| `library_night.webp` | Библиотека, высокие стеллажи, лестница и столы для чтения · ночь | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L112) |
| `main_gate_day.webp` | Арка главных ворот академии, пост охраны и дорога к остановке · день | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L114) |
| `main_gate_evening.webp` | Арка главных ворот академии, пост охраны и дорога к остановке · вечер | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L115) |
| `main_gate_morning.webp` | Арка главных ворот академии, пост охраны и дорога к остановке · рассвет | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L113) |
| `main_gate_night.webp` | Арка главных ворот академии, пост охраны и дорога к остановке · ночь | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L116) |
| `nyra_room_morning.webp` | Комната Найры, кровать, компьютер и книжная полка · рассвет | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L117) |
| `observatory_day.webp` | Обсерватория, раскрытый купол, телескоп и звёздные карты · день | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L119) |
| `observatory_evening.webp` | Обсерватория, раскрытый купол, телескоп и звёздные карты · вечер | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L120) |
| `observatory_morning.webp` | Обсерватория, раскрытый купол, телескоп и звёздные карты · рассвет | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L118) |
| `observatory_night.webp` | Обсерватория, раскрытый купол, телескоп и звёздные карты · ночь | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L121) |
| `quest_board_day.webp` | Доска академии в холле с приколотыми листками без читаемых надписей · день | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L123) |
| `quest_board_evening.webp` | Доска академии в холле с приколотыми листками без читаемых надписей · вечер | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L124) |
| `quest_board_morning.webp` | Доска академии в холле с приколотыми листками без читаемых надписей · рассвет | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L122) |
| `quest_board_night.webp` | Доска академии в холле с приколотыми листками без читаемых надписей · ночь | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L125) |
| `training_grounds_day.webp` | Открытая площадка, манекены, мишени и входы в подземелья · день | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L127) |
| `training_grounds_evening.webp` | Открытая площадка, манекены, мишени и входы в подземелья · вечер | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L128) |
| `training_grounds_morning.webp` | Открытая площадка, манекены, мишени и входы в подземелья · рассвет | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L126) |
| `training_grounds_night.webp` | Открытая площадка, манекены, мишени и входы в подземелья · ночь | [MISSING_BACKGROUNDS](../MISSING_BACKGROUNDS.md#L129) |

### `game/images/tv/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `day01_ad.png` | Кадр рекламы магического компаса, 1980 × 1120. | [MISSING_EMOTIONS](../MISSING_EMOTIONS.md#L23) |
| `day01_report.png` | Кадр репортажа с ведущим, 1980 × 1120. | [MISSING_EMOTIONS](../MISSING_EMOTIONS.md#L22) |
| `day01_weather.png` | Кадр прогноза погоды с ведущим, 1980 × 1120. | [MISSING_EMOTIONS](../MISSING_EMOTIONS.md#L24) |

### `game/images/ui/combat/effects/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `armor_break.webp` | armor break | [MISSING_ASSETS](../MISSING_ASSETS.md#L445) |
| `barrier.webp` | barrier | [MISSING_ASSETS](../MISSING_ASSETS.md#L445) |
| `bleed.webp` | bleed | [MISSING_ASSETS](../MISSING_ASSETS.md#L445) |
| `blind.webp` | blind | [MISSING_ASSETS](../MISSING_ASSETS.md#L445) |
| `burn.webp` | burn | [MISSING_ASSETS](../MISSING_ASSETS.md#L445) |
| `evade.webp` | evade | [MISSING_ASSETS](../MISSING_ASSETS.md#L445) |
| `fear.webp` | fear | [MISSING_ASSETS](../MISSING_ASSETS.md#L445) |
| `freeze.webp` | freeze | [MISSING_ASSETS](../MISSING_ASSETS.md#L445) |
| `guard.webp` | guard | [MISSING_ASSETS](../MISSING_ASSETS.md#L445) |
| `hp.webp` | hp | [MISSING_ASSETS](../MISSING_ASSETS.md#L445) |
| `mp.webp` | mp | [MISSING_ASSETS](../MISSING_ASSETS.md#L445) |
| `poison.webp` | poison | [MISSING_ASSETS](../MISSING_ASSETS.md#L445) |
| `rally.webp` | rally | [MISSING_ASSETS](../MISSING_ASSETS.md#L445) |
| `shock.webp` | shock | [MISSING_ASSETS](../MISSING_ASSETS.md#L445) |
| `slow.webp` | slow | [MISSING_ASSETS](../MISSING_ASSETS.md#L445) |
| `stun.webp` | stun | [MISSING_ASSETS](../MISSING_ASSETS.md#L445) |
| `web.webp` | web | [MISSING_ASSETS](../MISSING_ASSETS.md#L445) |

### `game/images/ui/phone/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `frame.png` | Прозрачная рамка телефона, 850 × 1240. Центр прозрачный, переписку рисует игра. | [MISSING_EMOTIONS](../MISSING_EMOTIONS.md#L21) |

### `game/images/ui/tv/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `tv_anime.png` | Кадр внутриигрового аниме. · Оставить нижнюю часть спокойной для текста программы. | [MISSING_ASSETS](../MISSING_ASSETS.md#L385) |
| `tv_film.png` | Кадр внутриигрового фильма. · Оставить нижнюю часть спокойной для текста программы. | [MISSING_ASSETS](../MISSING_ASSETS.md#L384) |
| `tv_news.png` | Кадр новостей академии или студия для уже готового спрайта ведущей. · Для просмотра телевизора в свободном режиме. Текст выводится поверх изображения внизу. | [MISSING_ASSETS](../MISSING_ASSETS.md#L383) |
