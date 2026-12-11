#For Background
image ApartmentOutside = "images/Background/Apartment_Exterior.png"
image LivingRoom = "images/Background/Livingroom_Day.png"
image City = "images/Background/City_Afternoon.png"
image OfficeOutside = "images/Background/School_Hallway_Day.png"
image Office = "images/Background/Cafeteria_Day.png"
image StrangeRoom = "images/Background/101 night.png"
image Cell = "images/Background/personal room c night.png"

#-----------------------------

#for CG

#-----------------------------

#For Valerie Sprites
#Base body
image Valerie_Base = "images/Valerie/Base/base.png"

#Expression
image Valerie_neutral = "images/Valerie/Expression/neutral.png"
image Valerie_smile = "images/Valerie/Expression/smile.png"
image Valerie_frown = "images/Valerie/Expression/frown.png"
image Valerie_cheeky = "images/Valerie/Expression/cheeky.png"
image Valerie_smug = "images/Valerie/Expression/smug.png"
image Valerie_yell = "images/Valerie/Expression/yell.png"

#Layered Image for Valerie
layeredimage Valerie:
    group base:
        attribute base default:
            "Valerie_Base"
    group expression:
        attribute neutral default:
            "Valerie_neutral"
        attribute smile:
            "Valerie_smile"
        attribute frown:
            "Valerie_frown"
        attribute cheeky:
            "Valerie_cheeky"
        attribute smug:
            "Valerie_smug"
        attribute yell:
            "Valerie_yell"

#For Battle Sprite and Animation
image Valerie Idle = "images/Valerie/BattleSprite/idle.png"

image Valerie Engage = "images/Valerie/BattleSprite/engage.png"

image Valerie Attack:
    "images/Valerie/BattleSprite/attack_1.png"
    pause 0.2
    "images/Valerie/BattleSprite/attack_2.png"
    pause 0.1
    "images/Valerie/BattleSprite/attack_3.png"
    pause 0.5
    "Valerie Idle"

image Valerie Hit = "images/Valerie/BattleSprite/hit.png"

image Valerie Dead = "images/Valerie/BattleSprite/dead.png"

#-----------------------------

#For Evan Sprites
#Base body
image Evan_Base = "images/Evan/Base/base.png"

#Expression
image Evan_neutral = "images/Evan/Expression/neutral.png"
image Evan_smile = "images/Evan/Expression/smile.png"
image Evan_frown = "images/Evan/Expression/frown.png"
image Evan_cheeky = "images/Evan/Expression/cheeky.png"
image Evan_smug = "images/Evan/Expression/smug.png"
image Evan_yell = "images/Evan/Expression/yell.png"

#Layered Image for Evan
layeredimage Evan:
    group base:
        attribute base default:
            "Evan_Base"
    group expression:
        attribute neutral default:
            "Evan_neutral"
        attribute smile:
            "Evan_smile"
        attribute frown:
            "Evan_frown"
        attribute cheeky:
            "Evan_cheeky"
        attribute smug:
            "Evan_smug"
        attribute yell:
            "Evan_yell"

#For Battle Sprite and Animation
image Evan Idle = "images/Evan/Base/base.png" # TODO: Ganti dengan sprite asli Evan

image Evan Engage = "images/Evan/BattleSprite/Untitled31_20261130080432.png"

image Evan Attack:
    "images/Evan/BattleSprite/Untitled41_20261130074239.png"
    pause 0.2
    "images/Evan/BattleSprite/Untitled41_20261130074905.png"
    pause 0.1
    "images/Evan/BattleSprite/Untitled43_20261130081111.png"
    pause 0.5
    "Evan Idle"

image Evan Hit = "images/Evan/Base/base.png" # TODO: Ganti dengan sprite asli Evan

image Evan Dead = "images/Evan/BattleSprite/dead.png"

#-----------------------------

#For Hanama Sprites
#Base body
image Hanama_Base = "images/Hanama/Base/base.png"

#Expression
image Hanama_neutral = "images/Hanama/Expression/neutral.png"
image Hanama_smile = "images/Hanama/Expression/smile.png"

#Layered Image for Hanama
layeredimage Hanama:
    group base:
        attribute base default:
            "Hanama_Base"
    group expression:
        attribute neutral default:
            "Hanama_neutral"
        attribute smile:
            "Hanama_smile"

#-----------------------------

#For Himsah Sprites

image Himsah_Base = "images/Himsah/Base/base.png"
image Himsah_smile = "images/Himsah/Expression/smile.png"

layeredimage Himsah:
    group base:
        attribute base default:
            "Himsah_Base"
    group expression:
        attribute smile default:
            "Himsah_smile"

#For Battle Sprite and Animation
image Himsah Idle = "images/Himsah/BattleSprite/idle.png" # TODO: Ganti dengan sprite asli Himsah

