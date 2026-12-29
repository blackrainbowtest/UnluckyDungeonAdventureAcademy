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

# Faint export noise only. The coloured dots on the idle sporecap are spores.
define -70 sprite_dust_poses = {
    "aurelia": ("combat",),
    "blade_stalker": ("combat",),
    "cave_rat": ("combat",),
    "forest_queen": ("combat_attack",),
    "venom_spider": ("combat",),
}

init -69 python:
    # Ren'Py uses premultiplied alpha. Always scale colour and alpha together.
    # Suppress the grey fringe as well as white, including dense patches.
    # Preserve the opaque core of highlights and saturated spell colours.
    renpy.register_shader("udaa.clean_matte", fragment_250="""
        float matteAlpha = gl_FragColor.a;
        vec3 matteRGB = gl_FragColor.rgb / max(matteAlpha, 0.00392);
        float matteLo = min(matteRGB.r, min(matteRGB.g, matteRGB.b));
        float matteHi = max(matteRGB.r, max(matteRGB.g, matteRGB.b));
        float matteNeutral = 1.0 - smoothstep(0.12, 0.30, matteHi - matteLo);
        float matteLight = smoothstep(0.24, 0.54, matteLo) * matteNeutral;
        float matteSolid = smoothstep(0.945, 0.995, matteAlpha);
        gl_FragColor *= smoothstep(0.025, 0.10, matteAlpha)
                      * mix(1.0, matteSolid, matteLight);
    """)

    # Very light film at the edges of the Nyra and Momo exports.
    # Do not key out bright colours in the spell circles or ice.
    renpy.register_shader("udaa.clean_film", fragment_250="""
        gl_FragColor *= smoothstep(0.035, 0.12, gl_FragColor.a);
    """)

    # Only on frames with isolated semi-transparent specks. Preserve fine
    # edges adjacent to the silhouette, even when the edge itself is faint.
    renpy.register_shader("udaa.clean_dust", variables="""
        uniform sampler2D tex0;
        uniform vec2 u_model_size;
        varying vec2 v_tex_coord;
    """, fragment_250="""
        vec2 dustStep = 1.0 / max(u_model_size, vec2(1.0));
        vec2 dustX = vec2(dustStep.x, 0.0);
        vec2 dustY = vec2(0.0, dustStep.y);
        float dustSupport = max(
            max(texture2D(tex0, v_tex_coord + dustX).a,
                texture2D(tex0, v_tex_coord - dustX).a),
            max(texture2D(tex0, v_tex_coord + dustY).a,
                texture2D(tex0, v_tex_coord - dustY).a));
        gl_FragColor *= smoothstep(0.29, 0.42, max(gl_FragColor.a, dustSupport));
    """)

    def clean_sprite_matte(asset, character_id, pose):
        if not asset or asset == missing_art:
            return asset
        if pose in sprite_matte_poses.get(character_id, ()):
            shader = "udaa.clean_matte"
        elif pose in sprite_dust_poses.get(character_id, ()):
            shader = "udaa.clean_dust"
        elif character_id in ("nyra", "momo") and (pose == "combat" or (pose or "").startswith("combat_")):
            shader = "udaa.clean_film"
        else:
            return asset
        return Transform(asset, mesh=True, shader=shader)
