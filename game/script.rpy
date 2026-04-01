# The script of the game goes in this file.

# ════════════════════════════════════════════════════════════════════════
# CHARACTER DEFINITIONS
# ════════════════════════════════════════════════════════════════════════

# Main Characters
define ryo = Character("Ryo", color="#87CEEB", cps=40)
define mika = Character("Mika", color="#FD70F6", cps=40)

# Supporting Characters (unnamed, will get specific names later)
define cowo1 = Character("cowo 1", color="#A9A9A9", cps=40)
define cowo2 = Character("cowo 2", color="#A9A9A9", cps=40)
define cewe1 = Character("cewe 1", color="#E65AE6", cps=40)
define cewe2 = Character("cewe 2", color="#E65AE6", cps=40)
define guru_MTK = Character("guru MTK", color="#eca20e", cps=40)

# TODO: Declare NULL as narrative element or character when sprite is ready

# ════════════════════════════════════════════════════════════════════════
# GLOBAL TEXT ANIMATION SETTINGS
# ════════════════════════════════════════════════════════════════════════
init python:
    config.default_text_cps = 35

# ════════════════════════════════════════════════════════════════════════
# QUIZ TRACKING VARIABLES
# ════════════════════════════════════════════════════════════════════════
default quiz_a_shown = True
default quiz_b_shown = True
default quiz_c_shown = True
default quiz_d_shown = True

# QUESTION MENU TRACKING VARIABLES
default question_a_shown = True
default question_b_shown = True
default question_c_shown = True

# OPERATOR SECTION TRACKING VARIABLES
default operator_a_shown = True
default operator_b_shown = True
default operator_c_shown = True

# COMMENT QUIZ TRACKING VARIABLES
default comment_a_shown = True
default comment_b_shown = True
default comment_c_shown = True
default comment_d_shown = True

# MIKA'S JOURNAL - UNLOCK TRACKING
default persistent.mika_journal_unlocked = False

# ════════════════════════════════════════════════════════════════════════
# IMAGE/ASSET DECLARATIONS
# ════════════════════════════════════════════════════════════════════════

# BACKGROUNDS - TO BE CREATED:
# - bg_klub_sore: Club room in afternoon (main setting)
#   Details: warm lighting (desk lamp), tangled cables, whiteboard with sketches,
#            two main tables merged, monitors on, bean bags, bookshelves
# - bg_klub_night: Club room at night (variations)

# CHARACTER SPRITES - TO BE CREATED:
# - ryo_normal: Ryo sitting lazily in beanbag, hoodie, half-asleep
# - ryo_focused: Ryo sitting up, slightly more attentive

# - ryo_thinking: Ryo in contemplative pose
# - mika_normal: Mika sitting at desk, typing
# - mika_turned: Mika looking at camera/player
# - mika_presentation: Mika in formal sitting posture
# - null_sprite: NULL (cat) in various poses (sleeping, stretching)

# SOUND EFFECTS - TO BE CREATED:
# - sfx_laptop_fan: laptop fan noise
# - sfx_mouse_click: computer mouse clicking
# - sfx_keyboard: keyboard typing sounds
# - sfx_phone_alarm: phone alarm for "MAKAN" reminder

# CODE SCREENSHOT DECLARATIONS (Educational Content):
image code_hello_world = "CODE SCREENSHOTS/code/HelloWorld.png"
image output_hello_world = "CODE SCREENSHOTS/output/HelloWorld.png"

image code_variables = "CODE SCREENSHOTS/code/Variables.png"
image output_variables = "CODE SCREENSHOTS/output/variables.png"

image code_operators = "CODE SCREENSHOTS/code/Operators.png"
image output_operators = "CODE SCREENSHOTS/output/Operators.png"

image code_input_output = "CODE SCREENSHOTS/code/InputOutput.png"
image output_input_output = "CODE SCREENSHOTS/output/InputOutput.png"

image code_comments = "CODE SCREENSHOTS/code/Program.png"
image output_comments = "CODE SCREENSHOTS/output/Comments.png"

# CHARACTER ACTION IMAGES - TO BE CREATED:
image null_stretching = "assets/null_stretching.png"
image null_on_keyboard = "assets/null_on_keyboard.png"

# MUSIC - TO BE CREATED:
# - bgm_club_ambient: calm background music for club scene

# ════════════════════════════════════════════════════════════════════════
# GAME START
# ════════════════════════════════════════════════════════════════════════

default _game_started = False

label start:
    # This is the required entry point for Ren'Py
    if not _game_started:
        # First time - just return to show the menu
        return
    else:
        # Button was clicked - proceed to game
        jump start_game

# ════════════════════════════════════════════════════════════════════════
# CHAPTER 1 - BEGINNING (Game starts here after clicking "Start")
# ════════════════════════════════════════════════════════════════════════

