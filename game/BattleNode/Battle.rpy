# Cara pakai: call battlenode(player_char="Evan", enemy_char="Himsah", battle_bg="City", battle_bgm="audio/Music/Flutter.mp3", player_hp=4, enemy_hp=5)

#Inisialisasi variabel yang dibutuhkan
init python:
    playerAttack = "None"
    enemyAttack = "None"
    enemyHealth = 5
    playerHealth = 5
    cdTime = renpy.random.randint(1, 2)
    attackTime = 0.5


#Inisialisasi Screen
#untuk display nyawa player
screen playerHealthUI(player_char):
    frame:
        xalign 0.0 yalign 0.0 xpadding 20 ypadding 20
        text "[player_char]: [playerHealth]"

#untuk display nyawa musuh
screen enemyHealthUI(enemy_char):
    frame:
        xalign 1.0 yalign 0.0 xpadding 20 ypadding 20
        text "[enemy_char]: [enemyHealth]"

#Untuk memulai clashing
screen engageButton():
    modal True
    frame:
        xalign 0.5 yalign 0.9 xpadding 20 ypadding 20
        textbutton "Engage!":
            action Return()

#untuk mengatur waktu quick time events
screen qte():
    modal True
    timer 0.01 repeat True action If(cdTime > 0, true=SetVariable('cdTime', cdTime - 0.01), false=[Hide("qte"), Show("PickAttack")])

    frame:
        xalign 0.6 yalign 0.3 xpadding 20 ypadding 20
        text "?????"

#untuk memilih serangan
screen PickAttack():
    modal True
    timer 0.01 repeat True action If(attackTime > 0, true=SetVariable('attackTime', attackTime - 0.01), false=[Hide("PickAttack"), Return()])
    frame:
        xalign 0.5 yalign 0.9 xpadding 20 ypadding 20
        hbox:
            spacing 20
            frame:
                xpadding 10 ypadding 10
                textbutton "Rock":
                    action [SetVariable("playerAttack", "Rock"), Hide("PickAttack"), Return()]
            frame:
                xpadding 10 ypadding 10
                textbutton "Paper":
                    action [SetVariable("playerAttack", "Paper"), Hide("PickAttack"), Return()]
            frame:
                xpadding 10 ypadding 10
                textbutton "Scissor":
                    action [SetVariable("playerAttack", "Scissor"), Hide("PickAttack"), Return()]
    frame:
        xalign 0.6 yalign 0.3 xpadding 20 ypadding 20
        text "[enemyAttack]"

label clashing(player_char, enemy_char):
    hide screen engageButton
    $ cdTime = renpy.random.randint(1, 3)
    $ attackTime = 1
    show expression (player_char + " Engage") as battle_player_sprite:
        linear 0.3 xalign 0.4
    show expression (enemy_char + " Engage") as battle_enemy_sprite:
        linear 0.3 xalign 0.6 
    $ enemyAttack = renpy.random.choice(["Rock", "Paper", "Scissor"])
    
    $ playerAttack = "None"
    show screen qte
    pause

    #Ketika Player Telat Menyerang
    if playerAttack == "None":
        #Lose Clash
        play sound sfx_slap
        show expression (player_char + " Hit") as battle_player_sprite:
            linear 0.1 xalign 0.2
        show expression (enemy_char + " Attack") as battle_enemy_sprite:
            linear 0.1 xalign 0.4
        with Pause(0.5)

        "You are too late!!{nw=1}"
        "Clash Lose!!!{nw=1}"

        show expression (enemy_char + " Engage") as battle_enemy_sprite:
            linear 0.1 xalign 0.3
        show expression (enemy_char + " Attack") as battle_enemy_sprite
        play sound sfx_swipe
        play sound sfx_punch
        show expression (player_char + " Hit") as battle_player_sprite with hpunch
        with Pause(0.5)

        $ playerHealth = playerHealth - 1
    

    if playerAttack == enemyAttack:
        #draw condition
        play sound sfx_slap
        show expression (player_char + " Hit") as battle_player_sprite:
            linear 0.1 xalign 0.2
        show expression (enemy_char + " Hit") as battle_enemy_sprite:
            linear 0.1 xalign 0.8
        with Pause(0.5)

        "You are using [playerAttack], and [enemy_char] use [enemyAttack]{nw=1}"
        "Draw!!!{nw=1}"

    elif (playerAttack == "Rock" and enemyAttack == "Scissor") or (playerAttack == "Paper" and enemyAttack == "Rock") or (playerAttack == "Scissor" and enemyAttack == "Paper"):
        #Win Clash
        play sound sfx_slap
        show expression (player_char + " Attack") as battle_player_sprite:
            linear 0.1 xalign 0.4
        show expression (enemy_char + " Hit") as battle_enemy_sprite:
            linear 0.1 xalign 0.8
        with Pause(0.5)

        "You are using [playerAttack], and [enemy_char] use [enemyAttack]{nw=1}"
        "Clash Won!!!{nw=1}"

        show expression (player_char + " Engage") as battle_player_sprite:
            linear 0.1 xalign 0.7
        show expression (player_char + " Attack") as battle_player_sprite
        play sound sfx_swipe
        play sound sfx_punch
        show expression (enemy_char + " Hit") as battle_enemy_sprite with hpunch
        with Pause(0.5)

        $ enemyHealth = enemyHealth - 1

    elif (enemyAttack == "Rock" and playerAttack == "Scissor") or (enemyAttack == "Paper" and playerAttack == "Rock") or (enemyAttack == "Scissor" and playerAttack == "Paper"):
        #Lose Clash
        play sound sfx_slap
        show expression (player_char + " Hit") as battle_player_sprite:
            linear 0.1 xalign 0.2
        show expression (enemy_char + " Attack") as battle_enemy_sprite:
            linear 0.1 xalign 0.4
        with Pause(0.5)

        "You are using [playerAttack], and [enemy_char] use [enemyAttack]{nw=1}"
        "Clash Lose!!!{nw=1}"

        show expression (enemy_char + " Engage") as battle_enemy_sprite:
            linear 0.1 xalign 0.3
        show expression (enemy_char + " Attack") as battle_enemy_sprite
        play sound sfx_swipe
        play sound sfx_punch
        show expression (player_char + " Hit") as battle_player_sprite with hpunch
        with Pause(0.5)

        $ playerHealth = playerHealth - 1

    window hide
    return

