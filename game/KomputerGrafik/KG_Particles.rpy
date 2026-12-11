image kg_ember_small:
    Text("●", size=8, color="#ff2200", outlines=[(2, "#ff5500", 0, 0)])
    alpha 0.4
    ease 0.45 alpha 1.0
    ease 0.65 alpha 0.4
    repeat

image kg_ember_medium:
    Text("●", size=12, color="#ff5500", outlines=[(3, "#ffaa00", 0, 0)])
    alpha 0.4
    ease 0.6 alpha 1.0
    ease 0.5 alpha 0.4
    repeat

image kg_ember_large:
    Text("●", size=16, color="#ffaa00", outlines=[(3, "#ff2200", 0, 0)])
    alpha 0.4
    ease 0.5 alpha 1.0
    ease 0.7 alpha 0.4
    repeat

image kg_battle_embers = Fixed(
    SnowBlossom("kg_ember_small", count=12, border=20, xspeed=(-45, 45), yspeed=(-90, -35), fast=True),
    SnowBlossom("kg_ember_medium", count=10, border=20, xspeed=(-45, 45), yspeed=(-90, -35), fast=True),
    SnowBlossom("kg_ember_large", count=6, border=20, xspeed=(-45, 45), yspeed=(-90, -35), fast=True)
)

image kg_ambient_spark_orb:
    Text("●", size=8, color="#ffaa00", outlines=[(2, "#ff5500", 0, 0)])
    alpha 0.4
    ease 0.8 alpha 0.7
    ease 1.0 alpha 0.4
    repeat

image kg_ambient_sparks = SnowBlossom(
    "kg_ambient_spark_orb",
    count=20,
    border=20,
    xspeed=(-20, 20),
    yspeed=(-50, -20),
    fast=True
)