label start_game:
    $ quick_menu = True

    # Prologue: "RUANG KLUB YANG TAK PERLU NAMA"
    # (Club Room That Needs No Name)
    
    scene bg_klub_sore
    # TODO: ADD BACKGROUND IMAGE - Club room afternoon scene
    # IMAGE: bg_klub_sore.png or .jpg
    # MUSIC: bgm_club_ambient (optional)
    
    # Character sprites introduction
    # show ryo_normal at left
    # show mika_normal at right
    # show null_sleeping at cardboard_position
    # show cowo1_normal at farleft
    # show cowo2_normal beside cowo1 in same table
    # show cewe1_normal at center
    # show cewe2_normal at right
    
    pause 2
    
    # Narrative description of the initial scene
    "Suasana sore di dalam ruang klub. Dua meja utama digabung, monitor menyala."
    "Di meja C, dua programmer bekerja di depan layar – satu sibuk ngoding, satu main game."
    "Di pojok ruang, NULL tidur di atas kardus kerja, ekornya sesekali bergerak."
    
    pause 1.5
    
    # SCENE: Mika working on code documentation
    mika "…jadi untuk iterasi ketiga, aku pikir kita pakai array dua dimensi aja biar lebih rapi.{p=0.5}Tapi masalahnya, NULL tadi tidur di atas cetakan tilemap-ku, jadi sekarang ada bekas kumis di pojok kiri atas."
    
    pause 0.5
    
    ryo "Itu fitur.{p=0.3}Bukan bug."
    
    pause 0.5
    
    mika "Itu… kertas, Ryo.{p=0.3}Bukan kode."
    
    pause 0.5
    
    ryo "ntah lah."
    
    pause 2
    
    # Ambient sounds of the room
    "Diam sejenak. Hanya suara kipas laptop dan klik mouse (sang programmer) yang sedang ngecek error."
    # TODO: ADD SOUND EFFECTS
    # play sound sfx_laptop_fan
    # play sound sfx_mouse_click
    
    pause 1
    
    cowo1 "…oh, reference missing.{p=0.5}sigh."
    
    pause 0.5
    
    cowo2 "Udah cek namespace?"
    
    pause 0.5
    
    cowo1 "Udah.{p=0.3}Ternyata salah panggil method static."
    
    pause 0.5
    
    cowo2 "Classic."
    
    pause 1.5
    
    # TODO: SHOW MIKA TURNING TO CAMERA
    # show mika_turned
    
    mika "…Oh, iya.{p=0.5}kamu."
    
    pause 1
    
    mika "Kamu yang kemarin daftar.{p=0.5}Yang katanya \"pengen belajar bikin game tapi nol besar\"."
    
    pause 0.5
    
    # TODO: SHOW RYO SITTING UP
    # show ryo_focused
    
    ryo "…kamu itu.{p=0.3}Yang dari tadi cuma liat-liat doang."
    
    pause 1
    
    ryo "Duduk sana.{p=0.3}Jangan cuma nongkrong."
    
    pause 0.5
    
    mika "Kursi lipat di pojok.{p=0.5}NULL kadang duduk di situ, tapi NULL lagi tidur.{p=0.3}Aman."
    
    pause 1
    
    # NULL shifts position in the cardboard box
    # TODO: ANIMATE NULL - NULL berputar di dalam kardus, ekor keluar
    "Suara NULL berputar posisi di dalam kardus. Ekornya menjuntai keluar."
    # play sound sfx_null_movement (optional)
    
    pause 1
    
    cewe1 "…Eh, itu NULL bangun?"
    
    pause 0.5
    
    cewe2 "Nggak.{p=0.3}Dia cuma ganti posisi."
    
    pause 0.5
    
    cewe1 "Oh."
    
    pause 1.5
    
    # TODO: SHOW MIKA IN PRESENTATION POSE
    # show mika_presentation
    
    mika "Oh iya, perkenalan resmi dulu, ya.{p=0.5}Biar nggak canggung."
    
    pause 1
    
    mika "Aku… ya, yang ini.{p=0.5}Sekretaris klub – meskipun klub ini nggak punya struktur resmi.{p=0.7}Urusan catatan, dokumentasi, dan riset ada di aku.{p=0.7}Kalau butuh referensi, jurnal, atau data aneh-aneh, hubungi aku.{p=0.5}Tapi jangan harap aku bales cepat kalau lagi fokus."
    
    pause 1.5
    
    ryo "Dan aku…{p=0.5}ya."
    
    pause 2
    
    ryo "Anggota.{p=0.3}Yang ngerjain apa aja yang perlu dikerjain."
    
    pause 1
    
    mika "Dia itu programmer utama.{p=0.5}Kalau ada error, dia yang betulin.{p=0.5}Kalau ada yang nggak ngerti, dia yang jelasin -- {p=0.3}meskipun caranya... unik."
    
    pause 0.8
    
    ryo "Jelasin secukupnya.{p=0.5}Sisanya cari sendiri.{p=0.3}Itu namanya learning by doing."
    
    pause 0.5
    
    mika "Itu namanya males ngetik panjang."
    
    pause 0.5
    
    ryo "It is what it is."
    
    pause 1.5
    
    cowo2 "Tapi emang bener sih."
    
    pause 0.5
    
    cowo2 "Gue dulu belajar C# juga dari error mulu."
    
    pause 0.5
    
    cowo1 "Dulu lo error apa?"
    
    pause 0.5
    
    cowo2 "Lupa kasih titik koma.{p=0.5}30 menit nyari."
    
    pause 0.5
    
    cowo1 "…bruh."
    
    pause 0.5
    
    cowo2 "setidaknya bantuin kek."
    
    pause 1
    
    "Mereka saling senggol dan tidur masing-masing."
    cowo1 "Males…"
    
    pause 1
    
    # NULL stretches and goes back to sleep
    # TODO: ANIMATE NULL - NULL menggeliat, stretching, kembali tidur
    "NULL menggeliat di dalam kardus. Memanjangkan kaki belakang. Kembali tidur."
    
    pause 1.5
    
    mika "Jadi.{p=0.3}anda bilang mau belajar bikin game.{p=0.5}Dari awal banget.{p=0.3}Nol koma nol."
    
    pause 1
    
    ryo "Berarti mulai dari C#.{p=0.3}Karena Unity pakai itu."
    
    pause 0.5
    
    mika "Iya.{p=0.5}Dan karena kam nggak ngerti apa-apa,{p=0.3}kita mulai dari…"
    
    pause 2
    
    # TODO: SHOW MIKA AT COMPUTER
    # show mika_normal at desk
    
    ryo "…dari Hello World.{p=0.3}Selalu dari situ."
    
    pause 0.5
    
    mika "Biar anda tahu bahwa komputer bisa diajak bicara."
    
    pause 0.5
    
    ryo "Dan bisa aja dapet error meskipun cuma nulis lima kata."
    
    pause 0.5
    
    # Phone alarm sound
    # TODO: ADD SOUND EFFECT
    # play sound sfx_phone_alarm
    
    "Dering ponsel Ryo – alarm berjudul \"MAKAN\"."
    
    pause 0.5
    
    ryo "..."
    
    pause 0.5
    
    "Dia matikan tanpa ekspresi."
    
    pause 1
    
    cowo1 "…udah jam segini?"
    
    pause 0.5
    
    cowo2 "Gue laper."
    
    pause 0.5
    
    cewe1 "Aku ada roti sisa.{p=0.3}Mau?"
    
    pause 0.5
    
    cowo2 "Mau."
    
    pause 1.5
    
    mika "Siap?{p=0.3}Kita mulai."
    
    pause 1
    
    mika "Abaikan aja yang lain{p=0.3}biar mereka mengurus punya mereka."
    
    pause 0.5
    
    ryo "Kehadiran mereka di sini hanya penghidup klub{p=0.5}dan anggota yang nyasar{p=0.3}biar tidak bekerja di klub lain."
    
    pause 1
    
    cowo2 "Kek iso aja kau tuh menjelasin,{p=0.5}mana bicara aja gagap-gagap gitu."
    
    pause 2
    
    # TODO: TRANSITION TO NEXT SCENE
    # This is where the actual game/tutorial would start
    # Consider: Teaching scene, coding lesson beginning, etc.
    
    # ════════════════════════════════════════════════════════════════════════
    # BAB 1: DASAR-DASAR PEMROGRAMAN
    # ════════════════════════════════════════════════════════════════════════
    # 1.1 SINTAKS DASAR – "BAHASA MESIN YANG HARUS DIPATUHI"
    
    scene bg_klub_sore
    # TODO: SHOW FOCUS ON PRESENTATION MONITOR - bg_klub_fokus_layar
    # IMAGE: bg_klub_fokus_layar.png or .jpg
    
    "Mika memproyeksikan laptopnya ke monitor kedua. Tampilan: editor kode kosong."
    "Programmer 1 memajukan kursinya sedikit. Member 1 membuka buku catatan. Programmer 2 pause game, dengerin sambil lipat tangan."
    
    pause 1
    
    mika "Oke.{p=0.3}C# itu bahasa pemrograman.{p=0.5}Kayak bahasa manusia, tapi lebih...{p=0.5}cerewet."
    
    pause 0.5
    
    ryo "Bukan cerewet.{p=0.3}Tapi terlalu Tepat."
    
    pause 0.5
    
    mika "Iya, tepat.{p=0.5}Kamu harus nulis sesuatu dengan cara yang persis seperti yang dia mau.{p=0.7}Titik koma lupa?{p=0.3}Error.{p=0.5}Kurung kurawal kurang satu?{p=0.3}Error.{p=0.5}Nama fungsi salah kapital?{p=0.3}Error."
    
    
    pause 0.5
    
    cowo1 "Gue kemarin lupa kapital M di Main.{p=0.5}Compile error 5 menit."
    
    pause 0.5
    
    cowo2 "Skill issue, Dude…"
    
    pause 0.5
    
    cowo1 "Diem lu."
    
    pause 1
    
    ryo "Tapi kalau semuanya bener…"
    
    "Ryo menekan enter. Layar menampilkan code:"
    
    show code_hello_world at truecenter
    
    pause 1
    
    ryo "…ini yang keluar."
    
    pause 0.5
    
    mika "Itu kode paling dasar.{p=0.5}Setiap baris punya arti.{p=0.5}Tapi nggak perlu hafal semua sekarang."
    
    pause 0.5
    
    ryo "Yang perlu diketahui:{p=0.5}C# itu case-sensitive.{p=0.7}Console beda sama console.{p=0.5}WriteLine beda sama writeline.{p=0.7}Kalau salah ketik, dia nggak akan bilang \"maksudnya gini, ya?\".{p=0.5}Dia cuma bakal marah."
    
    pause 0.5
    
    mika "Makanya kita biasakan nulis rapi dari awal."
    
    hide code_hello_world
    
    # NULL interrupts and tries to walk on the keyboard
    # TODO: ANIMATE NULL - NULL bangun dari kardus, berjalan ke keyboard
    "NULL bangun dari kardus. Duduk. Menatap layar. Menatap Ryo. Menatap Mika. Lalu… berjalan pelan ke atas keyboard meja A."
    
    pause 2
    
    mika "NULL,{p=0.2}NO!—"
    
    pause 0.5
    
    "Ryo dengan sigap mengangkat NULL sebelum empat kakinya mendarat sempurna di atas tombol F1–F12."
    
    pause 1
    
    ryo "Dia cuma mau lihat."
    
    pause 0.5
    
    mika "Dia mau hapus progress kita."
    
    pause 0.5
    
    ryo "Progress kita baru satu blok kode.{p=0.3}Nggak ada yang dihapus."
    
    pause 1
    
    "NULL diletakkan di pangkuan Ryo. NULL tidak protes. Hanya menyipit."
    
    pause 1
    
    cewe1 "..."
    
    pause 0.5
    
    "Member 1 memotret diam-diam."
    
    pause 1
    
    mika "…lanjut.{p=0.5}Jadi, struktur dasarnya gini:"
    
    pause 0.5
    
    mika "  • using System; → izin pakai fungsi dasar kayak Console."
    mika "  • namespace → kayak folder buat ngelompokin kode."
    mika "  • class Program → kelas utama. Di Unity nanti, tiap script itu kelas."
    mika "  • static void Main → pintu masuk program. Di Unity, kita punya Start() dan Update()."
    mika "  • Console.WriteLine() → cetak teks ke konsol."
    
    pause 4
    
    ryo "Di Unity, kita pakai Debug.Log() buat ngecek sesuatu.{p=0.5}Tapi konsepnya sama:{p=0.3}suruh komputer ngomong."
    
    pause 0.5
    
    cewe2 "Debug.Log itu overload,{p=0.3}bisa masukin object juga."
    
    pause 0.5
    
    mika "Iya, bisa.{p=0.3}Nanti kita bahas di method."
    
    pause 0.5
    
    cewe2 "Ok."
    
    hide code_hello_world
    
    show output_hello_world at truecenter
    
    pause 1
    
    mika "Bisa coba bayangin gini:"
    
    pause 0.5
    
    mika "  • C# itu kayak...{p=0.5}resep masakan."
    mika "  • class itu buku resep."
    mika "  • method itu langkah-langkahnya."
    mika "  • Console.WriteLine() itu \"sajikan di piring\"."
    
    pause 1
    
    ryo "Dan error itu...{p=0.5}ikannya gosong."
    
    pause 0.5
    
    mika "…iya.{p=0.3}Kurang lebih."
    
    pause 0.5
    
    cowo2 "Gosong masih bisa dimakan."
    
    pause 0.5
    
    cowo1 "Tapi error nggak bisa di-compile."
    
    pause 1.5
    
    hide output_hello_world
    
    # ════════════════════════════════════════════════════════════════════════
    # CHOICE SYSTEM: Comprehension Check - LOOPING MENU
    # ════════════════════════════════════════════════════════════════════════
    
    # Reset question menu variables for this section
    $ question_a_shown = True
    $ question_b_shown = True
    $ question_c_shown = True

