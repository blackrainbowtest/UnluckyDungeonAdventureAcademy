# Only the listed exports have a baked light matte. Keep intentional colours
# (magic, poison, eyes) and opaque highlights. New fog belongs on its own layer.
define -70 sprite_matte_poses = {
    "ironclad": ("combat_burning", "combat_confused", "combat_entangled",
                 "combat_paralyzed", "combat_poisoned", "combat_webbed"),
    "shade_hound": ("combat", "combat_attack", "combat_debuff",
                    "combat_defeated", "combat_hurt", "combat_stunned"),
    "sporecap": ("combat_attack", "combat_debuff", "combat_defeated",
                 "combat_hurt", "combat_stunned"),
    "stone_guardian": ("combat_cast_magic", "combat_heal"),
}

init -69 python:
    renpy.register_shader("udaa.clean_matte", fragment_250="""
        // Ren'Py textures have premultiplied alpha. Classify in straight RGB,
        // then attenuate all four channels together to avoid a bright fringe.
        float matteAlpha = gl_FragColor.a;
        vec3 matteRGB = gl_FragColor.rgb / max(matteAlpha, 0.00392);
        float matteLo = min(matteRGB.r, min(matteRGB.g, matteRGB.b));
        float matteHi = max(matteRGB.r, max(matteRGB.g, matteRGB.b));
        float matteWhite = smoothstep(0.36, 0.64, matteLo)
                         * (1.0 - smoothstep(0.10, 0.26, matteHi - matteLo));
        float matteSolid = smoothstep(0.84, 0.992, matteAlpha);
        gl_FragColor *= 1.0 - matteWhite * (1.0 - matteSolid);
    """)

    def clean_sprite_matte(asset, character_id, pose):
        if not asset or asset == missing_art or pose not in sprite_matte_poses.get(character_id, ()):
            return asset
        return Transform(asset, mesh=True, shader="udaa.clean_matte")
