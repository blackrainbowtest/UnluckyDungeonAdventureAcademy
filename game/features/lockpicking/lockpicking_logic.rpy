init python:
    import time as lockpicking_time

    renpy.music.register_channel("lockpicking_fx", mixer="sfx", loop=False)
    renpy.music.register_channel("lockpicking_hint", mixer="sfx", loop=False)

    def lockpicking_play(*events, channel="lockpicking_fx", volume=1.0):
        paths = [lockpicking_audio + lockpicking_sounds[event] for event in events]
        paths = [path for path in paths if renpy.loadable(path)]
        if paths:
            renpy.music.play(paths, channel=channel, loop=False, relative_volume=volume)

    def lockpicking_stop_audio():
        renpy.music.stop(channel="lockpicking_hint")
        renpy.music.stop(channel="lockpicking_fx")


    def lockpicking_is_locked(locks, chest_id):
        return locks.get(chest_id, {}).get("is_locked", True)

    def lockpicking_unlock(locks, chest_id):
        locks.setdefault(chest_id, {})["is_locked"] = False

    def lockpicking_power():
        return (player_stat_value("eva") * lockpicking_tuning["evasion_weight"]
                + player_stat_value("spd") * lockpicking_tuning["speed_weight"])

    def lockpicking_reduction(difficulty):
        bonus = (lockpicking_power() - lockpicking_tuning["baseline_power"]) * lockpicking_tuning["stat_bonus"]
        return max(lockpicking_tuning["min_reduction"],
                   min(lockpicking_tuning["max_reduction"], difficulty["reduction"] + bonus))

    def lockpicking_proximity(angle, target, difficulty):
        outside = max(0.0, abs(angle - target) - difficulty["success_zone"])
        return max(0.0, 1.0 - outside / difficulty["hint_zone"])

    def lockpicking_amplitude(angle, target, difficulty):
        proximity = lockpicking_proximity(angle, target, difficulty)
        return lockpicking_tuning["max_amplitude"] * (1.0 - lockpicking_reduction(difficulty) * proximity)

    def lockpicking_next_target(difficulty, previous=None):
        low = lockpicking_tuning["min_angle"] + difficulty["success_zone"]
        high = lockpicking_tuning["max_angle"] - difficulty["success_zone"]
        if previous is None:
            return renpy.random.uniform(low, high)

        spacing = lockpicking_tuning["target_spacing"]
        left = max(0.0, min(high, previous - spacing) - low)
        right_start = max(low, previous + spacing)
        right = max(0.0, high - right_start)
        if not left and not right:
            return renpy.random.uniform(low, high)
        sample = renpy.random.uniform(0.0, left + right)
        return low + sample if left and (not right or sample <= left) else right_start + sample - left

    class LockpickingSession(renpy.python.RevertableObject):
        def __init__(self, locks, chest_id, rarity):
            self.record = locks.setdefault(chest_id, {
                "rarity": rarity, "completed_stages": 0, "is_locked": True, "target_angle": None,
            })
            self.rarity = self.record["rarity"]
            self.record.setdefault("required_stages", self.difficulty["stages"])
            self.angle = 0.0
            self.phase = "searching" if inventory_has("lockpick") else "no_lockpicks"
            self.started = lockpicking_time.monotonic()
            self.last_hint = None
            self.last_hint_angle = None
            self.success = False
            if self.phase == "searching" and self.record["target_angle"] is None:
                self.record["target_angle"] = lockpicking_next_target(self.difficulty)

        @property
        def difficulty(self):
            return lockpicking_difficulties[self.rarity]

        @property
        def can_stop(self):
            return self.phase in ("searching", "no_lockpicks")

        def set_angle(self, angle):
            if self.phase == "searching":
                previous = self.angle
                self.angle = max(lockpicking_tuning["min_angle"], min(lockpicking_tuning["max_angle"], angle))

                # A quiet mechanical tick while moving, distinct from the proximity cue.
                now = lockpicking_time.monotonic()
                elapsed = now - getattr(self, "last_scrape", -1.0)
                if int(previous // 9) != int(self.angle // 9) and not 0 <= elapsed < .14:
                    self.last_scrape = now
                    lockpicking_play("replace", volume=.21)

        def step(self, direction):
            self.set_angle(self.angle + direction * lockpicking_tuning["keyboard_degrees"])

        def set_phase(self, phase):
            self.phase = phase
            self.started = lockpicking_time.monotonic()

        def elapsed(self):
            return max(0.0, lockpicking_time.monotonic() - self.started)

        def confirm(self):
            if self.phase != "searching" or not inventory_has("lockpick"):
                return
            self.success = abs(self.angle - self.record["target_angle"]) <= self.difficulty["success_zone"]
            self.set_phase("attempting")
            renpy.music.stop(channel="lockpicking_hint")
            lockpicking_play("turn")

        def stop(self):
            if self.can_stop:
                self.set_phase("cancelled")
                lockpicking_stop_audio()
                return False

        def play_hint(self):
            if self.angle == self.last_hint_angle:
                return
            proximity = lockpicking_proximity(self.angle, self.record["target_angle"], self.difficulty)
            if not proximity:
                return
            now = lockpicking_time.monotonic()
            if self.last_hint is not None and 0 <= now - self.last_hint < lockpicking_tuning["hint_interval"]:
                return
            self.last_hint = now
            self.last_hint_angle = self.angle
            volume = lockpicking_tuning["hint_volume"] * proximity * lockpicking_reduction(self.difficulty)
            lockpicking_play("hint", channel="lockpicking_hint", volume=volume)

        def finish_attempt(self):
            if self.success:
                self.record["completed_stages"] += 1
                if self.record["completed_stages"] >= self.record["required_stages"]:
                    self.record["is_locked"] = False
                    self.record["target_angle"] = None
                    self.set_phase("completed")
                    lockpicking_play("stage", "open")
                else:
                    self.record["target_angle"] = lockpicking_next_target(self.difficulty, self.record["target_angle"])
                    self.set_phase("stage_success")
                    lockpicking_play("stage")
            else:
                inventory_remove("lockpick")
                self.set_phase("pick_breaking")
                event_fx("pick_snap")
            renpy.retain_after_load()

        def tick(self):
            if self.phase == "searching":
                self.play_hint()
                return
            duration = lockpicking_animation["seconds"].get(self.phase)
            if duration is None:
                return
            if lockpicking_time.monotonic() < self.started:
                self.started = lockpicking_time.monotonic()
            if self.elapsed() < duration:
                return
            if self.phase == "completed":
                return True
            if self.phase == "attempting":
                self.finish_attempt()
            elif self.phase == "pick_breaking":
                if inventory_has("lockpick"):
                    self.angle = 0.0
                    self.set_phase("pick_replacing")
                    lockpicking_play("replace")
                else:
                    self.set_phase("no_lockpicks")
            else:
                self.last_hint_angle = None
                self.set_phase("searching")
            renpy.restart_interaction()

label start_lockpicking(chest_id, rarity, chest_name, locks, is_door=False):
    if not lockpicking_is_locked(locks, chest_id):
        return True
    $ lockpicking_session = LockpickingSession(locks, chest_id, rarity)
    call screen lockpicking_screen(lockpicking_session, chest_name, is_door=is_door)
    $ lockpicking_stop_audio()
    if _return and not lockpicking_is_locked(locks, chest_id):
        if is_door and chest_id.startswith("vault") and renpy.loadable("audio/cues/stone_door.ogg"):
            $ action_cue("stone_door", "lock_event")
        else:
            $ event_fx("door_open" if is_door else "chest_open")
        $ quest_event("lockpick", chest_id)
    return _return