label question_menu:
    mika "Jadi…{p=0.3}ada yang mau ditanya sebelum kita lanjut?"
    
    menu:
        "Gimana cara bedain huruf besar-kecil yang bener?" if question_a_shown:
            jump choice_a_casing
        
        "Kenapa harus pake kurung kurawal?" if question_b_shown:
            jump choice_b_braces
        
        "Lanjut aja, ini masih masuk." if question_c_shown:
            jump choice_c_continue

label choice_a_casing:
    ryo "Kebiasaan.{p=0.5}Kamu nulis Console dengan C besar, itu standar.{p=0.7}Nama kelas di C# PascalCase.{p=0.5}Nama method juga PascalCase.{p=0.5}Nama variabel nanti camelCase.{p=0.7}Lama-lama hafal."
    
    pause 0.5
    
    mika "Visual Studio biasanya bantu kasih saran.{p=0.5}Kalau salah kapital, dia kasih garis merah.{p=0.5}Kamu nggak akan lupa kalau udah dikasih garis merah."
    
    pause 0.5
    
    cowo1 "Gue dulu suspect merah itu temen,{p=0.5}sekarang musuh bebuyutan."
    
    pause 0.5
    
    cowo2 "Sekarang?"
    
    pause 0.5
    
    cowo1 "Masih musuh, tapi gue ngerti kenapa dia marah."
    
    $ question_a_shown = False
    
    jump question_menu

