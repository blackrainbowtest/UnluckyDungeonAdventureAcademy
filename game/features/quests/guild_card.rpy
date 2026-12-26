define guild_card_colors = {"F":"#d9a17a","E":"#72dfbe","D":"#80baff","C":"#d59aff"}

screen nyra_guild_card():
    modal True
    zorder 155
    $ rank = guild_rank()
    $ accent = guild_card_colors.get(rank,"#c4bccc")
    $ avatar = character_portrait("nyra")
    $ promotion = guild_promotions.get(rank)
    use nyra_player_panel(_("Гильдейская карточка"), _("Закрыть"), Hide("nyra_guild_card"), (1580, 900)):
        fixed:
            pos (60,150)
            xysize (1460,682)
            add "images/ui/inventory/guild_watermark.svg" matrixcolor TintMatrix(accent)
            add Transform(game_art(avatar),xysize=(390,390),fit="contain") pos (268,303) anchor (.5,.5)
            frame:
                pos (268,527)
                anchor (.5,.5)
                padding (34,4)
                background modal_surface("#1b1328",accent,"#503d56")
                text (rank or "—") size 94 bold True color accent
            vbox:
                pos (550,55)
                xsize 854
                spacing 15
                text renpy.translate_string(_("Ранг гильдии · {rank}")).format(rank=rank or "—") size 40 color accent
                text character_name("nyra") size 62 color "#fff1ce" bold True substitute False
                text renpy.translate_string(growth_roles[player["role"]][0]) size 36 color "#f2e5ff"
                hbox:
                    spacing 46
                    text renpy.translate_string(_("Уровень · {level}")).format(level=player.get("level",1)) size 33 color "#ffdfab"
                    text renpy.translate_string(_("Сдано контрактов · {total}")).format(total=guild_completed_contracts()) size 33 color "#ffdfab"
                add Solid(accent) xysize (830,2)
                if promotion:
                    $ required, price = promotion
                    $ count = max(0,min(required,guild_completed_contracts(rank)-guild_rank_baseline))
                    $ next_rank = guild_rank_steps[guild_rank_steps.index(rank)+1]
                    text renpy.translate_string(_("До ранга {next_rank} · {count}/{required} контрактов ранга {rank} или выше")).format(next_rank=next_rank,count=count,required=required,rank=rank) size 33 color "#fff1ce"
                    bar:
                        value StaticValue(count,required)
                        xysize (830,23)
                        left_bar Solid(accent)
                        right_bar Solid("#120e20")
                        thumb None
                    if world_state["current_location"] == "academy_guild":
                        textbutton renpy.translate_string(_("Повысить ранг · {price} зол.")).format(price=price):
                            id "guild_promote"
                            style "modal_primary_button"
                            xysize (830,90)
                            sensitive guild_promotion_ready()
                            action Function(guild_promote)
                elif rank:
                    text _("Достигнут высший доступный ранг") size 35 color accent
