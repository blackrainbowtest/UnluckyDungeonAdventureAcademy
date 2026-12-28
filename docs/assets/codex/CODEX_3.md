# Codex 3 — Материалы, предметы и инвентарь

Создай недостающие ресурсы из своей таблицы (135 файлов). Работай от корня репозитория. У двух других агентов свои списки.

1. Проверь путь и соседние файлы с тем же именем в других форматах. Готовое пропускай. Если загрузчик явно требует другое расширение, отметь расхождение в отчёте. Не создавай дубль.
2. Используй генератор изображений и стиль готовой графики игры. Ссылки в таблице ведут к исходным описаниям. При нескольких форматах выбран один экспорт. Пометки о подключении относятся к дальнейшей интеграции.
3. Добавляй только файлы из своей таблицы. Не меняй код, документы и чужие ресурсы. Работай сериями, возобновляй с первого отсутствующего файла. Не оставляй заглушек.
4. Проверь декодирование, формат, размер, прозрачность и края каждого результата. В конце сообщи количество созданных и пропущенных файлов, оставшиеся пути и вопросы по интеграции.

## Требования

- Сверь стиль с готовыми файлами в game/images/items/small и game/images/ui/inventory. Рисуй один предмет на прозрачном холсте 256 × 256, без текста, рамки и подложки. Сохраняй одинаковый масштаб и направление света. Проверь силуэт в размере игрового слота.
- Минералы показывай необработанными, кроме проволоки и слитков. Для смолы, спор, пыли и геля достаточно небольшой порции. Части монстров рисуй отдельно. Для иконок сортировки используй единые толщину линий и отступы.
- Для материалов из cave_bestiary.rpy используй WebP, в том числе для шести закомментированных в MISSING_ICONS позиций, также описанных в MISSING_ASSETS. Для компаса сверяйся с готовым крупным планом.

## Список файлов