label choice_b_braces:
    mika "Kurung kurawal itu buat nunjukin blok kode."
    
    pause 0.5
    
    mika "'Mulai dari sini sampai sini punya kelas ini.'{p=0.7}Atau 'isi dari method ini dari sini sampai sini.'"
    
    pause 0.5
    
    ryo "Kayak kandang.{p=0.5}Kode di dalamnya peliharaan kamu.{p=0.3}Di luar, liar."
    
    pause 0.5
    
    mika "…seriously?"
    
    pause 0.5
    
    ryo "It works."
    
    pause 0.5
    
    cowo2 "Gue setuju.{p=0.3}Analogi bagus."
    
    pause 0.5
    
    cowo1 "Lu setuju karena kamu suka kandang?"
    
    pause 0.5
    
    cowo2 "…gue suka peliharaan."
    
    $ question_b_shown = False
    
    jump question_menu

label choice_c_continue:
    mika "Oke, lanjut."
    
    jump chapter1_continuation

label chapter1_continuation:
    # ════════════════════════════════════════════════════════════════════════
    # 1.2 VARIABEL & TIPE DATA
    # "KOTAK-KOTAK KECIL DI MEMORI"
    # ════════════════════════════════════════════════════════════════════════
    
    mika "Sekarang.{p=0.5}Jika anda pengen nyimpen sesuatu.{p=0.5}Misalnya...{p=0.5}skor pemain."
    
    pause 0.5
    
    ryo "Atau nama NULL.{p=0.3}Atau umur NULL."
    
    pause 0.5
    
    mika "NULL umurnya berapa?"
    
    pause 0.5
    
    ryo "Error: variable not initialized."
    
    pause 0.5
    
    mika "…ya udah,{p=0.3}kita isi."
    
    pause 1
    
    # Mika types code on the laptop
    "Mika mengetik di laptop:"
    
    show code_variables at truecenter
    
    pause 3
    
    mika "Ini variabel."
    mika "  • int → bilangan bulat."
    mika "  • float → bilangan desimal.{p=0.3}(Kasih f di belakang, biar dikenali.)"
    mika "  • string → teks, pakai tanda petik."
    mika "  • bool → true/false."
    
    pause 3
    
    ryo "Di Unity, bakal sering pake int buat nyawa,{p=0.3}float buat kecepatan,{p=0.3}string buat nama item,{p=0.3}bool buat status pintu terkunci atau enggak."
    
    pause 1
    
    mika "Aturan penamaan:"
    mika "  • Boleh huruf, angka, underscore."
    mika "  • Tidak boleh diawali angka."
    mika "  • Tidak boleh pakai spasi."
    mika "  • Tidak boleh pakai kata kunci C# kayak class, int, void."
    
    pause 3
    
    ryo "Dan biasakan nama yang masuk akal.{p=0.5}a, b, c itu boleh,{p=0.3}tapi pas balik lagi seminggu kemudian,{p=0.5}kamu nggak akan ingat a itu apaan."
    
    pause 0.5
    
    mika "Self-reminder."
    
    pause 0.5
    
    cewe1 "Eh,{p=0.3}kalau misalnya lupa tipe data,{p=0.3}gimana?"
    
    pause 0.5
    
    mika "C# statically typed -- tipe harus ditulis.{p=0.5}Tapi Unity kadang pake var buat local variable."
    
    pause 0.5
    
    ryo "var itu kependekan.{p=0.3}Tapi tipe tetap ditentukan pas compile.{p=0.5}Nanti kita bahas."
    
    pause 0.5
    
    cewe1 "Oh, oke."
    
    pause 1
    
    hide code_variables
    
    show output_variables at truecenter
    
    pause 1
    
    # NULL falls asleep on Ryo's lap
    "NULL mulai merem di pangkuan Ryo. Ekornya masih bergerak-gerak."
    
    pause 1
    
    mika "Kita coba analogi:"
    mika "  • Variabel itu kayak kardus."
    mika "  • Tipe data itu ukuran dan bentuk kardus."
    mika "  • int kardus kecil buat angka."
    mika "  • string kardus panjang buat tulisan."
    mika "  • bool kardus khusus bendera merah/hijau."
    mika "  • Nama variabel itu label di luar kardus."
    
    pause 1
    
    ryo "Kalau lupa labelnya,{p=0.5}itumah harus buka satu-satu."
    ryo "Makanya catName lebih baik daripada x."
    
    pause 0.5
    
    mika "…dan NULL suka tidur di dalam kardus."
    
    pause 0.5
    
    hide output_variables
    
    ryo "Itu di luar analogi."
    
    pause 0.5
    
    cowo2 "Tapi valid."
    
    pause 1.5
    
    # ════════════════════════════════════════════════════════════════════════
    # QUICK EXERCISE – MULTIPLE CHOICE (WITH LOOPING)
    # ════════════════════════════════════════════════════════════════════════
    
    # Reset quiz variables for this section
    $ quiz_a_shown = True
    $ quiz_b_shown = True
    $ quiz_c_shown = True
    $ quiz_d_shown = True
    
    mika "Coba jawab ini.{p=0.3}Oke?"
    
    pause 0.5
    
    mika "Manakah deklarasi variabel yang BENAR di C#?"

