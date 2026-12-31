default nyra_style = None
define nyra_styles = {
    "blood": (_("Кровавый ассасин"), _("Первый удар вызывает кровотечение на 2 хода. Удары по кровоточащей цели возвращают 15% урона в HP.")),
    "shadow": (_("Тень"), _("После уклонения контратакуй с силой 40% атаки.")),
    "venom": (_("Ядовитый клинок"), _("Первый порез отравляет на 2 хода. Повторный замедляет на 1 ход.")),
    "hunt": (_("Охотник"), _("+30% урона по частям тела и +15% по Вишапу.")),
    "chain": (_("Цепной удар"), _("Первое добивание физической атакой даёт внеочередной ход, если остались враги.")),
}

init python:
    def style_strike(b,actor,target,dealt):
        if nyra_style=="blood":
            if "bleed" in target["effects"]:
                b.change(actor,"hp",max(1,dealt*15//100))
            elif target["hp"]:
                b.add_effect(target,"bleed",2)
        elif nyra_style=="venom" and target["hp"]:
            if "poison" in target["effects"]:
                b.add_effect(target,"slow",1)
            else:
                b.add_effect(target,"poison",2)
        elif (nyra_style=="chain" and not target["hp"] and b.living("enemy")
              and not getattr(b,"chain_spent",False) and not getattr(b,"bonus_active",False)):
            b.chain_spent = True
            b.bonus_actor = actor["key"]

screen nyra_style_picker():
    modal True
    zorder 250
    key "game_menu" action Hide("nyra_style_picker")
    add Solid("#180f26fa")
    use nyra_player_panel(_("Стиль Найры"),_("Назад"),Hide("nyra_style_picker"),(1600,1150)):
        vbox:
            pos (90,165)
            spacing 16
            for key, pair in nyra_styles.items():
                button:
                    style "inventory_tab_button"
                    xysize (1420,162)
                    sensitive squad_editable()
                    selected (nyra_style==key)
                    action [SetVariable("nyra_style",key),Hide("nyra_style_picker")]
                    vbox:
                        text pair[0] size 39 color "#ffdb77"
                        text pair[1] size 30 xmaximum 1310