### `game/images/items/small/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `acid_chitin.webp` | Кислотный хитин | [MISSING_ASSETS](../MISSING_ASSETS.md#L305) |
| `acid_salt.webp` | Кислотная соль | [MISSING_ASSETS](../MISSING_ASSETS.md#L198) |
| `acid_venom.webp` | Кислотный яд | [MISSING_ASSETS](../MISSING_ASSETS.md#L306) |
| `algae_fiber.webp` | Волокно водорослей | [MISSING_ASSETS](../MISSING_ASSETS.md#L250) |
| `amber.webp` | Янтарь | [MISSING_ASSETS](../MISSING_ASSETS.md#L259) |
| `amethyst.webp` | Аметист | [MISSING_ASSETS](../MISSING_ASSETS.md#L271) |
| `ash_scale.webp` | Пепельная чешуя | [MISSING_ICONS](../MISSING_ICONS.md#L9), [MISSING_ASSETS](../MISSING_ASSETS.md#L293) |
| `ash_wood.webp` | Древесина ясеня | [MISSING_ICONS](../MISSING_ICONS.md#L10), [MISSING_ASSETS](../MISSING_ASSETS.md#L257) |
| `basalt.webp` | Базальт | [MISSING_ICONS](../MISSING_ICONS.md#L11), [MISSING_ASSETS](../MISSING_ASSETS.md#L287) |
| `bat_fang.webp` | Клык мыши | [MISSING_ICONS](../MISSING_ICONS.md#L12), [MISSING_ASSETS](../MISSING_ASSETS.md#L210) |
| `bat_fur.webp` | Мех летучей мыши | [MISSING_ICONS](../MISSING_ICONS.md#L13), [MISSING_ASSETS](../MISSING_ASSETS.md#L211) |
| `bat_membrane.webp` | Перепонка мыши | [MISSING_ICONS](../MISSING_ICONS.md#L14), [MISSING_ASSETS](../MISSING_ASSETS.md#L209) |
| `beetle_horn.webp` | Рог жука | [MISSING_ICONS](../MISSING_ICONS.md#L15), [MISSING_ASSETS](../MISSING_ASSETS.md#L205) |
| `beetle_shell.webp` | Панцирь жука | [MISSING_ICONS](../MISSING_ICONS.md#L16), [MISSING_ASSETS](../MISSING_ASSETS.md#L204) |
| `beetle_wax.webp` | Воск жука | [MISSING_ICONS](../MISSING_ICONS.md#L17), [MISSING_ASSETS](../MISSING_ASSETS.md#L206) |
| `berry_herbal_tea.webp` | Чашка ягодного чая с лимоном и веточкой мяты. | [MISSING_ICONS](../MISSING_ICONS.md#L18), [MISSING_ASSETS](../MISSING_ASSETS.md#L129) |
| `black_flint.webp` | Чёрный кремень | [MISSING_ICONS](../MISSING_ICONS.md#L19), [MISSING_ASSETS](../MISSING_ASSETS.md#L208) |
| `black_marble.webp` | Чёрный мрамор | [MISSING_ICONS](../MISSING_ICONS.md#L20), [MISSING_ASSETS](../MISSING_ASSETS.md#L291) |
| `blue_clay.webp` | Синяя глина | [MISSING_ICONS](../MISSING_ICONS.md#L21), [MISSING_ASSETS](../MISSING_ASSETS.md#L265) |
| `bone_fragment.webp` | Костяной осколок | [MISSING_ICONS](../MISSING_ICONS.md#L22), [MISSING_ASSETS](../MISSING_ASSETS.md#L254) |
| `brass_hinge.webp` | Латунная петля | [MISSING_ICONS](../MISSING_ICONS.md#L23), [MISSING_ASSETS](../MISSING_ASSETS.md#L222) |
| `cabbage_stew.webp` | Тушёная капуста с морковью в томатном соусе. | [MISSING_ICONS](../MISSING_ICONS.md#L24), [MISSING_ASSETS](../MISSING_ASSETS.md#L121) |
| `calcite.webp` | Кальцит | [MISSING_ICONS](../MISSING_ICONS.md#L25), [MISSING_ASSETS](../MISSING_ASSETS.md#L273) |
| `cave_hair.webp` | Паучья щетина | [MISSING_ICONS](../MISSING_ICONS.md#L26), [MISSING_ASSETS](../MISSING_ASSETS.md#L232) |
| `centipede_leg.webp` | Нога многоножки | [MISSING_ICONS](../MISSING_ICONS.md#L27), [MISSING_ASSETS](../MISSING_ASSETS.md#L307) |
| `charcoal.webp` | Древесный уголь | [MISSING_ICONS](../MISSING_ICONS.md#L28), [MISSING_ASSETS](../MISSING_ASSETS.md#L237) |
| `chitin.webp` | Хитин | [MISSING_ICONS](../MISSING_ICONS.md#L29), [MISSING_ASSETS](../MISSING_ASSETS.md#L203) |
| `cinder_bone.webp` | Угольная кость | [MISSING_ICONS](../MISSING_ICONS.md#L30), [MISSING_ASSETS](../MISSING_ASSETS.md#L235) |
| `clear_membrane.webp` | Прозрачная мембрана | [MISSING_ICONS](../MISSING_ICONS.md#L31), [MISSING_ASSETS](../MISSING_ASSETS.md#L200) |
| `cold_iron.webp` | Холодное железо | [MISSING_ICONS](../MISSING_ICONS.md#L32), [MISSING_ASSETS](../MISSING_ASSETS.md#L268) |
| `corrosive_crystal.webp` | Едкий кристалл | [MISSING_ICONS](../MISSING_ICONS.md#L33), [MISSING_ASSETS](../MISSING_ASSETS.md#L310) |
| `crystal_claw.webp` | Хрустальная клешня | [MISSING_ICONS](../MISSING_ICONS.md#L34), [MISSING_ASSETS](../MISSING_ASSETS.md#L272) |
| `darksteel.webp` | Тёмная сталь | [MISSING_ICONS](../MISSING_ICONS.md#L35), [MISSING_ASSETS](../MISSING_ASSETS.md#L302) |
| `deep_seed.webp` | Подземное семя | [MISSING_ICONS](../MISSING_ICONS.md#L36), [MISSING_ASSETS](../MISSING_ASSETS.md#L262) |
| `discarded_nail.webp` | Старый гвоздь | [MISSING_ICONS](../MISSING_ICONS.md#L37), [MISSING_ASSETS](../MISSING_ASSETS.md#L256) |
| `echo_stone.webp` | Камень эха | [MISSING_ICONS](../MISSING_ICONS.md#L38), [MISSING_ASSETS](../MISSING_ASSETS.md#L212) |
| `ember_gland.webp` | Огненная железа | [MISSING_ICONS](../MISSING_ICONS.md#L39), [MISSING_ASSETS](../MISSING_ASSETS.md#L234) |
| `ember_scale.webp` | Огненная чешуя | [MISSING_ICONS](../MISSING_ICONS.md#L40), [MISSING_ASSETS](../MISSING_ASSETS.md#L233) |
| `fine_down.webp` | Тонкий пух | [MISSING_ICONS](../MISSING_ICONS.md#L41), [MISSING_ASSETS](../MISSING_ASSETS.md#L243) |
| `fire_opal.webp` | Огненный опал | [MISSING_ICONS](../MISSING_ICONS.md#L42), [MISSING_ASSETS](../MISSING_ASSETS.md#L238) |
| `fire_ruby.webp` | Огненный рубин | [MISSING_ICONS](../MISSING_ICONS.md#L43), [MISSING_ASSETS](../MISSING_ASSETS.md#L296) |
| `forest_amber.webp` | Лесной янтарь | [MISSING_ICONS](../MISSING_ICONS.md#L44) |
| `forest_dry_leaf.webp` | Сухой лист | [MISSING_ICONS](../MISSING_ICONS.md#L45) |
| `forest_mushroom.webp` | Сумеречный гриб | [MISSING_ICONS](../MISSING_ICONS.md#L46) |
| `forest_pebble.webp` | Камешек | [MISSING_ICONS](../MISSING_ICONS.md#L47) |
| `forest_twig.webp` | Сухая ветка | [MISSING_ICONS](../MISSING_ICONS.md#L48) |
| `frost_gland.webp` | Морозная железа | [MISSING_ICONS](../MISSING_ICONS.md#L49), [MISSING_ASSETS](../MISSING_ASSETS.md#L266) |
| `frost_scale.webp` | Морозная чешуя | [MISSING_ICONS](../MISSING_ICONS.md#L50), [MISSING_ASSETS](../MISSING_ASSETS.md#L263) |
| `fungal_cap.webp` | Грибная шляпка | [MISSING_ICONS](../MISSING_ICONS.md#L51), [MISSING_ASSETS](../MISSING_ASSETS.md#L282) |
| `fungal_fiber.webp` | Грибное волокно | [MISSING_ICONS](../MISSING_ICONS.md#L52), [MISSING_ASSETS](../MISSING_ASSETS.md#L285) |
| `fungal_spores.webp` | Грибные споры | [MISSING_ICONS](../MISSING_ICONS.md#L53), [MISSING_ASSETS](../MISSING_ASSETS.md#L281) |
| `ghost_glass.webp` | Призрачное стекло | [MISSING_ICONS](../MISSING_ICONS.md#L86), [MISSING_ASSETS](../MISSING_ASSETS.md#L277) |
| `glow_lichen.webp` | Светящийся лишайник | [MISSING_ICONS](../MISSING_ICONS.md#L87), [MISSING_ASSETS](../MISSING_ASSETS.md#L286) |
| `golem_rivet.webp` | Заклёпка голема | [MISSING_ICONS](../MISSING_ICONS.md#L88), [MISSING_ASSETS](../MISSING_ASSETS.md#L290) |
| `granite.webp` | Гранит | [MISSING_ICONS](../MISSING_ICONS.md#L89), [MISSING_ASSETS](../MISSING_ASSETS.md#L217) |
| `guano.webp` | Гуано | [MISSING_ICONS](../MISSING_ICONS.md#L90), [MISSING_ASSETS](../MISSING_ASSETS.md#L214) |
| `guardian_core.webp` | Ядро стража | [MISSING_ICONS](../MISSING_ICONS.md#L91), [MISSING_ASSETS](../MISSING_ASSETS.md#L218) |
| `guild_exit_permit.webp` | Пропуск гильдии | [MISSING_ICONS](../MISSING_ICONS.md#L92) |
| `ice_quartz.webp` | Ледяной кварц | [MISSING_ICONS](../MISSING_ICONS.md#L93), [MISSING_ASSETS](../MISSING_ASSETS.md#L264) |
| `iron_ingot.webp` | Железный слиток | [MISSING_ICONS](../MISSING_ICONS.md#L94), [MISSING_ASSETS](../MISSING_ASSETS.md#L220) |
| `iron_ore.webp` | Железная руда | [MISSING_ICONS](../MISSING_ICONS.md#L95), [MISSING_ASSETS](../MISSING_ASSETS.md#L215) |
| `ironbark.webp` | Железная кора | [MISSING_ICONS](../MISSING_ICONS.md#L96), [MISSING_ASSETS](../MISSING_ASSETS.md#L261) |
| `kitchen_recipe_scroll.png` | Общий свиток рецепта Свёрнутый кухонный рецепт с бечёвкой и маленьким знаком ложки на печати. | [MISSING_ICONS](../MISSING_ICONS.md#L97), [MISSING_ASSETS](../MISSING_ASSETS.md#L127) |
| `lapis_lazuli.webp` | Лазурит | [MISSING_ICONS](../MISSING_ICONS.md#L98), [MISSING_ASSETS](../MISSING_ASSETS.md#L269) |
| `limestone.webp` | Известняк | [MISSING_ICONS](../MISSING_ICONS.md#L99), [MISSING_ASSETS](../MISSING_ASSETS.md#L249) |
| `living_drop.webp` | Живая капля | [MISSING_ICONS](../MISSING_ICONS.md#L100), [MISSING_ASSETS](../MISSING_ASSETS.md#L202) |
| `lock_spring.webp` | Пружина замка | [MISSING_ICONS](../MISSING_ICONS.md#L101), [MISSING_ASSETS](../MISSING_ASSETS.md#L224) |
| `lodestone.webp` | Магнитный камень | [MISSING_ICONS](../MISSING_ICONS.md#L102), [MISSING_ASSETS](../MISSING_ASSETS.md#L292) |
| `magma_ash.webp` | Вулканический пепел | [MISSING_ICONS](../MISSING_ICONS.md#L103), [MISSING_ASSETS](../MISSING_ASSETS.md#L297) |
| `magma_pearl.webp` | Магмовая жемчужина | [MISSING_ICONS](../MISSING_ICONS.md#L104), [MISSING_ASSETS](../MISSING_ASSETS.md#L294) |
| `malachite.webp` | Малахит | [MISSING_ICONS](../MISSING_ICONS.md#L105), [MISSING_ASSETS](../MISSING_ASSETS.md#L308) |
| `mana_dust.webp` | Пыль маны | [MISSING_ICONS](../MISSING_ICONS.md#L106), [MISSING_ASSETS](../MISSING_ASSETS.md#L275) |
| `mica.webp` | Слюда | [MISSING_ICONS](../MISSING_ICONS.md#L107), [MISSING_ASSETS](../MISSING_ASSETS.md#L279) |
| `mimic_tooth.webp` | Зуб мимика | [MISSING_ICONS](../MISSING_ICONS.md#L108), [MISSING_ASSETS](../MISSING_ASSETS.md#L223) |
| `mithril_ingot.webp` | Мифриловый слиток | [MISSING_ICONS](../MISSING_ICONS.md#L109), [MISSING_ASSETS](../MISSING_ASSETS.md#L289) |
| `mithril_ore.webp` | Мифриловая руда | [MISSING_ICONS](../MISSING_ICONS.md#L110), [MISSING_ASSETS](../MISSING_ASSETS.md#L288) |
| `molten_glass.webp` | Вулканическое стекло | [MISSING_ICONS](../MISSING_ICONS.md#L111), [MISSING_ASSETS](../MISSING_ASSETS.md#L298) |
| `momo_magic_compass.png` | Магический компас Момо Иконка того же компаса для сумки. Прозрачный квадрат 256 × 256. | [MISSING_ICONS](../MISSING_ICONS.md#L112), [MISSING_EMOTIONS](../MISSING_EMOTIONS.md#L33) |
| `moonstone.webp` | Лунный камень | [MISSING_ICONS](../MISSING_ICONS.md#L113), [MISSING_ASSETS](../MISSING_ASSETS.md#L241) |
| `moss.webp` | Пещерный мох | [MISSING_ICONS](../MISSING_ICONS.md#L114), [MISSING_ASSETS](../MISSING_ASSETS.md#L245) |
| `moth_antenna.webp` | Усик мотылька | [MISSING_ICONS](../MISSING_ICONS.md#L115), [MISSING_ASSETS](../MISSING_ASSETS.md#L244) |
| `moth_powder.webp` | Пыльца мотылька | [MISSING_ICONS](../MISSING_ICONS.md#L116), [MISSING_ASSETS](../MISSING_ASSETS.md#L240) |
| `moth_wing.webp` | Крыло мотылька | [MISSING_ICONS](../MISSING_ICONS.md#L117), [MISSING_ASSETS](../MISSING_ASSETS.md#L239) |
| `mycelium.webp` | Грибница | [MISSING_ICONS](../MISSING_ICONS.md#L118), [MISSING_ASSETS](../MISSING_ASSETS.md#L283) |
| `obsidian.webp` | Обсидиан | [MISSING_ICONS](../MISSING_ICONS.md#L119), [MISSING_ASSETS](../MISSING_ASSETS.md#L207) |
| `onyx.webp` | Оникс | [MISSING_ICONS](../MISSING_ICONS.md#L120), [MISSING_ASSETS](../MISSING_ASSETS.md#L301) |
| `pear_walnut_salad.webp` | Ломтики груши, сыр и грецкие орехи на светлой тарелке. | [MISSING_ICONS](../MISSING_ICONS.md#L121), [MISSING_ASSETS](../MISSING_ASSETS.md#L128) |
| `peat.webp` | Торф | [MISSING_ICONS](../MISSING_ICONS.md#L122), [MISSING_ASSETS](../MISSING_ASSETS.md#L246) |
| `phosphor_dust.webp` | Фосфорная пыль | [MISSING_ICONS](../MISSING_ICONS.md#L123), [MISSING_ASSETS](../MISSING_ASSETS.md#L213) |
| `pumice.webp` | Пемза | [MISSING_ICONS](../MISSING_ICONS.md#L124), [MISSING_ASSETS](../MISSING_ASSETS.md#L295) |
| `quartz.webp` | Кварц | [MISSING_ICONS](../MISSING_ICONS.md#L125), [MISSING_ASSETS](../MISSING_ASSETS.md#L270) |
| `queen_eye.webp` | queen eye | [MISSING_ASSETS](../MISSING_ASSETS.md#L449) |
| `rat_hide.webp` | Крысиная шкура | [MISSING_ICONS](../MISSING_ICONS.md#L126), [MISSING_ASSETS](../MISSING_ASSETS.md#L251) |
| `rat_tail.webp` | Крысиный хвост | [MISSING_ICONS](../MISSING_ICONS.md#L127), [MISSING_ASSETS](../MISSING_ASSETS.md#L252) |
| `rat_whisker.webp` | Крысиный ус | [MISSING_ICONS](../MISSING_ICONS.md#L128), [MISSING_ASSETS](../MISSING_ASSETS.md#L253) |
| `root_fiber.webp` | Корневое волокно | [MISSING_ICONS](../MISSING_ICONS.md#L129), [MISSING_ASSETS](../MISSING_ASSETS.md#L258) |
| `rough_twine.webp` | Грубая бечёвка | [MISSING_ICONS](../MISSING_ICONS.md#L130), [MISSING_ASSETS](../MISSING_ASSETS.md#L255) |
| `rune_shard.webp` | Осколок руны | [MISSING_ICONS](../MISSING_ICONS.md#L131), [MISSING_ASSETS](../MISSING_ASSETS.md#L219) |
| `salt_crystal.webp` | Кристалл соли | [MISSING_ICONS](../MISSING_ICONS.md#L132), [MISSING_ASSETS](../MISSING_ASSETS.md#L274) |
| `shadow_hide.webp` | Теневая шкура | [MISSING_ICONS](../MISSING_ICONS.md#L133), [MISSING_ASSETS](../MISSING_ASSETS.md#L300) |
| `shadow_silk.webp` | Теневой шёлк | [MISSING_ICONS](../MISSING_ICONS.md#L134), [MISSING_ASSETS](../MISSING_ASSETS.md#L304) |
| `silk_cocoon.webp` | Шёлковый кокон | [MISSING_ICONS](../MISSING_ICONS.md#L135), [MISSING_ASSETS](../MISSING_ASSETS.md#L230) |
| `silver_ore.webp` | Серебряная руда | [MISSING_ICONS](../MISSING_ICONS.md#L136), [MISSING_ASSETS](../MISSING_ASSETS.md#L278) |
| `silver_thread.webp` | Серебряная нить | [MISSING_ICONS](../MISSING_ICONS.md#L137), [MISSING_ASSETS](../MISSING_ASSETS.md#L242) |
| `silver_wire.webp` | Серебряная проволока | [MISSING_ICONS](../MISSING_ICONS.md#L138), [MISSING_ASSETS](../MISSING_ASSETS.md#L226) |
| `silverleaf.webp` | Серебролист | [MISSING_ICONS](../MISSING_ICONS.md#L139) |
| `slick_gel.webp` | Скользкий гель | [MISSING_ICONS](../MISSING_ICONS.md#L140), [MISSING_ASSETS](../MISSING_ASSETS.md#L247) |
| `slime_core.webp` | Ядро слизи | [MISSING_ICONS](../MISSING_ICONS.md#L141), [MISSING_ASSETS](../MISSING_ASSETS.md#L199) |
| `slime_gel.webp` | Слизистый гель | [MISSING_ICONS](../MISSING_ICONS.md#L142), [MISSING_ASSETS](../MISSING_ASSETS.md#L197) |
| `snow_crystal.webp` | Снежный кристалл | [MISSING_ICONS](../MISSING_ICONS.md#L143), [MISSING_ASSETS](../MISSING_ASSETS.md#L267) |
| `soft_resin.webp` | Мягкая смола | [MISSING_ICONS](../MISSING_ICONS.md#L144), [MISSING_ASSETS](../MISSING_ASSETS.md#L201) |
| `spark_fragment.webp` | Осколок искры | [MISSING_ICONS](../MISSING_ICONS.md#L145), [MISSING_ASSETS](../MISSING_ASSETS.md#L280) |
| `spider_eye.webp` | Паучий глаз | [MISSING_ICONS](../MISSING_ICONS.md#L146), [MISSING_ASSETS](../MISSING_ASSETS.md#L229) |
| `spider_fang.webp` | Паучье жало | [MISSING_ICONS](../MISSING_ICONS.md#L147), [MISSING_ASSETS](../MISSING_ASSETS.md#L231) |
| `spider_silk.webp` | Паучий шёлк | [MISSING_ICONS](../MISSING_ICONS.md#L148), [MISSING_ASSETS](../MISSING_ASSETS.md#L227) |
| `stalker_claw.webp` | Коготь охотника | [MISSING_ICONS](../MISSING_ICONS.md#L149), [MISSING_ASSETS](../MISSING_ASSETS.md#L299) |
| `stalker_tendon.webp` | Сухожилие охотника | [MISSING_ICONS](../MISSING_ICONS.md#L150), [MISSING_ASSETS](../MISSING_ASSETS.md#L303) |
| `stone.webp` | Камень | [MISSING_ICONS](../MISSING_ICONS.md#L151), [MISSING_ASSETS](../MISSING_ASSETS.md#L216) |
| `sulfur.webp` | Сера | [MISSING_ICONS](../MISSING_ICONS.md#L152), [MISSING_ASSETS](../MISSING_ASSETS.md#L236) |
| `toxic_pollen.webp` | Ядовитая пыльца | [MISSING_ICONS](../MISSING_ICONS.md#L153), [MISSING_ASSETS](../MISSING_ASSETS.md#L284) |
| `trail_sandwich.webp` | Походный бутерброд с сыром и солёным огурцом. | [MISSING_ICONS](../MISSING_ICONS.md#L154), [MISSING_ASSETS](../MISSING_ASSETS.md#L120) |
| `tree_sap.webp` | Древесный сок | [MISSING_ICONS](../MISSING_ICONS.md#L155), [MISSING_ASSETS](../MISSING_ASSETS.md#L260) |
| `venom_gland.webp` | Ядовитая железа | [MISSING_ICONS](../MISSING_ICONS.md#L156), [MISSING_ASSETS](../MISSING_ASSETS.md#L228) |
| `verdigris.webp` | Медная патина | [MISSING_ICONS](../MISSING_ICONS.md#L157), [MISSING_ASSETS](../MISSING_ASSETS.md#L309) |
| `wet_clay.webp` | Влажная глина | [MISSING_ICONS](../MISSING_ICONS.md#L158), [MISSING_ASSETS](../MISSING_ASSETS.md#L248) |
| `wisp_core.webp` | Ядро светляка | [MISSING_ICONS](../MISSING_ICONS.md#L159), [MISSING_ASSETS](../MISSING_ASSETS.md#L276) |
| `wood.webp` | Древесина | [MISSING_ICONS](../MISSING_ICONS.md#L160), [MISSING_ASSETS](../MISSING_ASSETS.md#L221) |
| `worn_leather.webp` | Потёртая кожа | [MISSING_ICONS](../MISSING_ICONS.md#L161), [MISSING_ASSETS](../MISSING_ASSETS.md#L225) |

### `game/images/ui/inventory/`

| Файл | Что создать | Источник |
| --- | --- | --- |
| `sort_ascending.webp` | Стрелка вверх 256 × 256 · Стрелка вверх · Средний | [MISSING_ICONS](../MISSING_ICONS.md#L166), [MISSING_ASSETS](../MISSING_ASSETS.md#L113) |
| `sort_descending.webp` | Стрелка вниз 256 × 256 · Стрелка вниз · Средний | [MISSING_ICONS](../MISSING_ICONS.md#L167), [MISSING_ASSETS](../MISSING_ASSETS.md#L114) |
| `sort_name.webp` | Алфавит 256 × 256 · Сортировка по алфавиту · Средний | [MISSING_ICONS](../MISSING_ICONS.md#L168), [MISSING_ASSETS](../MISSING_ASSETS.md#L110) |
| `sort_price.webp` | Монета 256 × 256 · Монета · Средний | [MISSING_ICONS](../MISSING_ICONS.md#L169), [MISSING_ASSETS](../MISSING_ASSETS.md#L111) |
| `sort_quantity.webp` | Стопка предметов 256 × 256 · Три предмета в стопке · Средний | [MISSING_ICONS](../MISSING_ICONS.md#L170), [MISSING_ASSETS](../MISSING_ASSETS.md#L112) |
| `tab_keys.webp` | Ключи 256 × 256 · Связка ключей · Средний | [MISSING_ICONS](../MISSING_ICONS.md#L171), [MISSING_ASSETS](../MISSING_ASSETS.md#L109) |
| `tab_quest.webp` | Свиток задания 256 × 256 · Свиток задания · Средний | [MISSING_ICONS](../MISSING_ICONS.md#L172), [MISSING_ASSETS](../MISSING_ASSETS.md#L108) |
