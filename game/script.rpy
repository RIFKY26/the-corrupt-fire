# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

#Chara penting
define v = Character("Valerie", color='#5e58ff')
define e = Character("Evan", color='#c58383')
define h = Character("Hamana", color='#d5a9f5')
define hs = Character("Himsah", color='#5d7bab')
define r = Character("Rapwobo", color='#c70000')

#NPC
define re = Character("Reporter", color='#bfbccf')

# The game starts her

label start:

    "Cerita ini hanyalah fiksi belaka..."

    "Cerita ini hanyalah cerita sederhana tentang 2 orang mahasiswa..."

    "Yang ingin mendapatkan keadilan, baik untuk orang banyak..."

    "maupun diri mereka sendiri."

    scene ApartmentOutside with dissolve
    play music bgm_normalDay

    "tok tok tok"

    show Evan smile:
        zoom 0.5 xalign 0.0 yalign 1.0
    with moveinleft

    e "Valerie! ini gua..."

    v "iya bentar..."

    show Valerie frown:
        zoom 0.5 xalign 1.0 yalign 1.0
    with moveinright

    v "Lama amat nyampenya, nyasar lo?"

    show Evan cheeky:
        zoom 0.5 xalign 0.0 yalign 1.0
    e "ya maap, ada demo tadi, jadi jalan agak macet."

    show Valerie neutral

    v "haaah... yaudahlah, ayo sini masuk."

    scene LivingRoom with dissolve

    show Evan neutral:
        zoom 0.5 xalign 0.0 yalign 1.0

    show Valerie neutral:
        zoom 0.5 xalign 1.0 yalign 1.0
    with dissolve

    "Mereka berdua nonton tv bareng..."

    v "Elah bosen banget dah gada yang menarik apa yak"

    e "Gaada. eh itu bang Radit ke mana sih, keknya  udah beberapa hari ini gaada kabar sama sekali, sibuk banget kah dia?"
    
    v "Nggak tau sih, beberapa kali ngechat gak dibales"

    "Valerie terus pindah-pindah channel untuk mencari sesuatu yang menarik"

    stop music

    "Sampai dia sampai pada channel berita..."

    play music bgm_tense

    re "Berita utama hari ini..."

    re "Karhutla di daerah CallMeMantan per hari ini dilaporkan semakin memburuk"

    re "bantuan dari mancanegara juga telah dikerahkan"

    re "akan tetapi, mereka disuruh untuk pulang oleh pemerintah EndoNatia karena pemerintah menganggap EndoNatia masih bisa menangani kebakaran hutan ini"
    
    re "Berikut adalah pernyataan dari Presiden"

    r "EndoNatia itu kuat!"

    r "Kita tidak perlu dibantu asing!"

    r "Saya dapat laporan kalo kebakaran sudah 90%% padam"

    show Valerie frown

    v "90%% data dari mana? perasaan masih banyak itu kebakaran"

    show Evan cheeky

    e "ya kan mental bawahannya pada \"Asal bapak senang\" haha"

    show Valerie neutral
    show Evan neutral

    r "Mereka bilang EndoNatia gelap! Itu mereka pasti dibacking sama asing!"

    r "HIDUP JACK-"

    re "begitulah pernyataan dari presiden"

    re "reaksi pemerintah yang kurang sigap dalam menangani hal ini memicu perselisihan di antara masyarakat hingga mendorong para mahasiswa untuk melakukan demo di depan istana presiden."

    re "sekarang kita akan mendengar dari pernyataan dari himsah mosukujojoha adik dari presiden sekaligus pengusaha dengan aset yang pokoknya banyak"

    hs "Menurut saya lahan yang terbakar itu masih bisa kita manfaatkan. Kita bisa menanam pohon Sow-Weet di bekas lahan kebakaran"

    hs "dengan begitu saya bisa- maksud saya negara ini bisa mendapatkan untung yang besar"

    show Valerie frown

    v "Keliatan banget tujuannya"

    show Evan cheeky

    e "ya... udah rahasia umum juga sih"

    show Valerie neutral
    show Evan neutral

    hs "Oh iya, sekalian tukang cukur kita paja-"

    e "Apa kita ganti channel aja? Berita belakangan ini gk ada yang enak didenger"

    "Apa yang akan kalian lakukan?"

    menu:
        "Tonton berita lebih lama":
            jump TheBeginning

        "Ganti Channel":
            jump ignorance

