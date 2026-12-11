label meetHanama:
    scene StrangeRoom
    play music bgm_tense
    show Cop:
        zoom 0.5 xalign 0.0 yalign 1.0
    show Cop as Cop2:
        zoom 0.5 xalign 0.5 yalign 1.0
    show Cop as Cop3:
        zoom 0.5 xalign 1.0 yalign 1.0
    with dissolve

    with Pause(0.3)

    hide Cop
    hide Cop2
    hide Cop3
    with dissolve

    with Pause(0.3)

    show Evan smug:
        zoom 0.5 xalign 0.5 yalign 1.0

    e "haha, urusan gampang ini mah"

    show Evan neutral

    e "..."

    scene StrangeRoom with fade

    e "oke, mari kita lihat ada siapa di dalam..."

    stop music

    "Evan membuka pintu ke dalam ruangan tersebut"

    scene Cell with fade

    "..."

    "???" "Sudah kubilang aku gak akan bicara..."

    "???" "oh..."

    show Hanama neutral:
        zoom 0.5 xalign 1.0 yalign 1.0
    with moveinright

    "???" "Kau sepertinya bukan dari anggota kepolisian..."

    play music bgm_normalDay

    show Hanama smile
    "???" "dan kelihatannya kau yang telah menghajar mereka semua"

    h "perkenalkan, namaku Hanama"

    h "Seorang aktivis yang aktif menyuarakan keadaan negara kita yang... kurang menyenangkan"

    h "Mereka menangkap saya karena mereka menganggap kegiatan saya mengancam rencana mereka"

    show Hanama neutral
    
    h "Menyedihkan..."

    show Evan neutral:
        zoom 0.5 xalign 0.0 yalign 1.0
    with moveinleft

    e "nama saya evan"

    e "saya kesini dengan teman saya untuk mencari barang-barang peninggalan adiknya"

    e "dan saya kebetulan mendengar suara anda"

    e "kemungkinan mereka akan kembali, sebaiknya ibu ikut dengan saya"

    show Hanama smile

    h "dengan senang hati."

    scene Office with fade

    show Valerie smile:
        zoom 0.5 xalign 1.0 yalign 1.0
    with dissolve

    show Evan smile:
        zoom 0.5 xalign 0.5 yalign 1.0
    show Hanama smile:
        zoom 0.5 xalign 0.0 yalign 1.0
    with moveinleft

    v "yo, balik juga lu akhirnya."

    show Valerie neutral
    
    v "..."

    v "ini siapa??"

    jump betaend