label quiz_menu:
    menu:
        "A. int 1stPlace = 10;" if quiz_a_shown:
            jump quiz_answer_a
        
        "B. float speed = 5.2;" if quiz_b_shown:
            jump quiz_answer_b
        
        "C. string playerName = \"Mika\";" if quiz_c_shown:
            jump quiz_answer_c
        
        "D. bool isGameOver = True;" if quiz_d_shown:
            jump quiz_answer_d

label quiz_answer_a:
    mika "Nggak itu.{p=0.5}Variabel nggak boleh diawali angka."
    
    pause 0.5
    
    $ quiz_a_shown = False
    
    jump quiz_menu

label quiz_answer_b:
    mika "Hampir.{p=0.5}B itu kurang satu detail.{p=0.3}Harusnya 5.2f, bukan 5.2."
    
    pause 0.5
    
    $ quiz_b_shown = False
    
    jump quiz_menu

label quiz_answer_c:
    mika "Bener!"
    
    pause 0.5
    
    mika "A salah karena diawali angka."
    mika "B harusnya 5.2f (atau 5.2 double, tapi untuk float perlu f)."
    mika "D harusnya true (lowercase)."
    
    pause 0.5
    
    ryo "…lumayan."
    
    pause 0.5
    
    cewe1 "Phew."
    
    jump quiz_continue

label quiz_answer_d:
    mika "Setengah bener.{p=0.5}D nyimpennya benar, tapi True harusnya lowercase – true."
    
    pause 0.5
    
    $ quiz_d_shown = False
    
    jump quiz_menu

label quiz_continue:
    # ════════════════════════════════════════════════════════════════════════
    # 1.3 OPERATOR
    # "HITUNG, BANDINGKAN, PUTUSKAN"
    # ════════════════════════════════════════════════════════════════════════
    
    mika "Udah punya variabel.{p=0.5}Sekarang kita main sama angkanya."
    
    "Mika mengetik di laptop:"
    
    show code_operators at truecenter
    
    pause 3
    
    mika "Ini operator aritmatika:"
    mika "  • +, -, *, /, %% (modulus, sisa bagi)."
    mika "  • +=, -=, *=, dll itu jalan pintas."
    mika "  • ++ dan -- buat naik/turun 1."
    
    pause 2
    
    ryo "Di game, bakal sering ngitung damage:"
    ryo "health -= damage;"
    
    mika "Terus ada operator perbandingan:"
    mika "  • == (sama dengan), != (tidak sama), >, <, >=, <=."
    mika "  • Hasilnya bool."
    
    ryo "Dan operator logika:"
    ryo "  • && (dan), || (atau), ! (tidak)."
    ryo "  • Buat gabungin kondisi."
    
    mika "Contoh:"
    mika "if (health <= 0 && !isInvincible) {{ GameOver(); }}"
    
    hide code_operators
    
    show output_operators at truecenter
    
    cowo1 "Gue pernah lupa == pake = di if.{p=0.5}Langsung error."
    
    cowo2 "C# aman."
    
    cowo1 "Iya, untung."
    
    "NULL meregangkan badan. Kaki belakang mendorong mouse Ryo sampai ke ujung meja."
    
    pause 1.5
    
    show null_stretching
    
    ryo "..."
    
    pause 1
    
    ryo "Kamu bisa bayangin kayak gini:"
    ryo "  • Operator aritmatika itu kayak resep."
    ryo "  • Operator perbandingan itu kayak \"apakah susu masih cukup?\""
    ryo "  • Operator logika itu kayak \"kalau susu habis atau roti basi, beli lagi\"."
    
    mika "…kok jadi belanja."
    
    ryo "Hidup itu manajemen resource."
    
    cowo2 "Deep."
    
    hide output_operators
    
    # ════════════════════════════════════════════════════════════════════════
    # OPERATOR SECTION - LOOPING QUESTIONS
    # ════════════════════════════════════════════════════════════════════════
    
    # Reset operator tracking variables
    $ operator_a_shown = True
    $ operator_b_shown = True
    $ operator_c_shown = True
    
    mika "Ada pertanyaan?"

label operator_menu:
    menu:
        "Modulus itu guna buat apa?" if operator_a_shown:
            jump operator_answer_a
        
        "Kenapa pake == bukan =?" if operator_b_shown:
            jump operator_answer_b
        
        "Lanjut." if operator_c_shown:
            jump operator_continue

label operator_answer_a:
    ryo "Cek bilangan genap/ganjil.{p=0.5}Atau spawn musuh tiap 3 detik:"
    ryo "if (Time.frameCount %% 60 == 0)."
    
    pause 1
    
    mika "Atau distribusi item random.{p=0.3}Atau rotasi roda.{p=0.3}Banyak."
    
    pause 0.5
    
    cewe2 "Buat sistem giliran juga."
    
    $ operator_a_shown = False
    
    jump operator_menu