label TheBeginning:
    v "ya... siapa tahu ada berita bagus habis ini"

    show Evan cheeky

    e "Mata uang kita menguat-"

    show Valerie frown

    v "Gak akan sebagus itu"

    e "Siapa tahu yakan..."

    stop music

    re "Berita lainnya hari ini..."

    play music bgm_darktone

    show Evan frown

    re "terdapat kabar bahwa seorang jurnalis Independen muda dengan inisial RN ditemukan meninggal dilempari botol berisi air keras oleh orang tak dikenal dalam perjalanan pulang."

    re "beliau merupakan salah satu jurnalis yang sangat vokal terhadap isu karhutla saat ini"

    re "bahkan dalam postingan terakhirnya RN menyebutkan bahwa ia memiliki bukti kuat adanya indikasi campur tangan pemerintah atas isu karhutla ini"
    
    v "..."

    e "..."

    e "Val... itu Raditya kan?"

    v "... Iya, nggak salah lagi."

    show Valerie yell

    "Valerie menggebrak meja" with vpunch

    v "PASTI ULAH ANJING-ANJING PEMERINTAHAN ITU!!!."

    v "Sial... Kenapa... Kenapaa"

    show Evan yell

    e "Emang bangsat tuh orang-orang. Gak salah lagi pasti mereka pelakunya, kita gabisa diem aja!"

    show Evan frown
    show Valerie frown

    e "Mereka harus membayar..."

    re "Menurut kesaksian dari rekannya, barang-barang yang sebelumnya mereka simpan di tempat aman pun sudah raib dari tempatnya. Kabarnya dibawa oleh pria berjas yang mengendarai sebuah mobil mewah dengan plat merah"

    e "..."
    
    e "Kayaknya aku tahu kita harus kemana..."

    jump ToTheGovernment

label ignorance:
    play music bgm_normalDay

    v "Ya bener juga... Enaknya nonton apa"

    e "Oh, bang Windah lagi ngestream nih"

    scene black with dissolve

    "Merekapun nonton streamnya bang Windah bersama"

    "tapi..."

    "Tanpa mereka sadari, mereka melewatkan sebuah berita besar yang akan mengubah hidup mereka"

    "But hey..."

    "As they all said..."

    "ENDING: Ignorance is Bliss"

    return

