default dungeon_combat_taught = False

label combat_intro:
    if not dungeon_combat_taught:
        call screen stream_training(False)
        $ dungeon_combat_taught = True
    return

default stream_briefed = False
define stream_cards = (
    (_("Кто ходит?"), _("Золотая рамка отмечает активного бойца. Вверху видно, кто будет ходить дальше. Нажми на бойца и выбери «Осмотр», чтобы узнать его характеристики.")),
    (_("Сначала зелье или навык"), _("Нажми кнопку со звездой и сумкой. Слева откроются навыки, справа — инвентарь. Используй дополнительное действие до последнего основного, иначе ход закончится.")),
    (_("Теперь удар или защита"), _("Нажми скрещённые мечи. Слева выбери меч для атаки, справа — щит для защиты. Сфера открывает атакующую и защитную магию. Заклинание тоже тратит основное действие.")),
    (_("Эффекты"), _("Цифры под бойцом показывают, сколько ходов осталось до конца эффекта. Паутина мешает атаковать, а яд отнимает здоровье в конце хода.")),
    (_("У ручья"), _("Выбери удар на кольце, коснись портрета слизня и нажми галочку в центре. Касание вне кольца отменяет выбор. Двойная стрелка завершает ход.")),
)
screen stream_training(stream=True):
    $ cards = stream_cards if stream else stream_cards[:-1]
    modal True
    zorder 180
    default page = 0
    frame:
        align (.5,.45)
        xsize 1160
        background opaque_panel
        padding (68,62)
        vbox:
            spacing 24
            text "{} / {}    {}".format(page+1,len(cards),cards[page][0]) size 45 color "#FFD992"
            text cards[page][1] size 35 color "#FFF1DA"
            hbox:
                spacing 28
                textbutton _("Назад") style "modal_action_button" sensitive (page>0) action SetScreenVariable("page",page-1)
                textbutton (_("В бой") if page==len(cards)-1 else _("Дальше")) style "modal_primary_button" action (Return() if page==len(cards)-1 else SetScreenVariable("page",page+1))
                textbutton _("Пропустить") style "modal_action_button" action Return()
