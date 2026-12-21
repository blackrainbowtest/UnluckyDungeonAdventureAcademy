screen nyra_guild_card():
    modal True
    zorder 155
    $ rank = guild_rank()
    $ avatar = nyra_avatars.get(player["avatar"])
    $ promotion = guild_promotions.get(rank)
    use nyra_player_panel(_("Гильдейская карточка"), _("Закрыть"), Hide("nyra_guild_card"), (1580, 900)):
        hbox:
            pos (92, 170)
            spacing 55
            fixed:
                xysize (422, 422)
                add Transform("images/ui/hud/hud_panel_avatar_bg.webp", xysize=(422, 422))
                if avatar:
                    add Transform(avatar, xysize=(422, 422), fit="contain")
            vbox:
                xsize 900
                spacing 20
                text player["name"] size 62 color "#FFF1C1" substitute False
                text _("Профессия · Ассасинка") size 40 color "#E0C9EB"
                text _("Ранг гильдии · {rank}").format(rank=rank or "—") size 44 color "#FFD992"
                text _("Уровень · {level}").format(level=player.get("level", 1)) size 36 color "#E0C9EB"
                text _("Сдано контрактов · {total}").format(total=guild_completed_contracts()) size 36 color "#E0C9EB"
                if promotion:
                    $ required, price = promotion
                    $ count = guild_completed_contracts(rank) - guild_rank_baseline
                    $ next_rank = guild_rank_steps[guild_rank_steps.index(rank) + 1]
                    text _("До ранга {next_rank} · {count}/{required} контрактов ранга {rank} или выше").format(next_rank=next_rank, count=min(count, required), required=required, rank=rank) size 33 color "#FFF1C1"
                    if world_state["current_location"] == "academy_guild":
                        textbutton _("Повысить ранг · {price} зол.").format(price=price):
                            id "guild_promote"
                            style "inventory_action_button"
                            yminimum 85
                            sensitive guild_promotion_ready()
                            action Function(guild_promote)
