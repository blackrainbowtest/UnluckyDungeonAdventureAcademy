# Дерево проекта UDAA

Дерево отражает файлы ветки рефакторинга. Ресурсы раскрываются ниже. Локальные пользовательские сохранения, игнорируемые артефакты Ren’Py и служебные данные Git хранятся вне состава исходников.

```text
.
├── .vs/
│   └── slnx.sqlite
├── .vscode/
│   └── settings.json
├── docs/
│   ├── ITEM_POWER.md
│   ├── PROJECT.md
│   ├── README.md
│   ├── architecture/
│   │   ├── AGENTS.md
│   │   ├── ARCHITECTURE.md
│   │   ├── MODULE_DEPENDENCIES.md
│   │   └── PROJECT_TREE.md
│   ├── archive/
│   │   └── TELEGRAM_POST.md
│   ├── assets/
│   │   ├── ACADEMY_INSTRUCTORS.md
│   │   ├── MISSING_ASSETS.md
│   │   └── MUSIC_SUNO.md
│   ├── combat-effects/
│   ├── design/
│   │   ├── combat-radial.png
│   │   ├── fire-ui.jpg
│   │   ├── previews/
│   │   │   ├── item-comparison.png
│   │   │   ├── item-effect.png
│   │   │   ├── ring-compareslot.png
│   │   │   ├── ring-leftcheck.png
│   │   │   └── ring-rightcheck.png
│   │   └── water-ui.jpg
│   ├── ideas/
│   │   └── UDAA_progression_ideas.md
│   ├── qa/
│   │   ├── REVIEW.md
│   │   └── debug_list.md
│   ├── story/
│   │   ├── DAY_02_03_GUILD_STORY.md
│   │   └── STORY.md
│   └── tasks/
│       ├── COMBAT_EFFECTS.md
│       ├── LIVING_ACADEMY.md
│       ├── MAGIC.md
│       ├── README.md
│       ├── RPG_BALANCE_ALCHEMY_PLAN.md
│       ├── STORY_ART.md
│       ├── UDAA_UI_UX_Redesign_Spec.md
│       ├── UDAA_UI_UX_Redesign_Spec.pdf
│       └── udaa_daily_routine.md
├── game/
│   ├── characters/
│   │   ├── aurelia.rpy
│   │   ├── commercial.rpy
│   │   ├── director.rpy
│   │   ├── eileen.rpy
│   │   ├── functions.rpy
│   │   ├── instructor.rpy
│   │   ├── ironclad.rpy
│   │   ├── liriel.rpy
│   │   ├── merchant.rpy
│   │   ├── momo.rpy
│   │   ├── morvel.rpy
│   │   ├── nyra.rpy
│   │   ├── registry.rpy
│   │   ├── tv_presenter.rpy
│   │   └── unknown_student.rpy
│   ├── core/
│   │   ├── calendar.rpy
│   │   ├── game_music.rpy
│   │   ├── game_sounds.rpy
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
│   │   │   ├── alchemy.rpy
│   │   │   ├── craft_progress.rpy
│   │   │   ├── forge_catalog.rpy
│   │   │   ├── forge_controller.rpy
│   │   │   ├── forge_logic.rpy
│   │   │   ├── forge_screen.rpy
│   │   │   ├── masters.rpy
│   │   │   ├── stages.rpy
│   │   │   └── tonics.rpy
│   │   ├── dungeons/
│   │   │   ├── aurelia_sewer.rpy
│   │   │   ├── beginner_forest.rpy
│   │   │   ├── cave_bestiary.rpy
│   │   │   ├── cave_packs.rpy
│   │   │   ├── dungeon_controls.rpy
│   │   │   ├── dungeon_map.rpy
│   │   │   ├── expedition.rpy
│   │   │   ├── starter_cave.rpy
│   │   │   ├── starter_cave_catalog.rpy
│   │   │   ├── starter_cave_controller.rpy
│   │   │   ├── starter_cave_screen.rpy
│   │   │   ├── starter_cave_view.rpy
│   │   │   ├── training_run.rpy
│   │   │   └── training_screen.rpy
│   │   ├── economy/
│   │   │   ├── cafeteria_shop.rpy
│   │   │   ├── shop.rpy
│   │   │   ├── shop_screen.rpy
│   │   │   └── wallet.rpy
│   │   ├── encyclopedia/
│   │   │   ├── monster_encyclopedia.rpy
│   │   │   └── monster_encyclopedia_screen.rpy
│   │   ├── equipment/
│   │   │   ├── catalog.rpy
│   │   │   ├── equipment.rpy
│   │   │   └── equipment_screen.rpy
│   │   ├── events/
│   │   │   └── alive.rpy
│   │   ├── inventory/
│   │   │   ├── inventory.rpy
│   │   │   ├── inventory_screen.rpy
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
│   │   │   ├── player.rpy
│   │   │   ├── player_panels.rpy
│   │   │   └── satiety.rpy
│   │   ├── quests/
│   │   │   ├── aurelia_quest.rpy
│   │   │   ├── guild_progress.rpy
│   │   │   ├── quest_board.rpy
│   │   │   ├── quest_catalog.rpy
│   │   │   └── quest_logic.rpy
│   │   ├── relationships/
│   │   │   ├── aurelia_food_screen.rpy
│   │   │   ├── aurelia_state.rpy
│   │   │   ├── contacts.rpy
│   │   │   ├── contacts_screen.rpy
│   │   │   ├── npc_profiles.rpy
│   │   │   ├── npc_profiles_screen.rpy
│   │   │   ├── relationship_schedules.rpy
│   │   │   └── social.rpy
│   │   └── squad/
│   │       ├── squad.rpy
│   │       └── squad_screen.rpy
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
│   │   │   ├── guild_registration.rpy
│   │   │   ├── momo_morning_guide.rpy
│   │   │   ├── morning.rpy
│   │   │   ├── school_day.rpy
│   │   │   └── training_dungeon.rpy
│   │   ├── day_03/
│   │   │   ├── beginner_forest_route.rpy
│   │   │   └── guild_lessons.rpy
│   │   ├── alive_event_catalog.rpy
│   │   ├── alive_events.rpy
│   │   ├── aurelia_aspect.rpy
│   │   ├── aurelia_holy.rpy
│   │   ├── aurelia_sewer.rpy
│   │   ├── combat_intro.rpy
│   │   ├── ironclad.rpy
│   │   ├── kitchen_entry.rpy
│   │   ├── momo_dialogues.rpy
│   │   ├── momo_free_roam.rpy
│   │   ├── momo_rps.rpy
│   │   ├── morvel.rpy
│   │   ├── npc_food_gifts.rpy
│   │   ├── social_topics.rpy
│   │   └── world_events.rpy
│   ├── tests/
│   │   ├── zz_alive_smoke.rpy
│   │   ├── zz_aurelia_aspect_smoke.rpy
│   │   ├── zz_aurelia_holy_smoke.rpy
│   │   ├── zz_cave_depth_smoke.rpy
│   │   ├── zz_character_registry.rpy
│   │   ├── zz_contact_delivery.rpy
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
│   │   ├── zz_guild_story_smoke.rpy
│   │   ├── zz_guild_followup_smoke.rpy
│   │   ├── zz_ironclad_character_smoke.rpy
│   │   ├── zz_lockpicking_smoke.rpy
│   │   ├── zz_momo_morning_smoke.rpy
│   │   ├── zz_momo_rps_smoke.rpy
│   │   ├── zz_quest_system_smoke.rpy
│   │   ├── zz_social.rpy
│   │   ├── zz_rpg_smoke.rpy
│   │   ├── zz_satiety_smoke.rpy
│   │   ├── zz_squad_smoke.rpy
│   │   ├── zz_starter_cave_random_smoke.rpy
│   │   └── zz_suite.rpy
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
│   │   │   ├── aurelia_holy.rpy
│   │   │   ├── contact_gifts.rpy
│   │   │   ├── calendar.rpy
│   │   │   ├── cave_bestiary.rpy
│   │   │   ├── cheat_menu.rpy
│   │   │   ├── combat_achievements.rpy
│   │   │   ├── combat_passives.rpy
│   │   │   ├── combat_redesign.rpy
│   │   │   ├── common.rpy
│   │   │   ├── cooking_inventory_battle.rpy
│   │   │   ├── equipment.rpy
│   │   │   ├── food_replies.rpy
│   │   │   ├── food_trade.rpy
│   │   │   ├── forge.rpy
│   │   │   ├── inventory.rpy
│   │   │   ├── ironclad.rpy
│   │   │   ├── lockpicking.rpy
│   │   │   ├── momo_dialogues.rpy
│   │   │   ├── momo_free_roam.rpy
│   │   │   ├── npc_profiles.rpy
│   │   │   ├── options.rpy
│   │   │   ├── profile_and_tools.rpy
│   │   │   ├── satiety.rpy
│   │   │   ├── quests.rpy
│   │   │   ├── screens.rpy
│   │   │   ├── social.rpy
│   │   │   ├── script.rpy
│   │   │   ├── starter_cave.rpy
│   │   │   └── world_map.rpy
│   │   └── None/
│   │       └── common.rpym
│   ├── ui/
│   │   ├── dialogue.rpy
│   │   ├── hud.rpy
│   │   ├── player_panel.rpy
│   │   ├── modal_buttons.rpy
│   │   ├── scene_assets.rpy
│   │   ├── story_media.rpy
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
├── android-downloading.jpg
├── android-icon_background.png
├── android-icon_foreground.png
├── android-presplash.jpg
├── android.json
├── android.keystore
└── bundle.keystore
```