label ToTheGovernment:

    stop music
    scene City with fade
    play music bgm_tense

    "Pusat Kota || 11.00..."

    show MaleNPC yell:
        zoom 0.5 xalign 0.0 yalign 1.0
    show FemaleNPC yell:
        zoom 0.5 xalign 0.5 yalign 1.0
    show MaleNPC yell as MaleNPC2:
        zoom 0.5 xalign 1.0 yalign 1.0
    with dissolve

    "Warga 1" "WOOII ini gimana ni kebakaran hutan belum padam-padam!"

    "Warga 2" "Giliran urusan pajak, cepet banget kerjanya!!"

    "Warga 3" "Belum lagi baru-baru ini ada lagi jurnalis yang kena bungkam"

    "Semua Warga" "MANA TANGGUNG JAWABMU RAPWOBO!!!" with vpunch

    hide MaleNPC
    hide FemaleNPC
    hide MaleNPC2
    with None

    show Cop:
        zoom 0.5 xalign 0.0 yalign 1.0
    show Cop as Cop2:
        zoom 0.5 xalign 0.5 yalign 1.0
    show Cop as Cop3:
        zoom 0.5 xalign 1.0 yalign 1.0
    with moveinright

    "polisi 1" "woi antek antek asing"

    "Polisi 2" "Rakyat kecil tahu diri dong"

    "Polisi 3" "Pasti gak kebagian MB-"

    hide Cop
    hide Cop2
    hide Cop3

    "Kerusuhan semakin memanas di depan gedung pemerintah"

    show Evan neutral:
        zoom 0.5 xalign 0.0 yalign 1.0

    show Valerie neutral:
        zoom 0.5 xalign 1.0 yalign 1.0

    e "situasinya makin memanas aja..."

    v "ya setidaknya bisa jadi kesempatan kita buat masuk diam-diam"

    scene black with dissolve

    "Tidak lama kemudian, mereka berhasil masuk ke dalam gedung pemerintah"

    scene Office with dissolve

    show Evan neutral:
        zoom 0.5 xalign 0.0 yalign 1.0

    show Valerie neutral:
        zoom 0.5 xalign 1.0 yalign 1.0
    with moveinright
    
    v "Oke. kita berhasil masuk. hati-hati, penjaggaan di sini ketat, jangan sampai ketangkap"

    e "Yo..."

    e "tempatnya mewah juga..."

    show Valerie frown
    v "dari uang pajak kita paling..."

    "beberapa saat kemudian..."

    show Evan cheeky
    e "oh, kayaknya lewat sini..."

    hide Valerie
    hide Evan

    "???" "HEI! SIAPA DI SITU!!!"

    show Cop:
        zoom 0.5 xalign 0.0 yalign 1.0
    show Cop as Cop2:
        zoom 0.5 xalign 0.5 yalign 1.0
    show Cop as Cop3:
        zoom 0.5 xalign 1.0 yalign 1.0
    with moveinright

    "polisi 1" "woh, ada tikus-tikus masuk kesini ternyata"

    "polisi 2" "Loh, tapi mereka gak keliatan kayak pejab-"

    "polisi 1" "mau turun pangkat kamu?"

    "polisi 2" "n...nggak pak, orang tua saya udah jual sawah biar saya jadi polisi"

    hide Cop
    hide Cop2
    hide Cop3

    show Evan cheeky:
        zoom 0.5 xalign 0.0 yalign 1.0
    show Valerie smug:
        zoom 0.5 xalign 1.0 yalign 1.0

    e "wuih, kita ketauan nih..."

    v "ya... gak masalah sih. gua juga butuh pemanasan"

    v "lu cari-cari ruangannya. gua bakal tahan mereka disini."

    e "oke, good luck"

    hide Evan with moveoutleft
    show Valerie:
        linear 0.3 xalign 0.5

    v "Oke, saatnya pemanasan"

    show Valerie yell

    v "WOII ANJING-ANJING PEMERINTAH, MAJU KALIAN!!"
    
    scene black with dissolve
    scene Office with dissolve
    play music bgm_battle1
    call battlenode(battle_bg="Office")
    $ renpy.block_rollback()
    $ quick_menu = True

    scene Office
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

    "Polisi 1" "Owalah cik, itu cewek kuat banget"

    "Polisi 2" "Tahu gitu gua jadi petani aja sekalian daripada jual sawah"

    show Valerie frown:
        zoom 0.5 xalign 0.5 yalign 1.0
    with dissolve

    v "dasar..."

    show Valerie neutral
    v "kira-kira evan gimana ya??"

    scene black with dissolve

    "sementara itu"

    scene Office with dissolve

    show Evan neutral:
        zoom 0.5 xalign 0.5 yalign 1.0
    with dissolve

    e "hmmm... kemana ya harus nyari..."

    e "eh..."

    e "pintu ini nggak dikunci..."

    "evan membuka pintu tersebut"

    "memasuki ruangan, di pojoknya terlihat sebuah safebox yang setengah terbuka"

    show Evan cheeky

    e "Jackpot!"

    e "Ini barang-barangnya Radit"

    show Evan neutral
    
    e "..."

    e "handycam... hardrive... juga beberapa berkas penting."

    e "kayaknya ini semua cukup"

    hide Evan
    
    "???" "mmmmfff...."

    show Evan frown:
        zoom 0.5 xalign 0.5 yalign 1.0

    e "kayak ada suara orang lain..."

    e "tapi..."

    scene StrangeRoom with fade

    show Cop:
        zoom 0.5 xalign 0.0 yalign 1.0
    show Cop as Cop2:
        zoom 0.5 xalign 0.5 yalign 1.0
    show Cop as Cop3:
        zoom 0.5 xalign 1.0 yalign 1.0
    with dissolve

    e "kalau aku mau ngecek... aku harus ngelewatin mereka..."

    scene Office with fade

    show Evan frown:
        zoom 0.5 xalign 0.5 yalign 1.0

    menu:
        "Apa yang harus Evan lakukan???"
        "Selidiki (battle imminent!)":
            e "ah bodo amat lah"
            show Evan smug
            e "cuma lawan keroco kayak mereka ini..."
            scene black with dissolve
            scene StrangeRoom with dissolve
            play music bgm_battle1
            call battlenode(battle_bg="StrangeRoom")
            $ renpy.block_rollback()
            $ quick_menu = True
            jump meetHanama
        "Tidak worth it...":
            e "sebaiknya aku nggak terlalu gegabah"
            e "terlalu lama disini nggak baik"
            e "sebaiknya aku langusng kembali ke Valerie"
            jump justGoBack

label betaend:
    scene black with dissolve
    "Versi beta sampai sini dulu"
    "mohon kasihanilah devnya"
    "baku hantam dengan mekanik battle sampe gak tidur :V"
    "versi selanjutnya akan sampe tamat karena mekaniknya sudah jalan dengan lancar"
    "tinggal sprite, sound dan story"
    "thanks for playing!"

    return