image Himsah Engage = "images/Himsah/BattleSprite/engage.png" # TODO: Ganti dengan sprite asli Himsah

image Himsah Attack:
    "images/Himsah/BattleSprite/attack_1.png" # TODO: Ganti dengan sprite asli Himsah
    pause 0.2
    "images/Himsah/BattleSprite/attack_2.png" # TODO: Ganti dengan sprite asli Himsah
    pause 0.1
    "images/Himsah/BattleSprite/attack_3.png" # TODO: Ganti dengan sprite asli Himsah
    pause 0.5
    "Himsah Idle"

image Himsah Hit = "images/Himsah/BattleSprite/hit.png" # TODO: Ganti dengan sprite asli Himsah

image Himsah Dead = "images/Himsah/BattleSprite/dead.png" # TODO: Ganti dengan sprite asli Himsah

#-----------------------------

#For Rapwobo Sprites

image Rapwobo_Base = "images/Rapwobo/Base/base.png"
image Rapwobo_smile = "images/Rapwobo/Expression/smile.png"

layeredimage Rapwobo:
    group base:
        attribute base default:
            "Rapwobo_Base"
    group expression:
        attribute smile default:
            "Rapwobo_smile"

#For Battle Sprite and Animation
image Rapwobo Idle = "images/Rapwobo/BattleSprite/idle.png" # TODO: Ganti dengan sprite asli Rapwobo

image Rapwobo Engage = "images/Rapwobo/BattleSprite/engage.png" # TODO: Ganti dengan sprite asli Rapwobo

image Rapwobo Attack:
    "images/Rapwobo/BattleSprite/attack_1.png" # TODO: Ganti dengan sprite asli Rapwobo
    pause 0.2
    "images/Rapwobo/BattleSprite/attack_2.png" # TODO: Ganti dengan sprite asli Rapwobo
    pause 0.1
    "images/Rapwobo/BattleSprite/attack_3.png" # TODO: Ganti dengan sprite asli Rapwobo
    pause 0.5
    "Rapwobo Idle"

image Rapwobo Hit = "images/Rapwobo/BattleSprite/hit.png" # TODO: Ganti dengan sprite asli Rapwobo

image Rapwobo Dead = "images/Rapwobo/BattleSprite/dead.png" # TODO: Ganti dengan sprite asli Rapwobo

#-----------------------------

#For NPCcop Sprites
#Base body
image Cop = "images/Police/NPCCop.png"

#For Battle Sprite and animation
image Police Idle = "images/Police/BattleSprite/idle.png"

image Police Engage = "images/Police/BattleSprite/engage.png"

image Police Attack:
    "images/Police/BattleSprite/attack_1.png"
    pause 0.2
    "images/Police/BattleSprite/attack_2.png"
    pause 0.1
    "images/Police/BattleSprite/attack_3.png"
    pause 0.5
    "Police Idle"

image Police Hit = "images/Police/BattleSprite/idle.png"

image Police Dead = "images/Police/BattleSprite/dead.png"

#-----------------------------

#For MaleNPC Sprites
#Base body
image MaleNPC_Base = "images/MaleNPC/Base/base.png"

#Expression
image MaleNPC_neutral = "images/MaleNPC/Expression/neutral.png"
image MaleNPC_smile = "images/MaleNPC/Expression/smile.png"
image MaleNPC_scared = "images/MaleNPC/Expression/scared.png"
image MaleNPC_yell = "images/MaleNPC/Expression/yell.png"


#Layered Image for MaleNPC
layeredimage MaleNPC:
    group base:
        attribute base default:
            "MaleNPC_Base"
    group expression:
        attribute neutral default:
            "MaleNPC_neutral"
        attribute smile:
            "MaleNPC_smile"
        attribute scared:
            "MaleNPC_scared"
        attribute yell:
            "MaleNPC_yell"

#-----------------------------

#For FemaleNPC Sprites
#Base body
image FemaleNPC_Base = "images/FemaleNPC/Base/base.png"

#Expression
image FemaleNPC_neutral = "images/FemaleNPC/Expression/neutral.png"
image FemaleNPC_smile = "images/FemaleNPC/Expression/smile.png"
image FemaleNPC_scared = "images/FemaleNPC/Expression/scared.png"
image FemaleNPC_yell = "images/FemaleNPC/Expression/yell.png"


#Layered Image for FemaleNPC
layeredimage FemaleNPC:
    group base:
        attribute base default:
            "FemaleNPC_Base"
    group expression:
        attribute neutral default:
            "FemaleNPC_neutral"
        attribute smile:
            "FemaleNPC_smile"
        attribute scared:
            "FemaleNPC_scared"
        attribute yell:
            "FemaleNPC_yell"

#-----------------------------