<details>
<summary>Прежняя структура ресурсов до перехода на WebP</summary>

```text
.
└── game/
    ├── audio/
    │   ├── sfx/
    │   │   ├── strikes/ [12 вариантов физических ударов]
    │   │   ├── ud_*.ogg
    │   │   └── treasure_*.wav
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
        │   │       ├── combat/
        │   │       │   └── aurelia_combat.png
        │   │       ├── aurelia_confused.png
        │   │       ├── aurelia_curious.png
        │   │       ├── aurelia_explaining.png
        │   │       ├── aurelia_farewell.png
        │   │       ├── aurelia_greeting.png
        │   │       ├── aurelia_listening.png
        │   │       ├── aurelia_neutral.png
        │   │       ├── aurelia_talking.png
        │   │       ├── aurelia_thinking.png
        │   │       ├── aurelia_warm_smile.png
        │   │       └── aurelia_worried.png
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
        │   │       │   ├── nyra_combat.png
        │   │       │   ├── nyra_combat_attack.png
        │   │       │   ├── nyra_combat_dark_cast.png
        │   │       │   ├── nyra_combat_guard.png
        │   │       │   └── nyra_combat_heal_cast.png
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
        │   │   ├── bread.png
        │   │   ├── bread_with_jam.png
        │   │   ├── health_potion.png
        │   │   ├── mana_potion.png
        │   │   └── strawberry_jam.png
        │   └── small/
        │       ├── academy_key.png
        │       ├── apple.png
        │       ├── apple_oat_crumble.png
        │       ├── baked_apple.png
        │       ├── berry_dessert.png
        │       ├── berry_oatmeal.png
        │       ├── berry_preserves.png
        │       ├── black_pepper.png
        │       ├── blue_steel_ingot.png
        │       ├── blueberries.png
        │       ├── blueberry_curd.png
        │       ├── blueberry_toast.png
        │       ├── bread.png
        │       ├── bread_with_jam.png
        │       ├── bronze_ingot.png
        │       ├── brushwood.png
        │       ├── butter.png
        │       ├── cabbage.png
        │       ├── carrot.png
        │       ├── cheese.png
        │       ├── cheese_flatbread.png
        │       ├── cheese_toast.png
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
        │       ├── honey.png
        │       ├── honey_apple.png
        │       ├── honey_oatmeal.png
        │       ├── hunter_pita.png
        │       ├── leather_strip.png
        │       ├── lemon.png
        │       ├── lemon_fish_salad.png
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
        │       ├── plum.png
        │       ├── plum_cheese_toast.png
        │       ├── plum_compote.png
        │       ├── potato.png
        │       ├── rosemary.png
        │       ├── rosemary_potatoes.png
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
        │       ├── tomato.png
        │       ├── tomato_flatbread.png
        │       ├── tomato_paste.png
        │       ├── vegetable_soup.png
        │       ├── walnut_porridge.png
        │       └── walnuts.png
        ├── locations/
        │   ├── dungeons/
        │   │   ├── plain_dead_end.png
        │   │   ├── plain_forward.png
        │   │   ├── plain_forward_left.png
        │   │   ├── plain_forward_left_right.png
        │   │   ├── plain_forward_right.png
        │   │   ├── plain_left.png
        │   │   ├── plain_left_right.png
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
        │   └── academy_map.webp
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
            │   ├── common_chest.png
            │   ├── common_chest_empty.png
            │   ├── common_chest_open.png
            │   ├── guardian_chest.png
            │   ├── guardian_chest_empty.png
            │   ├── guardian_chest_open.png
            │   ├── health_stash.png
            │   ├── inspect.png
            │   ├── lockpick.png
            │   ├── mana_stash.png
            │   ├── ore_vein.png
            │   ├── tin_vein.png
            │   ├── trapped_bundle.png
            │   ├── travelers_skeleton.png
            │   └── unlock_key.png
            ├── computer/
            │   └── monitor.png
            ├── encyclopedia/
            │   ├── search.webp
            │   ├── star_empty.webp
            │   └── star_filled.webp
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
            │   ├── eye_closed.png
            │   ├── eye_closed_hover.png
            │   ├── eye_open.png
            │   ├── eye_open_hover.png
            │   ├── hud_courtyard.png
            │   ├── hud_courtyard_hover.png
            │   ├── hud_hp_bg.png
            │   ├── hud_hp_fill.png
            │   ├── hud_hp_icon.png
            │   ├── hud_inventory.png
            │   ├── hud_inventory_hover.png
            │   ├── hud_map.png
            │   ├── hud_map_hover.png
            │   ├── hud_mp_bg.png
            │   ├── hud_mp_fill.png
            │   ├── hud_mp_icon.png
            │   ├── hud_panel.png
            │   ├── hud_panel_avatar_bg.png
            │   ├── hud_skills.png
            │   ├── hud_skills_hover.png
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

## Назначение скриптов

Пути относительно `game/`. Зависимости модулей описаны в [MODULE_DEPENDENCIES.md](MODULE_DEPENDENCIES.md).

| Скрипт | Назначение |
| --- | --- |
| `characters/registry.rpy` | Каталог, выборка профилей и регистрация изображений. |
| `characters/functions.rpy` | Получение имён, аватаров, портретов и спрайтов. |
| `characters/*.rpy` | Объявления говорящих и данные отдельных персонажей. |
| `core/calendar.rpy` | Календарь, вычисление часа и даты, чтение времени. |
| `core/game_music.rpy` | Продолжение партии, очередь музыки и восстановление трека. |
| `core/game_sounds.rpy` | Выбор оружия до износа, звуковые каналы и воспроизведение в момент попадания. |
| `core/save_load.rpy` | Порядок обработчиков загрузки и глобальный сценарий after_load. |
| `debug/cheat_menu.rpy` | Экран и действия разработчика. |
| `features/academy/academy_cycle.rpy` | Регистрация в академии, выдача ключа, доступ в комнату и допуск к практике. |
| `features/academy/academy_schedule.rpy` | Расписание, окна занятий и обеда, завершение предметов. |
| `features/academy/instructors.rpy` | Имена инструкторов и подключение спрайтов для уроков. |
| `features/academy/cafeteria_screen.rpy` | Экраны столовой, ожидания и выбора еды. |
| `features/achievements/achievement_screen.rpy` | Журнал, карточки и уведомления достижений. |
| `features/achievements/achievements.rpy` | Каталог, ранги, прогресс и восстановление достижений. |
| `features/combat/battle_visuals.rpy` | Подготовка рывка, сжатие, растяжение, четыре следа, волна, ветер, искры и смещение камеры. |
| `features/combat/combat_controls.rpy` | Общие боевые виджеты, справка и текст прогноза. |
| `features/combat/combat_passives.rpy` | Таблица пассивов, применение эффектов и кража ключей. |
| `features/combat/dungeon_combat.rpy` | Общие формулы боя, характеристики врагов, спрайты и аварийный рывок. |
| `features/combat/squad_battle_controller.rpy` | Точки входа боя, цикл ходов, возврат результата и состояние сессии. |
| `features/combat/squad_battle_screen.rpy` | Поле боя, отрисовка состояния и выбор действий. |
| `features/combat/squad_combat.rpy` | Модель SquadCombat, очередь ходов, эффекты, цели и формулы. |
| `features/cooking/food_catalog.rpy` | Блюда, ингредиенты, рецепты, свитки и подписи бонусов. |
| `features/cooking/kitchen_controller.rpy` | Обычный цикл кухни, эксперимент и завершение попытки. |
| `features/cooking/kitchen_ingredients_screen.rpy` | Слоты ингредиентов, выбор предметов и книга рецептов. |
| `features/cooking/kitchen_logic.rpy` | Свободный и учебный режимы, состояние рецептов, тайминг и порции. |
| `features/cooking/kitchen_screen.rpy` | Рабочее место, список рецептов и общие виджеты кухни. |
| `features/cooking/kitchen_timing_screen.rpy` | Интерфейс и отрисовка испытания на тайминг. |
| `features/crafting/alchemy.rpy` | Алхимический круг, распознавание символов и ввод мышью или касанием. |
| `features/crafting/craft_progress.rpy` | Общая шкала мастерства кухни, кузницы и алхимии. |
| `features/crafting/forge_catalog.rpy` | Материалы, инструменты и рецепты кузницы и алхимии. |
| `features/crafting/forge_controller.rpy` | Контроллер кузницы, ремонта и алхимического верстака. |
| `features/crafting/forge_logic.rpy` | Подготовка, покупка материалов, успех и качество работы, варка. |
| `features/crafting/forge_screen.rpy` | Кузница, ремонт, материалы, стол алхимии и закупки. |
| `features/crafting/masters.rpy` | Платное обучение, лимиты, инструменты и лавка Морвель. |
| `features/crafting/stages.rpy` | Нагрев и шитьё. |
| `features/crafting/tonics.rpy` | Размеры, эффекты и рецепты боевых зелий. |
| `features/dungeons/cave_bestiary.rpy` | Данные глубоких пещер, материалы и справочные факты. |
| `features/dungeons/cave_packs.rpy` | Генерация и запрос поддержки врага в пещере. |
| `features/dungeons/dungeon_map.rpy` | Обзор подземелий, декоративная сетка, разметка проходов и очистка сцены перед боем. |
| `features/dungeons/expedition.rpy` | Открытие, дневной сброс, завершение вылазки и доставка наград. |
| `features/dungeons/starter_cave.rpy` | Состояние, генерация, навигация, находки и выдача стартовой пещеры. |
| `features/dungeons/starter_cave_catalog.rpy` | Шаблоны комнат, враги, направления и данные находок. |
| `features/dungeons/starter_cave_controller.rpy` | Сценарный цикл стартовой пещеры и обработка итогов вылазки. |
| `features/dungeons/aurelia_sewer.rpy` | Прогресс канализации, параметры Ткачихи и награды за бои. |
| `features/dungeons/beginner_forest.rpy` | Допуск в лес, места сбора трав и результат встречи у ручья. |
| `features/dungeons/starter_cave_screen.rpy` | Действия комнаты, находок и представление карты. |
| `features/dungeons/starter_cave_view.rpy` | Варианты фонов комнат и их выбор. |
| `features/dungeons/training_run.rpy` | Состояние учебной вылазки, данные комнат и операции лабиринта. |
| `features/dungeons/training_screen.rpy` | Экран карты и меню действий учебной пещеры. |
| `features/economy/cafeteria_shop.rpy` | Меню и самостоятельный контракт покупки обеда. |
| `features/economy/shop.rpy` | Ассортимент, цены, оценка вещей, покупка и продажа. |
| `features/economy/shop_screen.rpy` | Экраны магазина академии и экспедиционной лавки. |
| `features/economy/wallet.rpy` | Начисление и списание золота в сохранённом поле инвентаря. |
| `features/encyclopedia/monster_encyclopedia.rpy` | Каталог, раскрытие и восстановление фактов о монстрах. |
| `features/encyclopedia/monster_encyclopedia_screen.rpy` | Поиск и просмотр карточек, сводок и известных фактов. |
| `features/equipment/catalog.rpy` | Слоты, таблицы вещей, цены и ранги экипировки. |
| `features/equipment/equipment.rpy` | Назначение, серийные ID, прочность, качество, модификаторы и подбор ремонта. |
| `features/equipment/equipment_screen.rpy` | Снаряжение персонажа, выбор слота и карточки предметов. |
| `features/events/alive.rpy` | Состояние случайных событий, проверка доступности, cooldown и выбор по RNG. |
| `features/inventory/inventory.rpy` | Структура стека, вместимость, перемещение, добавление и расход. |
| `features/inventory/inventory_screen.rpy` | Сумка, стеки, фильтры, карточки и drag-and-drop. |
| `features/inventory/item_actions.rpy` | Составные действия употребления еды, напитка и зелий. |
| `features/items/item_text.rpy` | Локализованный вывод имён и количества материалов. |
| `features/items/items.rpy` | Единый каталог предметов и списки ремесленных материалов. |
| `features/lockpicking/lockpicking_config.rpy` | Параметры замков, звук, изображения и геометрия. |
| `features/lockpicking/lockpicking_logic.rpy` | Сессия взлома, инструменты, RNG и завершение открытия. |
| `features/lockpicking/lockpicking_screen.rpy` | Экран замка и перетаскивание инструмента. |
| `features/lockpicking/lockpicking_transforms.rpy` | ATL и расчёт визуального движения замка. |
| `features/loot/chest_loot.rpy` | Генерация и изъятие содержимого сундуков. |
| `features/loot/chests.rpy` | Таблицы профилей и бонусов сундуков. |
| `features/loot/dungeon_rewards.rpy` | Броски экипировки и материалов за события подземелий. |
| `features/player/character_creation.rpy` | Начальные параметры, создание персонажа и обучение интерфейсу. |
| `features/player/characters.rpy` | Аватары, сведения о персонажах и справочник талантов. |
| `features/player/energy.rpy` | Капсулы энергии, расход, напитки и дневной сброс. |
| `features/player/personality.rpy` | Характеристики личности и история сюжетных выборов. |
| `features/player/player.rpy` | Параметры Найры, HP/MP, опыт, отдых, эффекты еды и статистика. |
| `features/player/player_panels.rpy` | Сборка листа персонажа, профиль, умения и таланты. |
| `features/player/satiety.rpy` | Сытость Найры и союзников, бонусы к характеристикам и предупреждение о голоде. |
| `features/quests/quest_board.rpy` | Доска, журнал, трекер и отображение статусов задач. |
| `features/quests/quest_catalog.rpy` | Категории, цели и награды заданий. |
| `features/quests/quest_logic.rpy` | Приём, сроки, состояние, события, выдача наград и восстановление. |
| `features/quests/aurelia_quest.rpy` | Допуск к заданию, повторные просьбы и выдача награды Аурелии. |
| `features/gathering/gathering.rpy` | Попытка сбора, корзина, выпадение ресурсов и выдача добычи. |
| `features/gathering/gathering_screen.rpy` | Экран сбора и управление корзиной. |
| `features/quests/guild_card.rpy` | Гильдейская карточка и действие повышения ранга. |
| `features/quests/guild_progress.rpy` | Регистрация в гильдии, ранг и допуск к сложностям. |
| `features/relationships/aurelia_state.rpy` | Знакомство, разговоры, ночной аспект, дневное лечение и пожертвования. |
| `features/relationships/aurelia_food_screen.rpy` | Выбор порций еды для приюта. |
| `features/relationships/contacts.rpy` | Список контактов и операции дружбы с Момо. |
| `features/relationships/contacts_screen.rpy` | Содержимое вкладки контактов в листе персонажа. |
| `features/relationships/npc_profiles.rpy` | Профили НПС, дружба, подарки и учёт действий. |
| `features/relationships/npc_profiles_screen.rpy` | Профили, индикаторы отношений, расписание и выбор подарка. |
| `features/relationships/relationship_schedules.rpy` | Графики НПС, подписи гостей и поиск времени встречи. |
| `features/relationships/social.rpy` | Вопросы, ответы, предпочтения Найры и встречи с НПС. |
| `features/squad/squad.rpy` | Состав, построения и полевые ресурсы отряда. |
| `features/squad/squad_screen.rpy` | Управление составом, позициями и живучестью отряда. |
| `gui.rpy` | Размеры, стили GUI, окно и варианты управления. |
| `options.rpy` | Настройки запуска, сборки, звука и расположения сохранений. |
| `screens.rpy` | Меню, сохранения, настройки, выборы, уведомления и базовые стили. |
| `script.rpy` | Старт игры, создание Найры и переход в пролог. |
| `story/alive_event_catalog.rpy` | Сценарные условия, каталог и допуск случайных событий. |
| `story/alive_events.rpy` | Реплики и действия сцен случайных событий. |
| `story/aurelia_aspect.rpy` | Дневной и ночной разговоры с Аурелией. |
| `story/aurelia_holy.rpy` | Кадры, дневные темы, просьба об игрушке и разговор после вылазки. |
| `story/aurelia_sewer.rpy` | Маршрут по канализации, бои и постановка обеих развилок. |
| `story/combat_intro.rpy` | Постановка первого боя и реплики обучения. |
| `story/day_01/academy_arrival.rpy` | Прибытие, встреча у академии и проход в здание. |
| `story/day_01/academy_director.rpy` | Разговор с директором и регистрация Найры. |
| `story/day_01/academy_intro.rpy` | Вступительная сцена на площади академии. |
| `story/day_01/assets.rpy` | Спрайты, фоны и позиции сцен первого дня. |
| `story/day_01/day_01.rpy` | Вход, завершение первого дня и состояния пролога. |
| `story/day_01/dormitory_arrival.rpy` | Вход в общежитие и первая встреча с Момо. |
| `story/day_01/dormitory_tour.rpy` | Экскурсия, знакомство и выбор игрока. |
| `story/day_01/nyra_room.rpy` | Комната Найры, телевидение и сон. |
| `story/day_02/academy_activities.rpy` | Сцены урока, инструктажа, торговца и заказа. |
| `story/day_02/cafeteria.rpy` | Сценарные действия в столовой и разговор с Аурелией. |
| `story/day_02/guild_registration.rpy` | Знакомство с Лириэль, регистрация, контракты и сдача трав. |
| `story/day_03/beginner_forest_route.rpy` | Выход с Аурелией, сбор, бой у ручья и лесная сторожка. |
| `story/day_03/morning.rpy` | Завтрак после регистрации в гильдии и обучение отслеживанию. |
| `story/day_03/guild_lessons.rpy` | Алхимия, боевая подготовка и история академии. |
| `story/day_02/momo_morning_guide.rpy` | Учебный маршрут с Момо, ошибки игрока и реакции. |
| `story/day_02/morning.rpy` | Утренние реплики, выдача ингредиентов и обучение завтраку. |
| `story/day_02/school_day.rpy` | Первая перемена, уроки, обеденный звонок и завершение дня. |
| `story/day_02/training_dungeon.rpy` | Сценарий вступительной учебной вылазки и столкновений. |
| `story/morvel.rpy` | Знакомство и разговоры с Морвель. |
| `story/ironclad.rpy` | Сцены Айронклада, разговоры и армрестлинг. |
| `story/kitchen_entry.rpy` | Выбор входа в учебную или обычную кухню. |
| `story/momo_dialogues.rpy` | Дополнительные реплики и личные темы Момо. |
| `story/momo_free_roam.rpy` | Посещения, разговоры и игра с мисками. |
| `story/momo_rps.rpy` | Повторяемый сценарий игры в камень, ножницы, бумагу. |
| `story/npc_food_gifts.rpy` | Сценарии вручения еды и реакция персонажа. |
| `story/social_topics.rpy` | Темы бесед и варианты реплик девяти знакомых. |
| `story/npc_visit_reactions.rpy` | Реплики при повторном открытии профиля и после прощаний. |
| `story/world_events.rpy` | Сюжетные события на входе в локацию и показ гостей. |
| `tests/zz_alive_smoke.rpy` | Проверки `alive_snack_smoke`, `alive_dispute_smoke`, `alive_ore_smoke`. |
| `tests/zz_aurelia_aspect_smoke.rpy` | Проверки `aurelia_aspect_smoke`, `aurelia_aspect_combat_smoke`, `aurelia_alive_smoke`. |
| `tests/zz_aurelia_holy_smoke.rpy` | Дневная встреча, пожертвования, сохранение, откат и прохождение канализации. |
| `tests/zz_cave_depth_smoke.rpy` | Проверки `cave_depth_smoke`, `cave_aggression_smoke`, `cave_two_bosses_smoke`, `cave_effect_smoke`. |
| `tests/zz_character_registry.rpy` | Проверки реестра, поз, блюд и очередей реплик. |
| `tests/zz_contact_delivery.rpy` | Проверки передачи еды через контакты и приготовления зелий. |
| `tests/zz_cheat_items_smoke.rpy` | Проверки `cheat_items_smoke`. |
| `tests/zz_combat_achievements_smoke.rpy` | Проверки `cpa_achievements_rollback`, `cpa_achievements_journal`, `cpa_achievement_reload`, `cpa_asset_paths`, `cpa_visual_results`, `cpa_combat_input`. |
| `tests/zz_combat_action_budget_smoke.rpy` | Проверки `combat_action_budget_ui`. |
| `tests/zz_combat_controls_smoke.rpy` | Проверки `combat_enemy_inspection`, `combat_controls_desktop`, `combat_controls_touch`, `combat_redesign_save_smoke`, `ui13_rollback_smoke`. |
| `tests/zz_combat_passives_smoke.rpy` | Проверки `combat_passives_smoke`. |
| `tests/zz_cooking_inventory_battle_smoke.rpy` | Проверки `cib_kitchen_progress`, `cib_atomic_purchase`, `cib_recipe_experiment`, `cib_inventory`, `cib_battle_background`, `cib_inventory_reload`, `cib_rollback`, `cib_window_aspects`. |
| `tests/zz_creation_tutorial_smoke.rpy` | Проверки `creation_tutorial_smoke`. |
| `tests/zz_dialogue_skip_smoke.rpy` | Проверки `dialogue_skip_smoke`, `redesign_choice_modes_smoke`. |
| `tests/zz_dungeon_reveal_smoke.rpy` | Проверки `dungeon_reveal_smoke`. |
| `tests/zz_dungeon_talents_smoke.rpy` | Проверки `dungeon_talents_world`, `training_invisibility_smoke`, `dungeon_talent_creation`, `dungeon_talent_combat`, `dungeon_mimic_smoke`, `dungeon_quick_dash_smoke`. |
| `tests/zz_equipment_smoke.rpy` | Проверки `equipment_smoke`, `equipment_shop_smoke`. |
| `tests/zz_food_trade_smoke.rpy` | Проверки `food_tutorial_portions_smoke`, `cooking_and_trade_smoke`, `kitchen_scroll_quality_smoke`, `equipment_drop_ranks_smoke`. |
| `tests/zz_forge_smoke.rpy` | Проверка ковки и ремонта `forge_rules_smoke`. |
| `tests/zz_guild_story_smoke.rpy` | Регистрация, уроки, сбор трав, сохранение, временный отряд и ранги. |
| `tests/zz_guild_followup_smoke.rpy` | Ветки контракта о табличках и вечерняя переписка Момо. |
| `tests/zz_ironclad_character_smoke.rpy` | Проверки `ironclad_character_smoke`, `ironclad_forgebreaker_smoke`. |
| `tests/zz_lockpicking_smoke.rpy` | Проверки `lockpicking_rules_smoke`, `lockpicking_key_smoke`, `boss_key_drop_smoke`, `chest_loot_full_bag`, `lockpicking_save_smoke`. |
| `tests/zz_momo_morning_smoke.rpy` | Проверки `momo_morning_guide_smoke`. |
| `tests/zz_momo_rps_smoke.rpy` | Проверки `momo_rps_smoke`, `contact_profile_smoke`, `dormitory_guests_smoke`, `momo_monday_kitchen_smoke`, `cafeteria_aurelia_profile_smoke`. |
| `tests/zz_quest_system_smoke.rpy` | Проверки `quest_board_smoke`, `quest_inventory_period_smoke`, `quest_save_deadline_smoke`, `quest_reward_types_smoke`, `quest_order_reload_smoke`, `quest_rollback_smoke`, `quest_copper_source_smoke`. |
| `tests/zz_social.rpy` | Проверка бесед, угощений, встреч и отмены поручений. |
| `tests/zz_rpg_smoke.rpy` | Генерация, зелья, закупка, бонусные цели, боевые реакции и старт. |
| `tests/zz_suite.rpy` | Сброс состояния между сценариями. |
| `tests/zz_satiety_smoke.rpy` | Проверки сытости, кормления союзников, смены дня, сохранения и rollback. |
| `tests/zz_squad_smoke.rpy` | Проверки `squad_management_battle_smoke`, `squad_timeline_smoke`, `squad_cave_group_smoke`, `ui13_compositions_smoke`, `ui13_downed_ally_smoke`. |
| `tests/zz_starter_cave_random_smoke.rpy` | Проверки `starter_cave_random_smoke`, `starter_cave_trap_ore_smoke`, `daily_food_smoke`. |
| `tl/None/common.rpym` | Строки движка для языка по умолчанию |
| `tl/english/academy_day.rpy` | Расписание, интерфейс и учебные действия |
| `tl/english/alive_events.rpy` | Случайные события и общие надписи |
| `tl/english/aurelia_aspect.rpy` | Реплики и аспекты Аурелии |
| `tl/english/aurelia_holy.rpy` | Дневные встречи, канализация, награда и новые таланты. |
| `tl/english/contact_gifts.rpy` | Профили знакомых и передача угощений. |
| `tl/english/calendar.rpy` | Названия времени суток |
| `tl/english/cave_bestiary.rpy` | Бестиарий и факты |
| `tl/english/cheat_menu.rpy` | Инструменты разработчика |
| `tl/english/combat_achievements.rpy` | Бой, эффекты и достижения |
| `tl/english/combat_passives.rpy` | Пассивы и их эффекты |
| `tl/english/combat_redesign.rpy` | Обновлённый UI боя и подсказки |
| `tl/english/common.rpy` | Общие строки Ren’Py и интерфейса |
| `tl/english/cooking_inventory_battle.rpy` | Кухня, сумка и связанные боевые строки |
| `tl/english/equipment.rpy` | Снаряжение, статы и связанные сделки |
| `tl/english/food_replies.rpy` | Варианты реакций на угощения |
| `tl/english/food_trade.rpy` | Еда, кухня и торговля |
| `tl/english/forge.rpy` | Группы кузницы и знаки алхимии. |
| `tl/english/inventory.rpy` | Сумка, стек и действия |
| `tl/english/ironclad.rpy` | Айронклад и кузница |
| `tl/english/lockpicking.rpy` | Замки и действия мини-игры |
| `tl/english/momo_dialogues.rpy` | Темы и реплики Момо |
| `tl/english/momo_free_roam.rpy` | Визиты к Момо и Аурелии |
| `tl/english/npc_profiles.rpy` | Профили и отношения |
| `tl/english/options.rpy` | Отображаемое имя и сведения об игре |
| `tl/english/profile_and_tools.rpy` | Профиль и инструменты |
| `tl/english/satiety.rpy` | Сытость, кормление и предупреждение о голоде. |
| `tl/english/quests.rpy` | Задания и журнал |
| `tl/english/screens.rpy` | Общие экраны и меню |
| `tl/english/social.rpy` | Темы бесед, ответы и угощения. |
| `tl/english/script.rpy` | Текст главного сценария и общие строки |
| `tl/english/starter_cave.rpy` | Данные и UI стартовой пещеры |
| `tl/english/story/day_02/academy_activities.rpy` | Сценические блоки учебных действий |
| `tl/english/story/day_02/cafeteria.rpy` | Сценические блоки столовой |
| `tl/english/story/day_02/school_day.rpy` | Сценические блоки школьного дня |
| `tl/english/story/day_02/starter_cave.rpy` | Сценические блоки стартовой пещеры |
| `tl/english/story/day_02/training_dungeon.rpy` | Сценические блоки учебной пещеры |
| `tl/english/world_map.rpy` | Мировая карта |
| `ui/dialogue.rpy` | Панель реплик, портреты и быстрые действия диалога. |
| `ui/hud.rpy` | Общий HUD, календарь, панель ресурсов и видимость слоёв. |
| `ui/player_panel.rpy` | Переиспользуемая рамка экранов листа персонажа. |
| `ui/modal_buttons.rpy` | Общие стили кнопок модальных окон и размеры для сенсорных экранов. |
| `ui/tutorial_focus.rpy` | Подсказка после промахов и прямоугольное выделение обязательного действия. |
| `ui/scene_assets.rpy` | Общий поиск звука, фонов и спрайтов. |
| `ui/story_media.rpy` | Переписка на телефоне и полноэкранная постановка телевизора. |
| `ui/room_computer.rpy` | Рабочий стол компьютера Найры и вход в энциклопедию. |
| `ui/sprite_animations.rpy` | Переиспользуемые движения и выходы спрайтов. |
| `ui_helpers.rpy` | Файл содержит заголовок из комментариев. |
| `world/academy.rpy` | Вход в локацию, фон, презентация и продолжение HUD. |
| `world/day_cycle.rpy` | Смена даты, сброс дневных зависимостей и сон. |
| `world/location_hud.rpy` | Локальные меню, действия, расписание и маршруты. |
| `world/locations.rpy` | Каталог локаций, связи маршрутов и состояние доступности. |
| `world/rest_controller.rpy` | Повторяемый переход времени, сон и экран кровати. |
| `world/travel_ui.rpy` | Переиспользуемая кнопка движения. |
| `world/world_map.rpy` | Карта мира, направления и отображение маршрута. |

## Карта физической атаки

1. `game/features/combat/squad_combat.rpy` проверяет команду, списывает действие и завершает ход при исчерпании основных действий. Отдельный ход от экипировки сохраняется.
2. `game/features/combat/battle_visuals.rpy` запоминает тип оружия до износа и собирает результат. Время подготовки входит в подлёт. Быстрый удар занимает 65 из 220 мс на подготовку, обычный 100 из 310 мс, тяжёлый 190 из 470 мс. Время анимации не влияет на очередь.
3. `game/features/combat/squad_battle_screen.rpy` рисует рывок и четыре следа. Кольцо лежит в `game/images/ui/combat/dash_wave.svg`. При попадании сдвигаются фон и бойцы, панель управления остаётся на месте.
4. `game/features/combat/squad_battle_controller.rpy` после подлёта запускает `combat_impact_fx` один раз. При промахе звучит уклонение, искры и толчок отключены. При блоке к удару добавляется звон щита.
5. `game/core/game_sounds.rpy` выбирает `game/audio/sfx/strikes/{fist,dagger,sword,hammer}_{quick,normal,heavy}.ogg`. Приоритет у исправного оружия основной руки. Рапиры звучат как лёгкий клинок, перчатки и факел как глухой удар. Без оружия у Айронклада молот, у Аурелии меч, у Найры и Момо кулаки. Сокрушитель наковален всегда использует тяжёлый молот. Удар по части тела использует обычный звук.
6. `game/story/combat_intro.rpy` содержит вводное объяснение и карточки боя у ручья. Проверки находятся в `game/tests/zz_combat_action_budget_smoke.rpy` и `game/tests/zz_combat_achievements_smoke.rpy`.

### Шаги в боевом рывке

- В `battle_visuals.rpy` наклон и два пружинящих шага занимают оставшееся после замаха время. Касания приходятся на старт, середину и остановку. Координаты следов учитывают ускорение рывка. При смене фазы пыль и отпечатки продолжают затухать с учётом прошедшего времени.
- `battle_steps` в `game/core/game_sounds.rpy` ставит три звука в случайном порядке на отдельный канал эффектов. В `game/audio/sfx/steps` каждый WAV содержит 3100 отсчётов при 44100 Гц (70 мс). При ускорении рывка интервал между касаниями должен оставаться длиннее записи.
- Лес, опушка и ручей дают шелест травы. Пещера, пост, паучья лощина и гнездо ткачихи дают глухой стук земли. Для остальных арен по умолчанию выбран камень.

### Отклик кнопок

`game/ui/button_feedback.rpy` рисует поверх интерфейса отклик обычных кнопок Ren’Py. Область клика не изменяется. Наведение за 100 мс увеличивает кнопку на 3,4% и осветляет её. Удержание затемняет кнопку. При отпускании блик длится 240 мс, пружинка 260 мс, искры 360 мс. Если фокус уже ушёл с кнопки, остаются только искры. Эффекты пропускают обрезанные и масштабированные области, а также элементы вне диапазона 16–1450 × 16–340. Звук задаёт `style button` в `game/core/game_sounds.rpy`, файл `game/audio/sfx/ud_click.ogg`.

### Реакция на урон

В `game/features/combat/battle_visuals.rpy` потеря HP или здоровья части тела от другого бойца задаёт направление отбрасывания от атакующего. За 65 мс цель смещается на 32 пикселя виртуального холста (48 при крите, 16 при пробитом блоке) и за 185 мс возвращается. Позиция в строю сохраняется. Красно-белая вспышка длится 1/60 с, затемнение пульсирует дважды за 250 мс. Реальная длительность кадра зависит от устройства.

В `squad_battle_screen.rpy` рамка `game/images/ui/combat/damage_rim.svg` гаснет за 260 мс. Она появляется один раз на действие при уроне хотя бы одному союзнику. Промах, уклонение, полное поглощение и лечение её не вызывают.

### Энергия вылазки

В `features/dungeons/expedition.rpy` полевой выход стоит столько единиц энергии, какова его сложность, подземелье стоит на единицу больше. Лесные вылазки стоят 1, патруль и боевой эпизод последнего автобуса 2, учебный этаж и канализация 2, логово 2 или 3, пещера 2–4. Повторный вход оплачивается заново. В пределах вылазки группы врагов, боковой проход, двери и добыча руды бесплатны. Отдельная тренировка и чтение сохраняют свои затраты.

### Этаж пещеры, двери и карта

- В `game/features/dungeons/starter_cave.rpy` генератор начинает с входа (0, 0) и двух вводных комнат к северу. Координаты хранятся в разреженной сетке с шагом 150. Начальная область 9 × 9 растёт при нехватке места. Вторая ветвь начинается у входа, если комнат больше четырёх. При каждом шаге с вероятностью 55% продлевается один из доступных концов, иначе выбирается любой доступный побег. Новая клетка касается ровно одной занятой стороны, поэтому нет циклов и изолированных комнат.
- Страж занимает самый глубокий тупик. При равной глубине выбор случайный. В 20% средних и сложных вылазок второй босс занимает следующий тупик. Остальные тупики дают после победы награду из таблицы тайников и 3 × сложность золотых. Отдельные секретные кладовые по-прежнему открываются при осмотре.
- После первых двух проходов вероятность замка равна 10 + 5 × сложность процентов. Единственный вход со стороны родителя позволяет хранить замок по ID дочерней комнаты. В `cave_exploration.rpy` прочность двери равна 6 + 4 × сложность. Удар снимает текущую атаку Найры, минимум 1. Повреждение сохраняется до конца вылазки. Взлом использует штатную мини-игру и засчитывается для заданий. Силовой проход такого зачёта не даёт.
- `dungeon_map.rpy` показывает весь этаж учебного подземелья, пещеры или логова пауков. Глаза двигаются только в пустых клетках и не влияют на случайные события. Крестик и тап по свободному месту закрывают карту. В пещере двойной тап за 450 мс прокладывает маршрут по доступным комнатам до первой встречи. Учебный маршрут и сюжетная последовательность волн логова остаются заданными вручную.

- В `game/features/dungeons/dungeon_controls.rpy` собраны стрелки, подтверждение выхода и проверка отряда перед боем. Стрелка вверх расположена над нижним рядом из трёх стрелок. Недоступные направления затемнены. После зачистки запертый проход отмечен замком. Существующие ограничения выхода сохраняются.
- При 30% HP или меньше окно перечисляет раненых и даёт отменить действие. Для Найры используется текущее здоровье игрока, для спутников — состояние вылазки и общий с боем расчёт `squad_health_limit`. Засада и мимик в пещере предупреждают о раненых без отмены боя.

### Версия и номер сборки

Версия альфы задаётся в `game/options.rpy` и `android.json`. В полной копии репозитория при запуске проекта и подготовке дистрибутива Ren’Py вызывает `git rev-list --count HEAD` и сохраняет результат в `game/udaa_build.txt`. Этот файл входит в сборку, Git его игнорирует. Для сборки нужна полная история ветки. Число меняется при переписывании истории и не заменяет Android versionCode. Без Git и сохранённого номера меню показывает Build dev. Главное меню и экран «Об игре» используют общие подписи.

### Графика и поставка игры

Актуальные пути доступны через `git ls-files game/images game/gui`. В `game/images` используем WebP. При переводе из PNG для фонов и сюжетных иллюстраций применено качество 85, для спрайтов 90, для значков и рамок выбран режим без потерь. Альфа-канал и размеры сохранены. Системные и мелкие штатные PNG Ren’Py оставлены в исходном формате.

Для каждой темы подземелья общая картинка прохода хранится в `<тема>_forward.webp`, тупик в `<тема>_dead_end.webp`. Функция `location_background_file` сначала ищет конкретное направление и варианты времени суток. Для общих значков переходов используется `action_icon_path` с приоритетом индивидуальной картинки.

В `game/options.rpy` правила сборки исключают документацию, тесты, меню разработчика, рабочие файлы графических редакторов, временные файлы и журналы. Чит-меню доступно при запуске проекта из исходников.

### Фоны сюжетных сцен

В `game/story/day_04/web_school.rpy` душевая, кухня, класс, столовая и холл используют `day01_background`. Через `location_backdrop` фон получает размер игрового экрана. Прямой вызов `game_art` оставляет исходные размеры картинки и может открыть прозрачные края.

### Мини-игры кузницы

В `game/features/crafting/forge_screen.rpy` отображаются ткань и игла, горн с мехами и удар молотка. Графика хранится в `game/images/ui/forge/`. В `stages.rpy` успешный стежок, полный ход мехов вниз и попадание молотка запускают звуки `forge_thread`, `forge_air` и `forge_blow` из `game/audio/sfx/` через `core/game_sounds.rpy`. После последнего удара оставлено 0,32 с на анимацию. Отдельные мини-игры для редкой ковки и выше пока не реализованы.

### Эффекты витрины

В `game/features/economy/shop_screen.rpy` общий экран магазина использует `shop_fx.rpy`. Через 0,08 с после открытия берём фактические позиции карточек и один раз прокручиваем список к первому легендарному товару или, если его нет, к первому эпическому. У мастеров при наличии таких материалов открывается вкладка материалов. Столовая и обучение обеду пропускают автопрокрутку. Шансы появления товаров не меняются.

Звук `ud_shop_spot.ogg` и вспышка отмечают находку. При уменьшении запаса золота после покупки из центра кнопки разлетаются монеты и искры, играет `ud_shop_buy.ogg`. Бесплатный обед, продажа и отказ в покупке не запускают этот эффект.

### Передвижение, бой и душ

Карта выводит до пяти пар глаз на разных пустых клетках. В dungeon_directions стрелки клавиатуры и экранные кнопки делят одно действие и ограничения прохода. В combat_controls.rpy кнопки используют modal_surface и combat_lift. Обе сцены душа вызывают shower_interlude из world/rest_controller.rpy. Иллюстрация images/events/nyra_shower.webp необязательна. До её добавления на 3,4 секунды появляется чёрный экран со звуком воды, который можно пропустить.

### Карточки и выдача предметов

В инвентаре шесть колонок на сенсорном экране, семь на ПК. Нажатие открывает карточку, перенос за угол только перемещает предмет. Контакты показывают уровень союзника при наличии прогрессии и отношения из character_friendship. В debug/cheat_menu.rpy фильтры совпадают с разделами сумки. Вручную заданные значения заменяют одноимённые бонусы и штрафы у новых экземпляров партии. Ноль оставляет генерацию. Это отладочное исключение из бюджета силы, цена и стоимость генерации остаются исходными.

### Построение и таланты

В squad_screen.rpy клетки привязаны к единой сетке 256 × 148. При перестановке за 0,38 с фишка проходит полуокружность вокруг середины между двумя клетками. Три копии отстают на 36, 72 и 108 мс. После перемещения или приглашения появляются искры. Сами позиции меняют squad_move_member и squad_set_formation.

Правая колонка показывает итог squad_allied_stats с учётом еды, вещей и позиции. Зелёное число в скобках берётся из squad_line_bonuses текущего ряда, повторно его не прибавляем. Портреты берём из реестра персонажей, значки характеристик и талантов из images/ui/combat/stats/. Выбор талантов при создании героя и развитие союзников используют те же значки.

Для карточки обычного предмета высота составляет 790 единиц на ПК и 900 на сенсорном экране, для снаряжения — высота панели минус 180. Шаг сетки по горизонтали 270 и 322 соответственно. Тест cib_inventory закрывает карточку перед сортировкой и переносит предмет через две колонки.

### Профиль и карточка гильдии

В features/player/player_panels.rpy показаны текущий класс, опыт и статистика Найры. В features/quests/guild_card.rpy ранг задаёт цвет фона, печати и прогресса через guild_card_colors. Ранги F, E, D, C используют бронзу, нефрит, синий и фиолетовый соответственно. Требования берём из guild_promotions. В world/travel_ui.rpy переходы с direction используют повёрнутую стрелку, предметы сохраняют собственные значки.

### Английская локализация

Новые реплики находятся в game/tl/english по структуре исходных сценариев. Каталог expedition_ui.rpy содержит строки интерфейса, уведомления, названия составных предметов и описания эффектов. Для изменяемых чисел переводим шаблон через renpy.translate_string до форматирования. При добавлении размеров зелий, эссенций и свитков проверяем также итоговые строки item_database, поскольку Ren’Py не извлекает собранные в Python фразы.

Проверка translate english --count выполнялась на копии игры без game/tests. На момент обновления пропусков нет. Для чернового перевода использована локальная модель Argos RU–EN 1.9, короткие подписи и часть диалогов отредактированы вручную. Полная литературная вычитка сюжета остаётся открытой.

### Находки и повторные проходы в начальной пещере

В `features/dungeons/starter_cave.rpy` при генерации этажа с вероятностью 40% в одной свободной обычной комнате появляется дополнительный незапертый сундук. При первом осмотре с вероятностью 25% он оказывается мимиком. Результат осмотра хранится до конца спуска.

В `cave_exploration.rpy` осмотр зала побеждённого босса открывает один кошелёк либо нишу с зельем и с вероятностью 35% второй сундук. У каждой находки свой ключ. Экран `cave_world_chest` в `starter_cave_screen.rpy` размещает сундуки на полу комнаты с опорой на Y=1060. Между центрами соседних сундуков 450 пикселей. Обычный занимает 320 пикселей в ширину, узорчатый боссовый 395. Добыча, которая не поместилась в сумку, остаётся доступной в открытом сундуке. Пустой сундук отмечен галочкой. Остальные находки выводятся отдельно в две колонки. Для осмотренных объектов используется картинка пустого объекта или обесцвеченный оригинал с отметкой `images/ui/dungeon_findings/searched.svg`. Золото из кошельков начисляется сразу, в итогах учитывается через room_gold. Предметы и монеты показываются через cave_finds и room_absorb.

При повторном входе в свободную комнату риск засады 8%. Не более двух за спуск, в разных комнатах. Вход, кладовые, боссы и комнаты с успешной скрытностью исключены. Путь по карте обрывается в месте засады. Победа даёт добычу противника без повторного зачёта комнаты.

В `features/combat/squad_battle_screen.rpy` под бойцами рисуются площадки `images/ui/combat/foot_*.svg`. Экран combat_status_info открывается из осмотра. При блокировке основного действия контроллер оставляет доступные дополнительные действия. При оглушении и заморозке оба счётчика равны нулю.

### Навигация и окна персонажа

Выбор сложности начальной пещеры в starter_cave_screen использует expedition_cost и cave_room_range. Базовое число комнат равно 4 × сложность + 2 за каждые два уровня после первого (до 16 дополнительных). При генерации добавляется от нуля до 2 + сложность комнат, скрытые кладовые отдельно. Карточка экипировки использует nyra_equipment.webp 9:16 и zone.svg. Дни присваиваются репликам через history_callbacks в screens.rpy. Реплики без отметки относятся к первому дню. Рамки истории ограничены длиной журнала Ren’Py.

### Комната Найры и сумка

`features/inventory/storage.rpy` хранит целые стопки в bedroom_stacks без ограничения числа ячеек. При возврате проверяется место для всей стопки до изменения сумки. Перенос сохраняет серийный номер, прочность, качество и параметры зелий. Выбрасывание целых стопок требует подтверждения. Ключи, квестовые и надетые вещи защищены. Удержание на ПК длится 0,5 с, на сенсорном экране используется стандартное длительное нажатие Ren’Py. Область перетаскивания оставлена для перемещения предметов. Массовая передача еды не предусмотрена.

### Глобальная карта академии

Фон images/maps/academy_map.webp не содержит подписей и кнопок. В world/world_map.rpy список campus_points задаёт центры и ширину восьми кнопок на холсте 1672 × 941. Для новых внутренних комнат укажите здание в campus_parent. Портреты собираются из room_occupants при обновлении экрана. Сцена Аурелии в столовой имеет приоритет над расписанием. Доска заданий доступна в главном корпусе, столовая — через левый корпус. Остальные открытые внешние маршруты собраны в «Другие места».

### Разговоры и темп боя

- `game/story/squad_banter.rpy` хранит пары реплик в порядке произнесения и отдельные фразы для одиночного боя. Перевод находится в `game/tl/english/story/squad_banter.rpy`.
- `game/features/combat/squad_banter.rpy` запускает разговор через 6 секунд ожидания команды. На реплику отводится 3,8 секунды, до следующего разговора проходит 11 секунд. Ввод отменяет очередь. Последние три разговора исключаются из выбора, пока доступны другие варианты.
- `SquadCombat.interval_percent` в `game/features/combat/squad_combat.rpy` задаёт интервал до следующего хода. Быстрая атака занимает 80% базового интервала, обычная 100%, тяжёлая 125%. Повтор тяжёлой тем же союзником стоит 175% независимо от попадания. Другой основной приём снимает усталость. Дополнительные действия и пропуск её сохраняют. Бонусный ход не продвигает время.

### Прочность дверей пещеры

При генерации в cave_roll_door база B = 6 + 4 × сложность. На путях к боссам прочность от B до 2B, минимальная атака 1. На ответвлениях и в тайниках от B до 4B, минимальная атака равна четверти максимальной прочности с округлением вверх. Порог проверяется до удара, отмычка его обходит. Ранее созданные двери сохраняют прежнюю прочность.

### Просьбы отряда

Счётчик squad_unspent_levels растёт при получении уровня. Трата очка характеристики или навыка и ответ на напоминание сбрасывают счётчик героя. Начиная с двух уровней напоминание ждёт доступности развития. Для полученной в подземелье одежды шанс просьбы 55% при наличии подходящих спутников. Сравнение использует gear_score_delta для всего комплекта. Просьба привязана к серийному номеру и проверяется повторно перед надеванием. Одновременно ожидает одна вещь. В бою и в комнате босса смена экипировки закрыта для всех.

### Вход в зал босса

В пещере стрелка к залу отмечена знаком босса. Перед входом к живому боссу с помощью стрелки, клавиатуры или карты вызывается `dungeon_boss_warning`. Отказ оставляет отряд на месте, уже открытый замок остаётся открытым. В логове пауков проверка выполняется перед боем с королевой. В окне предупреждения доступна экипировка.

У каменного стража состояние руки до контакта берётся из `before_pose`. После разрушения руки используется одноимённый повреждённый спрайт без зеркального разворота. Вплоть до гибели стража этот спрайт сохраняется при рывках и реакциях на удар.

### Комната Найры и компьютер

- `game/core/game_sounds.rpy` управляет звуками переходов и комнаты. Каналы place_event, pc_fan и forest_air используют громкость эффектов. В `game/audio/places` лежат семь Ogg Vorbis. На ПК вентилятор работает, пока открыт рабочий стол, включая приложения. Звук книги срабатывает только при смене полки.
- `game/world/rest_controller.rpy` показывает варианты сна и часового отдыха. В первую ночь доступен только сон. В остальные дни доступность определяет calendar_can_sleep.
- `game/ui/room_computer.rpy` содержит рабочий стол и терминал. UDAA_tester открывает отладочное меню по Home и через кнопку. Доступ сохраняется в tester_enabled текущей игры.
- Для новой раздачи добавьте в pc_gifts уникальный ключ в верхнем регистре и положительное количество монет. Например, UDAA_GOLD500 даёт 500, UDAA_WELCOME даёт 100. Регистр при вводе не важен. Не используйте старые названия повторно. pc_claimed хранит использованные ключи в сохранении. Коды локальные, загрузка более раннего сохранения возвращает прежнее состояние. Терминал не выполняет произвольные команды.
- `game/features/arcade/sky_patrol.rpy` управляет полётом. Удерживайте и ведите пальцем или мышью, либо используйте стрелки или A/D. Самолёт стреляет каждые 155 мс. Сбитый дрон приносит 10 очков, столкновение или пропуск отнимает одну из трёх жизней. Скорость и частота появления дронов растут со временем. Рекорд хранится в flight_best текущего сохранения.