label operator_answer_b:
    mika "= itu assignment – masukin nilai."
    mika "== itu perbandingan – ngecek sama atau enggak."
    mika "Kalau tulis if (health = 0), itu bukan ngecek,{p=0.5}tapi nyetel health jadi 0.{p=0.5}Error di C#, untungnya."
    
    pause 1
    
    ryo "Bahasa lain ada yang ngasih warning.{p=0.3}C# langsung marah."
    
    pause 0.5
    
    cowo1 "C# tegas."
    
    cowo2 "Tsundere."
    
    $ operator_b_shown = False
    
    jump operator_menu

label operator_continue:
    mika "Oke, lanjut."
    
    # ════════════════════════════════════════════════════════════════════════
    # 1.4 INPUT/OUTPUT SEDERHANA
    # "NGOMONG SAMA KOMPUTER, DENGERIN BALASANNYA"
    # ════════════════════════════════════════════════════════════════════════
    
    mika "Di console, kita bisa minta input dari user."
    
    "Mika mengetik di laptop:"
    
    show code_input_output at truecenter
    
    pause 3
    
    ryo "Di Unity, input lebih sering dari keyboard/mouse:"
    ryo "Input.GetKeyDown(KeyCode.Space) buat lompat."
    ryo "Tapi konsepnya sama:{p=0.3}komputer nunggu respon."
    
    pause 1
    
    mika "Debug.Log() itu output buat kita, si programmer.{p=0.5}Nggak keliatan di game, cuma di Console Unity."
    
    hide code_input_output
    
    show output_input_output at truecenter
    
    pause 1
    
    ryo "Buat cek variabel, cek error,{p=0.3}atau...{p=0.5}ngeliat apakah NULL udah tidur di atas keyboard."
    
    # NULL is sleeping on the keyboard
    "NULL sudah tidur di atas keyboard Ryo. Ryo menekan tombol di sela-sela tubuh NULL. NULL tidak bergerak."
    
    pause 1.5
    
    show null_on_keyboard
    
    "Mika memotret dengan ponsel. Suara shutter ON."
    
    pause 0.5
    
    mika "Referensi lighting."
    
    pause 1
    
    hide output_input_output
    
    cowo2 "Kamu dokumenin semua ya?"
    
    mika "…iya."
    
    cowo1 "Ada folder khusus?"
    
    mika "Next question."
    
    # ════════════════════════════════════════════════════════════════════════
    # 1.5 KOMENTAR
    # "CATATAN UNTUK DIRI SENDIRI (DAN ORANG LAIN)"
    # ════════════════════════════════════════════════════════════════════════
    
    mika "Ini penting.{p=0.5}Mungkin keliatan sepele, tapi…"
    
    "Mika mengetik di laptop:"
    
    show code_comments at truecenter
    
    pause 3
    
    ryo "Guna:"
    ryo "  • Jelasin kode rumit."
    ryo "  • Reminder buat diri sendiri."
    ryo "  • Matiin kode sementara tanpa hapus."
    
    pause 1
    
    mika "Di Unity, bakal sering liat kode orang lain.{p=0.5}Atau balik ke kode anda sendiri 3 bulan kemudian."
    
    ryo "Dan kamu pasti  bakal bilang:{p=0.5}\"Ini siapa yang nulis?\""
    
    mika "…ternyata diri sendiri."
    
    ryo "It is what it is."
    
    mika "Makanya, kasih komentar.{p=0.5}Nggak perlu banyak,{p=0.3}tapi cukup buat inget alurnya."
    
    pause 1
    
    hide code_comments
    
    show output_comments at truecenter
    
    cowo1 "Gue guilty banget."
    
    cowo2 "Sama.{p=0.3}Script gue 3 bulan lalu kayak bahasa alien."
    
    cewe1 "Aku jadi takut."
    
    cewe2 "Komen aja dari awal.{p=0.3}Nggak rugi."
    
    hide output_comments
    
    # ════════════════════════════════════════════════════════════════════════
    # COMMENT SYNTAX QUIZ
    # ════════════════════════════════════════════════════════════════════════
    
    # Reset comment quiz variables
    $ comment_a_shown = True
    $ comment_b_shown = True
    $ comment_c_shown = True
    $ comment_d_shown = True
    
    pause 1
    
    mika "Coba jawab:"
    mika "Manakah penulisan komentar yang benar di C#?"

label comment_menu:
    menu:
        "A. // lorem ipsum" if comment_a_shown:
            jump comment_answer_a
        
        "B. /* multi-line comment */ (dapat dipakai)" if comment_b_shown:
            jump comment_answer_b
        
        "C. Keduanya benar" if comment_c_shown:
            jump comment_answer_c
        
        "D. Keduanya salah" if comment_d_shown:
            jump comment_answer_d

label comment_answer_a:
    mika "Nggak salah sih, tapi A cuma setengah jawaban."
    
    pause 0.5
    
    $ comment_a_shown = False
    
    jump comment_menu

label comment_answer_b:
    mika "B juga bener, tapi cuma setengah jawaban.{p=0.3}Multi-line comment juga valid."
    
    pause 0.5
    
    $ comment_b_shown = False
    
    jump comment_menu

label comment_answer_c:
    mika "Betul.{p=0.3}Dua-duanya valid."
    
    pause 0.5
    
    ryo "…belajar cepat juga."
    
    jump comment_continue

label comment_answer_d:
    mika "Nggak.{p=0.5}Yang bener C.{p=0.3}Dua-duanya bisa dipakai.{p=0.3}Bedanya cuma panjang pendek."
    
    pause 0.5
    
    $ comment_d_shown = False
    
    jump comment_menu

