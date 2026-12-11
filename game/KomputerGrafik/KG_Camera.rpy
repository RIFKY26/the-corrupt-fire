init python:
    import math

    def kg_easein_sine(t):
        return 1.0 - math.cos((t * math.pi) / 2.0)


transform kg_battle_camera_sway:
    anchor (0.5, 0.5)
    pos (0.5, 0.5)
    zoom 1.12
    xoffset 0
    warp kg_easein_sine 4.0 xoffset 45
    warp kg_easein_sine 8.0 xoffset -45
    warp kg_easein_sine 4.0 xoffset 0
    repeat

transform kg_camera_reset:
    _reset True
