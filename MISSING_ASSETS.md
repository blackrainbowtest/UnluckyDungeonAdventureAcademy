# Недостающая графика игры

- [Персонажи](MISSING_ASSETS_CHARACTERS.md) — спрайты, эмоции и портреты NPC и монстров.
- [Локации](MISSING_ASSETS_LOCATIONS.md) — полноэкранные фоны и тематические наборы комнат.
- [Интерфейс](MISSING_ASSETS_UI.md) — экран монитора, кнопки, значки карты и графика мини-игры.
- [Прочее](MISSING_ASSETS_OTHER.md) — кадры телепередач, сюжетные иллюстрации и обложки книг.

Игра уже ищет файлы с указанными путями. Пометка **Предложено** означает, что путь ещё предстоит подключить. Если пометка стоит перед таблицей, она относится ко всем её строкам.

Список сверен с файлами проекта и загрузчиками Ren’Py. Фоны Начальной пещеры, восемь шаблонов каменных комнат, три кадра боевой анимации летучей мыши и боевой спрайт стража уже добавлены. Игровые задачи остались в [общем чек-листе](udaa_daily_routine.md).

## Кнопки боя **

| Имя файла | Путь от `game/` | Изображение |
| --- | --- | --- |
| `attack.png` | `images/ui/combat/attack.png` | Обычная атака. |
| `guard.png` | `images/ui/combat/guard.png` | Защита от тяжёлого удара. |
| `body.png` | `images/ui/combat/body.png` | Корпус Каменного стража. |
| `arm.png` | `images/ui/combat/arm.png` | Каменная рука стража. |

## Находки Начальной пещеры

Кнопки находок подхватывают прозрачные PNG из `game/images/ui/dungeon_findings/`.

| Имя файла | Изображение |
| --- | --- |
| `inspect.png` | Осмотр комнаты. |
| `unlock_key.png` | Открыть сундук ключом. |
| `lockpick.png` | Взломать замок. |
| `ore_vein.png` | Медная рудная жила. |
| `tin_vein.png` | Оловянная рудная жила. |
| `coin_purse.png` | Потёртый кошелёк. |
| `travelers_skeleton.png` | Скелет путешественника рядом с дорожной сумкой. |
| `health_stash.png` | Зелье здоровья в нише. |
| `mana_stash.png` | Зелье маны в нише. |
| `trapped_bundle.png` | Обычный на вид свёрток. |
| `common_chest.png` | Небольшой деревянный сундук. |
| `guardian_chest.png` | Сундук Стража. |

Оловянная руда в инвентаре использует `game/images/items/small/tin_ore.png`.

## Боевые спрайты

PNG на прозрачном фоне. Для вариантов одного персонажа сохранять размер холста, масштаб, направление взгляда и положение точки опоры. У летучей мыши сохранять положение корпуса на холсте 1330 × 1330 пикселей.

### Первый приоритет

| Путь от `game/` | Что нарисовать |
| --- | --- |
| `images/characters/cave_mimic/sprites/cave_mimic_neutral.png` | Мимик в боевой стойке. Открытый оживший сундук с видимой пастью. Путь уже подключён, сейчас используется текстовая заглушка. |
| `images/characters/stone_guardian/sprites/stone_guardian_arm_broken.png` | **Предложено.** Стойка со сломанной рукой справа от зрителя. Корпус и точка опоры совпадают с базовой стойкой. |
| `images/characters/stone_guardian/sprites/stone_guardian_windup.png` | **Предложено.** Страж поднимает целую руку для тяжёлого удара. Позу видно во время предупреждения. |
| `images/characters/nyra/sprites/special/nyra_combat_guard.png` | **Предложено.** Найра в полный рост, прикрывается поднятыми наручами. |
| `images/characters/nyra/sprites/special/nyra_combat_attack.png` | **Предложено.** Одна полнофигурная поза для трёх физических атак. Темп и амплитуду можно задавать анимацией. |
| `images/characters/nyra/sprites/special/nyra_combat_dark_cast.png` | **Предложено.** Найра в полный рост, вытягивает руку для тёмного заклинания. |

### Дополнительные кадры

**Предложено**

| Путь от `game/` | Что нарисовать |
| --- | --- |
| `images/characters/stone_guardian/sprites/stone_guardian_heavy_attack.png` | Кадр тяжёлого удара после замаха. |
| `images/characters/stone_guardian/sprites/stone_guardian_low_hp_overlay.png` | Прозрачный слой трещин и потускневших кристаллов для одного состояния низкого HP. Рисовать на корпусе, чтобы слой подходил к обеим стойкам. |
| `images/characters/cave_bat/sprites/cave_bat_attack.png` | Кадр броска вперёд. |
| `images/characters/slime/sprites/slime_windup.png` | Сжатая поза перед броском. |
| `images/characters/cave_beetle/sprites/cave_beetle_attack.png` | Жук в выпаде. |
| `images/characters/cave_beetle/sprites/cave_beetle_guard.png` | Жук закрывается панцирем. Понадобится, если появится действие защиты. |
| `images/characters/cave_mimic/sprites/cave_mimic_reveal.png` | Сундук резко раскрывает пасть. |
| `images/characters/nyra/sprites/special/nyra_combat_heal_cast.png` | Отдельная поза исцеления. |

Для уклонения на первом этапе достаточно короткого смещения спрайта вбок при успешном увороте.

## Звуки взлома замков

Все файлы в `game/audio/sfx/lockpicking/`. Взлом работает по визуальным подсказкам, пока эти звуки отсутствуют.

| Имя файла | Событие |
| --- | --- |
| `lockpick_hint.ogg` | Тихий металлический звук рядом с подходящим углом. |
| `lock_turn.ogg` | Начало поворота сердцевины. |
| `lockpick_success.ogg` | Успешный щелчок одного этапа. |
| `lock_resistance.ogg` | Короткое сопротивление механизма. |
| `lockpick_break.ogg` | Поломка отмычки. |
| `lockpick_replace.ogg` | Установка новой отмычки. |
| `lock_open.ogg` | Финальное открытие замка. |