label battlenode(player_char="Valerie", enemy_char="Police", battle_bg="Office", battle_bgm=None, player_hp=5, enemy_hp=5):
    $ renpy.stop_skipping()

    #biar gk bisa rollback dan hilangin quick menu selamat battle
    $ quick_menu = False
    $ renpy.block_rollback()

    label .battle_start:
        $ playerHealth = player_hp
        $ enemyHealth = enemy_hp
        $ playerAttack = "None"
        $ enemyAttack = "None"
        $ cdTime = renpy.random.randint(1, 2)
        $ attackTime = 0.5

        scene expression battle_bg with dissolve
        if battle_bgm is not None:
            play music battle_bgm fadein 0.5

        camera at kg_battle_camera_sway # [KG Camera Start]
        show kg_battle_embers zorder 50 # [KG Particles Start]

        show expression (player_char + " Idle") as battle_player_sprite at kg_enter_left: # [KG Entrance]
            zoom 0.2 xalign 0.0 yalign 0.5
        show expression (enemy_char + " Idle") as battle_enemy_sprite at kg_enter_right: # [KG Entrance]
            zoom 0.18 xalign 1.0 yalign 0.5
        pause 0.65

        show screen playerHealthUI(player_char)
        show screen enemyHealthUI(enemy_char)

        while playerHealth > 0 and enemyHealth > 0:
            show expression (player_char + " Engage") as battle_player_sprite:
                linear 0.3 xalign 0.0
            show expression (enemy_char + " Engage") as battle_enemy_sprite:
                linear 0.3 xalign 1.0
            show expression (player_char + " Idle") as battle_player_sprite
            show expression (enemy_char + " Idle") as battle_enemy_sprite
            call screen engageButton
            play sound sfx_finger_click
            call clashing(player_char, enemy_char)
        hide kg_battle_embers # [KG Particles End]

        hide screen playerHealthUI
        hide screen enemyHealthUI
        if enemyHealth <= 0:
            show expression (player_char + " Engage") as battle_player_sprite:
                linear 0.3 xalign 0.0
            show expression (player_char + " Idle") as battle_player_sprite
            show expression (enemy_char + " Dead") as battle_enemy_sprite:
                zoom 0.2
            "You Win!!!"
            $ battle_result = "win"
            stop music
        else:
            show expression (enemy_char + " Engage") as battle_enemy_sprite:
                linear 0.3 xalign 1.0
            show expression (enemy_char + " Idle") as battle_enemy_sprite
            show expression (player_char + " Dead") as battle_player_sprite
            "you died"
            menu:
                "Do you want to try again?"
                "Try Again":
                    jump .battle_start
                "Give Up":
                    $ battle_result = "lose"
            stop music

        scene black with dissolve
        hide screen qte
        hide screen PickAttack
        hide screen engageButton
        hide screen playerHealthUI
        hide screen enemyHealthUI
        hide battle_player_sprite
        hide battle_enemy_sprite
        hide kg_battle_embers # [KG Particles End]
        camera at kg_camera_reset # [KG Camera Reset]
        return battle_result
