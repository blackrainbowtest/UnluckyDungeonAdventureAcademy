define forest_gathering_loot = (
    ("forest_pebble", 18), ("forest_twig", 15), ("forest_dry_leaf", 12),
    ("silverleaf", 18), ("forest_mushroom", 17), ("forest_amber", 20),
)
default forest_gathering_session = None

define forest_gathering_tick = 0.04
define forest_gathering_duration = 120
define forest_gathering_basket_y = 785

init python:
    import pygame_sdl2 as pygame

    class ForestGathering:
        def __init__(self, target=0):
            self.target = target
            self.basket = 750
            self.slots = ()
            self.falling = ()
            self.ticks = 0
            self.finished = False

        def move(self, x):
            self.basket = max(112, min(1388, round(x)))

        def spawn(self):
            if self.target:
                return "silverleaf", renpy.random.randint(230, 1270)
            roll = renpy.random.randrange(100)
            for item_id, weight in forest_gathering_loot:
                if roll < weight:
                    return item_id, renpy.random.randint(112, 1388)
                roll -= weight

        def catch(self, item_id):
            slots = list(self.slots)
            for index, (key, count) in enumerate(slots):
                if key == item_id and count < 5:
                    slots[index] = (key, count + 1)
                    self.slots = tuple(slots)
                    renpy.retain_after_load()
                    return
            if len(slots) < 4:
                self.slots += ((item_id, 1),)
                renpy.retain_after_load()

        def count(self, item_id):
            return sum(count for key, count in self.slots if key == item_id)

        def step(self):
            if self.finished:
                return
            self.ticks += 1
            interval = 46 if self.target else 27
            falling = []
            for key, x, y in self.falling:
                y += 15 if self.target else 20
                if y >= forest_gathering_basket_y:
                    if abs(x - self.basket) <= 111:
                        self.catch(key)
                else:
                    falling.append((key, x, y))
            if self.ticks % interval == 1:
                key, x = self.spawn()
                falling.append((key, x, 0))
            self.falling = tuple(falling)
            self.finished = (self.ticks >= round(forest_gathering_duration / forest_gathering_tick)
                             or bool(self.target and self.count("silverleaf") >= self.target))

        def result(self):
            if self.target and self.count("silverleaf") < self.target:
                return ()
            return self.slots

    class ForestBasketPointer(renpy.Displayable):
        def __init__(self, gathering):
            super().__init__()
            self.gathering = gathering
            self.dragging = False

        def render(self, width, height, st, at):
            return renpy.Render(1500, 940)

        def event(self, ev, x, y, st):
            if ev.type == pygame.MOUSEBUTTONDOWN and ev.button == 1 and 0 <= x < 1500 and 0 <= y < 940:
                self.dragging = True
                self.gathering.move(x)
                raise renpy.IgnoreEvent()
            if ev.type == pygame.MOUSEBUTTONUP and ev.button == 1 and self.dragging:
                self.dragging = False
                raise renpy.IgnoreEvent()
            if ev.type == pygame.MOUSEMOTION and self.dragging:
                self.gathering.move(x)
                raise renpy.IgnoreEvent()

    def forest_gathering_store_loot(slots):
        twigs = sum(n for k,n in slots if k=="forest_twig")
        harvest = [(k,n) for k,n in slots if k not in ("forest_pebble","forest_dry_leaf","forest_twig")]
        harvest.sort(key=lambda pair:pair[0]!="forest_amber")
        if harvest:
            action_cue("herbs", "item_fx")
        # Содержимое корзины уже заработано в мини-игре. Бюджет ограничивает только добавочную добычу.
        gold,items = exploration_loot("explore",harvest,twigs,bonus=bool(harvest),guaranteed=True)
        received = {}
        for key,count in items.items():
            if inventory_add(key, count):
                received[key] = count
                quest_event("gather", key, count)
            else:
                renpy.notify(_("Для части добычи не хватило места в сумке."))
        if gold:
            inventory_gain_gold(gold)
            renpy.notify(renpy.translate_string(_("Ветки · +{gold} зол.")).format(gold=gold))
        return received


label forest_gathering_run(target=0):
    $ forest_gathering_session = ForestGathering(target)
    call screen forest_gathering(forest_gathering_session)
    $ forest_gathering_session = None
    return _return
