# UDAA · 6 промптов для Suno

Три трека для обычных сражений и три для боссов. Для меню и исследования используем имеющуюся музыку. Атмосферу локаций создают звуки окружения.

## Как подготовить файлы

1. В Suno включи **Instrumental**. Для каждого трека скопируй один английский блок в поле стиля. Название возьми из заголовка. Поле текста песни оставь пустым.
2. Выбери по одной версии каждого трека. Если доступен WAV, скачай его как исходник. Храни исходники вне папки игры.
3. В аудиоредакторе убери тишину по краям. Включи повтор и прослушай переход с конца на начало. Если слышен скачок, подрежь по тактам и сделай короткое перекрытие. Сравни громкость всех шести треков на телефоне.
4. Экспортируй в **OGG Vorbis, стерео, 44,1 кГц, качество 4 (около 128 кбит/с)**. Простая смена расширения MP3 или WAV на .ogg не конвертирует звук.
5. Сохрани файлы по путям ниже от корня проекта. Используй строчные буквы и ведущий ноль. После добавления файлов нужно отдельно подключить оба плейлиста в Ren’Py.

## ⚔️ Обычные бои

### 1. Claws and Courage · Когти и отвага

`game/audio/music/battle/battle_01.ogg`

```text
Original instrumental anime fantasy JRPG battle theme, 148 BPM, 4/4, about 3 minutes. Open on a nimble violin phrase answered by cheeky woodwinds. A catgirl assassin dodges a clumsy monster, then her friends charge in. Pizzicato strings, melodic bass, crisp snare and light electric guitar. Let bright brass take over the tune halfway through, then bring the violins back with a playful twist. Keep space for combat sounds and dialogue. No vocals, choir or sound effects. Start on the beat, end on a pickup into the opening groove. No fade or victory ending.
```

### 2. Dance of Blades · Танец клинков

`game/audio/music/battle/battle_02.ogg`

```text
Original instrumental fantasy JRPG combat music, 156 BPM, 6/8, about 3 minutes. Start immediately with a skipping hand-drum pattern and agile plucked strings. A bright flute trades short phrases with a clean electric guitar, like two rivals trying to outdo each other. Light taiko accents and a bouncing bass line. Drop to a quieter passage for flute and percussion before the full ensemble returns. Keep the rhythm clear on phone speakers. No vocals, choir or sword sounds. Return to the opening rhythm for a smooth loop without a final chord or fade.
```

### 3. Against the Odds · Вопреки всему

`game/audio/music/battle/battle_03.ogg`

```text
Original instrumental anime RPG battle music, 138 BPM, 4/4, minor key, about 3 minutes. A small party is surrounded, then finds an opening. Begin with a driving cello rhythm, melodic bass and tight rock drums. A solo violin introduces a brave, slightly wistful theme. Let restrained electric guitar and warm horns answer it. Alternate tense low strings with uplifting ensemble passages, keeping a steady pulse for turn-based play. Clear midrange, room for impact sounds. No vocals or choir. Loop back to the opening cello pattern without a long intro, fade or final cadence.
```

## 🐉 Боссы

Каждая композиция подходит для разных боссов. Названия передают настроение и не привязывают трек к одному противнику.

### 1. The Mountain Moves · Гора оживает

`game/audio/music/boss/boss_01.ogg`

```text
Original instrumental orchestral fantasy JRPG boss battle, 104 BPM, 4/4, about 4 minutes. The party looks up as something enormous takes its first step. Begin with a crushing low brass pulse and spaced taiko blows. Staggered bass trombones and cellos suggest immense weight while fast high strings weave between the beats like heroes evading attacks. A determined horn melody grows from a quiet middle passage. Powerful rhythm audible on small speakers, controlled sub-bass. No vocals, trailer booms or monster sounds. Rebuild the opening pulse for a continuous loop, no fade or ending.
```

### 2. A Crown of Silk · Корона из шёлка

`game/audio/music/boss/boss_02.ogg`

```text
Original instrumental dark fantasy anime boss theme, 144 BPM, 3/4, about 4 minutes. A sinister ballroom waltz turns into a duel. Open with a dry harpsichord figure and a sharp string response. Solo viola, bass clarinet and icy celesta circle the melody, then sweeping strings and timpani tighten the rhythm. Let the music briefly thin to a delicate music-box texture while the bass keeps moving. Elegant, cunning and dangerous. No vocals, screams or ambient effects. End with the harpsichord leading straight back to bar one, no fade or final resolution.
```

### 3. Nine Shadows Rising · Девять теней

`game/audio/music/boss/boss_03.ogg`

```text
Original instrumental symphonic rock JRPG boss theme, 132 BPM, 4/4, about 4 minutes. A colossal foe fills the battlefield. Start with a bold brass challenge over rolling drums. Distorted rhythm guitar and urgent strings drive the battle while a clear solo trumpet answers with the party’s defiant theme. Shift into a half-time passage with piano and low strings, then bring both themes together in counterpoint. Heroic, desperate and immense. Keep the lead clear on phone speakers. No vocals, lyrics or sound effects. Cycle back to the opening challenge without a victory fanfare or fade.
```