label comment_continue:
    # ════════════════════════════════════════════════════════════════════════
    # SIDE-STORY: "HUJAN YANG TAK KUNJUNG REDA"
    # (The Rain That Won't Stop)
    # ════════════════════════════════════════════════════════════════════════
    
    scene bg_klub_sore
    # TODO: BG with heavy rain outside, fogged windows, warm desk lamp
    # IMAGE: bg_klub_sore_rain.png - Club room afternoon with heavy rain visible through window
    # SOUND: sfx_heavy_rain.mp3 playing in background
    
    "Suara air mengalir deras. Jendela mulai berkabut. Lampu meja menyala hangat. Beberapa anggota klub masih berkumpul, tetapi satu per satu mulai melihat jam."
    
    "Belajar entah kenapa terkadang menyenangkan, bukan?"
    "Bahkan sampai lupa waktu dan cuaca."
    "Siapa yang sangka sudah hujan lama dari tadi."
    
    cowo1 "Aku duluan ya.{p=0.5}Takut nggak bisa lewat kalau air makin naik."
    
    cowo2 "Iya, sama.{p=0.3}Nanti di rumah kabarin."
    
    cewe1 "Titip NULL ya,{p=0.3}jangan sampai dia ngambek."
    
    cewe2 "Sampai ketemu besok...{p=0.5}semoga besok nggak banjir."
    
    "Mereka berempat keluar. Suara pintu ditutup."
    
    pause 1
    
    "Sekarang tinggal Ryo, Mika, kamu, dan NULL. NULL masih tidur di atas keyboard."
    
    mika "…Kita lanjut?{p=0.5}Atau udah cukup?"
    
    pause 0.5
    
    ryo "Bisa lanjut bentar.{p=0.5}Mungkin hujan reda setengah jam lagi."
    
    pause 0.5
    
    mika "Oke.{p=0.3}Tadi terakhir di operator logika, kan?"
    
    pause 1
    
    "Mereka membahas sedikit tentang penggunaan operator dalam kondisi kompleks. Ryo memberi contoh kode sederhana. Mika mencatat di Notion. NULL bergerak gelisah, tapi tetap tidur."
    
    # TIME PASSAGE
    pause 1.0
    
    scene bg_klub_sore
    # TODO: BG evening with heavier rain, darker sky, lightning visible
    # IMAGE: bg_klub_sore_heavy_rain.png - Club room evening, rain intensifying, darker lighting
    # SOUND: sfx_heavier_rain.mp3, occasional thunder
    
    "Sekitar 30 menit berlalu. Hujan tak kunjung reda. Malah semakin lebat. Kilat menyambar jauh di luar."
    
    ryo "…Sepertinya nggak reda-reda."
    
    pause 0.5
    
    mika "Lo—{p=0.3}eh, kamu…{p=0.5}pulang?{p=0.3}Atau nunggu dulu?"
    
    pause 1
    
    "Tiba-tiba ponselmu bergetar. Kamu melihat layar."
    
    pause 1
    
    mika "Oh, dapat telepon."
    
    pause 1
    
    "Mika dan Ryo menoleh ke arahmu – mereka tidak berbicara langsung, hanya mengamati."
    
    pause 2
    
    "Setelah kamu menutup telepon…"
    
    pause 0.5
    
    mika "Sudah dijemput, ya?{p=0.5}Hati-hati di jalan."
    
    pause 0.5
    
    ryo "Sampai jumpa besok.{p=0.3}Kalau sekolah nggak libur."
    
    pause 1
    
    "Kamu mengambil tasmu. Langkah kakinya menghilang di balik pintu. Kini hanya Ryo, Mika, dan NULL di ruang klub. Suara percakapan mereka menjauh, tenggelam dalam deru hujan."
    
    pause 1
    
    mika "…Jadi kita berdua aja."
    
    pause 0.5
    
    ryo "Tiga.{p=0.3}NULL ikut."
    
    pause 0.5
    
    mika "Iya, tiga."
    
    # NIGHT SCENE
    scene bg_klub_night
    # TODO: BG night time, dimly lit corridor, students in aula, flooded street visible through window
    # IMAGE: bg_klub_night_rain.png - School corridor at night, heavy rain, flooded street outside
    # SOUND: sfx_heavy_rain_constant.mp3
    
    "Beberapa jam kemudian. Hujan belum berhenti. Lampu koridor redup. Dari jendela besar, terlihat jalan raya di bawah mulai tergenang. Beberapa siswa lain terlihat lalu-lalang di lorong – ada yang duduk di tangga, ada yang menelepon orang tua. Suasana sekolah malam yang ganjil."
    
    pause 1
    
    "Ryo berdiri di dekat jendela, mengenakan hoodie. Earphone terpasang. Matanya kosong menatap lampu mobil yang sesekali melintas di tengah genangan."
    
    pause 1
    
    "Mika muncul dari ujung koridor. Berhenti beberapa langkah di belakangnya."
    
    pause 0.5
    
    mika "…Ngganggu?"
    
    pause 1
    
    "Ryo tidak menjawab. Dia hanya menoleh sedikit – tanda sadar ada orang."
    
    pause 0.5
    
    mika "Lagi ngapain?{p=0.3}Nunggu hujan reda?"
    
    pause 1
    
    "Ryo mencabut satu earphone, memberikannya ke Mika. Tanpa bicara."
    
    pause 1
    
    mika "…what?"
    
    pause 0.5
    
    ryo "Yoru to Ame. Vibe-nya cocok sama situasi."
    
    pause 0.5
    
    mika "Oh.{p=0.5}Kamu suka lagu beginian?"
    
    pause 1
    
    ryo "Suasananya cocok."
    
    pause 0.5
    
    mika "…Maksudnya?"
    
    pause 0.5
    
    ryo "Hujan.{p=0.5}Jalanan mulai banjir.{p=0.5}Sekolah sepi.{p=0.5}Orang-orang panik.{p=0.7}Tapi di sini... tenang."
    
    pause 1
    
    mika "Kamu nggak panik?"
    
    pause 0.5
    
    ryo "Untuk apa?{p=0.5}It is what it is. Sudah terjadi.{p=0.7}Yang bisa dilakukan cuma nunggu,{p=0.3}atau cari cara bertahan."
    
    pause 1
    
    mika "…Kamu udah mikir cara bertahan?"
    
    pause 1
    
    ryo "Mi instan tinggal empat.{p=0.5}Air galon setengah.{p=0.5}NULL bisa makan ikan kaleng.{p=0.7}Kalau besok pagi air masih tinggi, kita bisa minta bantuan guru atau satpam.{p=0.5}Atau naik ke atap.{p=0.5}Tapi sejauh ini belum perlu."
    
    pause 1.5
    
    mika "…Selalu ada hitungannya, ya."
    
    pause 1
    
    ryo "Hm?"
    
    pause 2
    
    "Hening. Hanya suara hujan dan musik yang mengalir pelan dari earphone yang mereka bagi."
    
    pause 3
    
    mika "…Aku balik ke ruangan dulu.{p=0.5}Dingin."
    
    pause 1
    
    ryo "Oke.{p=0.5}NULL mungkin butuh selimut darurat.{p=0.5}Kain di kursi bisa dipakai."
    
    pause 0.5
    
    mika "Kamu nggak kedinginan?"
    
    pause 0.5
    
    ryo "Nggak.{p=0.3}Hoodie tebal."
    
    pause 0.5
    
    mika "…Ya sudah.{p=0.3}Jangan terlalu lama di sini."
    
    pause 1
    
    "Dia berbalik, melangkah pergi. Dua langkah, lalu berhenti."
    
    pause 0.5
    
    mika "…Ryo."
    
    pause 0.5
    
    ryo "huh???"
    
    pause 0.5
    
    mika "…Nggak.{p=0.5}Jawabannya dah dapat juga."
    
    pause 1
    
    "Dia melanjutkan langkah, menghilang di balik rak buku."
    
    # BACK AT CLUB ROOM - LATE NIGHT
    scene bg_klub_night
    # TODO: BG late night, only desk lamp on, NULL on beanbag wearing Ryo's hoodie, Mika asleep at desk
    # IMAGE: bg_klub_night_late.png - Late night, minimal lighting, Mika asleep at desk
    
    "Mika kembali ke tempatnya. NULL sudah pindah ke kursi beanbag, meringkuk di hoodie Ryo yang sengaja ditinggal. Mika duduk di kursi putar, menatap layar laptop yang sudah masuk mode sleep. Matanya berat."
    
    pause 1
    
    "Beberapa menit kemudian, dia merebahkan kepala di meja. Tertidur."
    
    pause 2
    
    "Ryo masih di tempat yang sama. Kini tanpa earphone. Matanya menyipit menatap genangan yang sudah mencapai setengah ban mobil di jalan. Ponselnya menampilkan info tinggi muka air."
    
    pause 1
    
    ryo "…15 cm per jam.{p=0.5}Kalau terus begini,{p=0.5}dalam 4 jam air masuk lantai dasar."
    
    pause 1
    
    "Dia berbalik. Berjalan pelan kembali ke ruang klub."
    
    pause 2
    
    # Back in club room
    # TODO: SHOW RYO entering, seeing Mika asleep, covering her with jacket
    
    "Ryo melihat Mika tertidur di meja. NULL di beanbag. Dia diam sejenak, lalu mengambil jaket cadangannya dari lemari – tanpa menarik hoodie yang dipakai NULL – dan menyelimutkan ke Mika."
    
    pause 1
    
    "NULL membuka satu mata. Menilai. Lalu kembali tidur."
    
    pause 0.5
    
    ryo "…when ya."
    
    pause 1
    
    "Dia duduk di lantai, menyandarkan punggung ke dinding. Dia memandang Mika sebentar, lalu mengalihkan pandangan ke luar jendela."
    
    pause 3
    
    # MORNING SCENE
    scene bg_klub_morning
    # TODO: BG morning grey light through window, rain still falling lightly, softer atmosphere
    # IMAGE: bg_klub_morning_rain.png - Morning with grey light, rain still falling
    
    "Cahaya kelabu masuk melalui jendela. Pagi hari. Hujan masih turun rintik-rintik."
    
    pause 1
    
    "Mika terbangun. Jaket Ryo melorot dari bahunya. Dia menoleh – Ryo sudah tidak di lantai. NULL menggeliat di beanbag."
    
    pause 1
    
    "Suara ketukan pintu."
    
    pause 0.5
    
    "Seorang guru matematika (dari luar): Assalamu'alaikum...{p=0.5}ada orang di dalam?"
    
    pause 1
    
    "Mika bergegas membuka pintu. Seorang guru berdiri dengan payung basah."
    
    pause 0.5
    
    guru_MTK "Oh, kamu!{p=0.5}Saya kira cuma saya yang nekat datang.{p=0.7}Yang lain bagaimana?{p=0.3}Selamat?"
    
    pause 1
    
    mika "Kami... baik, Pak.{p=0.5}Ada beberapa siswa di aula.{p=0.5}Saya dan Ryo di sini sejak semalam."
    
    pause 1
    
    guru_MTK "Ryo?{p=0.3}Mana dia?"
    
    pause 0.5
    
    mika "…Tadi di sini.{p=0.3}Mungkin ke toilet."
    
    pause 1
    
    "Dari ujung koridor, Ryo muncul dengan dua bungkus mi instan dan air mineral. Wajahnya datar."
    
    pause 0.5
    
    ryo "Sarapan.{p=0.5}NULL sudah dikasih ikan."
    
    pause 1
    
    guru_MTK "Kalian ini...{p=0.5}kayak sudah punya rencana darurat."
    
    pause 1
    
    ryo "It is what it is."
    
    pause 2
    
    # morning scene
    scene bg_klub_morning
    # TODO: Final shot - NULL sleeping on keyboard, monitors off, rain on window, two backpacks side by side
    # IMAGE: bg_klub_credit.png - Empty club room with NULL on keyboard, two backpacks close together
    
    "NULL tidur di atas keyboard. Layar monitor mati. Sisa hujan mengalir di kaca."
    
    pause 1
    
    "Di sudut, dua ransel berjejer – satu hitam, satu abu-abu. Hampir bersentuhan."
    
    pause 2
    
    ryo "Besok kita lanjut.{p=0.5}Atau lusa."
    
    pause 1
    
    mika "Tergantung kapan balik lagi ke sini."
    
    pause 1
    
    ryo "…Iya."
    
    pause 1
    
    "Suara hujan masih terdengar. NULL mendengkur pelan. Layar perlahan gelap."
    
    # UNLOCK MIKA'S JOURNAL AFTER CHAPTER 1 COMPLETION
    $ persistent.mika_journal_unlocked = True
    
    return