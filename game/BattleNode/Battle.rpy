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
screen playerHealthUI():
    frame:
        xalign 0.0 yalign 0.0 xpadding 20 ypadding 20
        text "Valerie: [playerHealth]"

#untuk display nyawa musuh
screen enemyHealthUI():
    frame:
        xalign 1.0 yalign 0.0 xpadding 20 ypadding 20
        text "Cops: [enemyHealth]"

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

label clashing:
    hide screen engageButton
    $ cdTime = renpy.random.randint(1, 3)
    $ attackTime = 1
    show Valerie Engage:
        linear 0.3 xalign 0.4
    show Police Engage:
        linear 0.3 xalign 0.6 
    $ enemyAttack = renpy.random.choice(["Rock", "Paper", "Scissor"])
    
    $ playerAttack = "None"
    show screen qte
    pause

    #Ketika Player Telat Menyerang
    if playerAttack == "None":
        #Lose Clash
        play sound sfx_slap
        show Valerie Hit:
            linear 0.1 xalign 0.2
        show Police Attack:
            linear 0.1 xalign 0.4
        with Pause(0.5)

        "You are too late!!{nw=1}"
        "Clash Lose!!!{nw=1}"

        show Police Engage:
            linear 0.1 xalign 0.3
        show Police Attack
        play sound sfx_swipe
        play sound sfx_punch
        show Valerie Hit with hpunch
        with Pause(0.5)

        $ playerHealth = playerHealth - 1
    

    if playerAttack == enemyAttack:
        #draw condition
        play sound sfx_slap
        show Valerie Hit:
            linear 0.1 xalign 0.2
        show Police Hit:
            linear 0.1 xalign 0.8
        with Pause(0.5)

        "You are using [playerAttack], and the cops use [enemyAttack]{nw=1}"
        "Draw!!!{nw=1}"

    elif (playerAttack == "Rock" and enemyAttack == "Scissor") or (playerAttack == "Paper" and enemyAttack == "Rock") or (playerAttack == "Scissor" and enemyAttack == "Paper"):
        #Win Clash
        play sound sfx_slap
        show Valerie Attack:
            linear 0.1 xalign 0.4
        show Police Hit:
            linear 0.1 xalign 0.8
        with Pause(0.5)

        "You are using [playerAttack], and the cops use [enemyAttack]{nw=1}"
        "Clash Won!!!{nw=1}"

        show Valerie Engage:
            linear 0.1 xalign 0.7
        show Valerie Attack
        play sound sfx_swipe
        play sound sfx_punch
        show Police Hit with hpunch
        with Pause(0.5)

        $ enemyHealth = enemyHealth - 1

    elif (enemyAttack == "Rock" and playerAttack == "Scissor") or (enemyAttack == "Paper" and playerAttack == "Rock") or (enemyAttack == "Scissor" and playerAttack == "Paper"):
        #Lose Clash
        play sound sfx_slap
        show Valerie Hit:
            linear 0.1 xalign 0.2
        show Police Attack:
            linear 0.1 xalign 0.4
        with Pause(0.5)

        "You are using [playerAttack], and the cops use [enemyAttack]{nw=1}"
        "Clash Lose!!!{nw=1}"

        show Police Engage:
            linear 0.1 xalign 0.3
        show Police Attack
        play sound sfx_swipe
        play sound sfx_punch
        show Valerie Hit with hpunch
        with Pause(0.5)

        $ playerHealth = playerHealth - 1

    window hide
    return

label battlenode:
    $ renpy.stop_skipping()
    camera at kg_battle_camera_sway # [KG Camera Start]
    show kg_battle_embers zorder 50 # [KG Particles Start]

    #biar gk bisa rollback dan hilangin quick menu selamat battle
    $ quick_menu = False
    $ renpy.block_rollback()
    $ quick_menu = False
    

    $ playerHealth = 5
    $ enemyHealth = 5

    show Valerie Idle at kg_enter_left: # [KG Entrance]
        zoom 0.2 xalign 0.0 yalign 0.5
    show Police Idle at kg_enter_right: # [KG Entrance]
        zoom 0.18 xalign 1.0 yalign 0.5
    pause 0.65

    show screen playerHealthUI
    show screen enemyHealthUI

    while playerHealth > 0 and enemyHealth > 0:
        show Valerie Engage:
            linear 0.3 xalign 0.0
        show Police Engage:
            linear 0.3 xalign 1.0
        show Valerie Idle
        show Police Idle
        call screen engageButton
        play sound sfx_finger_click
        call clashing
    hide kg_battle_embers # [KG Particles End]

    if enemyHealth <= 0:
        show Valerie Engage:
            linear 0.3 xalign 0.0
        show Valerie Idle
        show Police Dead:
            zoom 0.2
        "You Win!!!"
        hide screen playerHealthUI
        hide screen enemyHealthUI
        stop music
        scene black with dissolve
    elif playerHealth <= 0:
        show Police Engage:
            linear 0.3 xalign 1.0
        show Police Idle
        show Valerie Dead
        "you died"
        hide screen playerHealthUI
        hide screen enemyHealthUI
        hide Valerie with dissolve
        hide Police
        menu:
            "do you wanna try again?"
            "Try Again":
                call battlenode
    
    camera at kg_camera_reset # [KG Camera Reset]
    return