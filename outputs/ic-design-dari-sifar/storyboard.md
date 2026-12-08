# IC Design dari Sifar

Empat video Bahasa Melayu Malaysia untuk penonton awam. Ikut turutan 13 bab HTML, dengan latihan ramal–tunggu–dedah seperti makmal asal. Tiada pengetahuan coding diperlukan. Contoh yang berulang ialah meminta cip mengira 5 + 3. Sasaran episod 1–3 sekitar 5–8 minit setiap satu. Sediakan hingga 10 minit untuk episod 4 yang memuatkan lima kajian kes dan amali. Utamakan contoh lengkap dan ruang berfikir. Anggaran mengikut narasi sebenar.

| Video | Bab dan babak | Objektif, visual dan semakan |
| --- | --- | --- |
| 1 · Dari bit ke penjumlah | 1 Peta jalan (45–65 s), 2 Binari dan hex (65–90 s), 3 Boolean dan gate (75–100 s), 4 Litar gabungan dan adder (110–145 s) | Buka dengan 5 + 3 pada paparan. Bezakan arahan software dan litar tetap melalui aliran reka → uji → susun atur. Hidupkan petak berberat 8, 4, 2, 1, baca 0101 dan 0011, kelompok empat bit jadi hex. Uji XOR dan NAND dengan sapuan jadual kebenaran. Bina half adder, tambah carry-in kepada full adder, jejak empat lajur dari kanan untuk 0101 + 0011 = 1000. Ramal jumlah dan terangkan mengapa carry-out akhir sifar. |
| 2 · Bagaimana cip mengingat | 5 Latch dan flip-flop (90–120 s), 6 Counter, register dan FSM (100–135 s), 7 Transistor MOS dan CMOS (95–130 s) | Bezakan isyarat D, enable dan clock secara visual. Mainkan D berubah ketika latch terbuka dan F/F hanya tangkap di tepi menaik, dengan D stabil sekitar tepi dan Q dikekalkan di antaranya. Tunjukkan register menyimpan 1000, counter 2-bit mengira 00→01→10→11→00, dan FSM akses dua keadaan dengan input dan tindakan jelas. Masuk ke keratan rentas nMOS Three.js, tunjuk source, drain, gate, oksida, substrat jenis p dan saluran konseptual. Beralih ke inverter CMOS dan jejak keadaan stabil bagi input 0 dan 1. |
| 3 · Dari transistor ke Verilog | 8 Gate CMOS, delay dan kuasa (100–130 s), 9 Verilog asas (85–110 s), 10 Verilog berjujukan (115–155 s) | Jejak pull-up pMOS selari dan pull-down nMOS bersiri untuk NAND, kemudian banding kapasitans beban pada lengkung RC ilustratif. Ukur delay dari 50% input ke 50% output; asingkan kuasa pensuisan, kebocoran dan arus litar pintas. Animasikan kod assign sebagai dua hubungan serentak; kaitkan selalu aktif dengan adder. Tunjuk always @(posedge clk) dan <= dalam register dua peringkat, reset yang dinyatakan, counter dan shift register. Bezakan gelung yang menjana perkakasan daripada langkah per clock. Mikrosemak ramalan Q dan jejak clock. |
| 4 · Dari skematik ke projek cip | 11 DSCH dan Microwind (75–100 s), 12 Kertas kerja dan projek (210–275 s), 13 Kuiz dan glosari (75–100 s) | Tunjuk litar → stimulus → waveform di DSCH, kemudian langkah kompilasi/import yang sesuai dalam Microwind → lapisan → DRC → parasitik. Gunakan rajah animasi untuk proses, tiada tuntutan tool dijalankan. Lima kajian kes ringkas dari fail asal: ALU PTL/GDI, DPU CDMA, full adder transmission gate, pengekodan FM0/Manchester, dan VSM. Untuk Manchester tetapkan konvensyen polariti; untuk FM0 tunjuk peralihan sempadan dan tambahan di tengah bit 0. Capstone konseptual VSM buat fetch–decode–execute untuk 5 + 3 tanpa mendakwa program atau susunan mikroarahan yang sama dengan kertas. Cadangkan satu eksperimen adder dengan pembolehubah terkawal, kemudian kuiz dan glosari visual. |

Setiap bab terdiri daripada 2–5 shot yang bergerak apabila ada perubahan konsep, dengan satu idea atau keputusan utama setiap shot. Mulakan setiap episod dengan soalan, sambung dari hasil sebelumnya, dan akhiri dengan ramal–dedah atau uji kefahaman. Tahan visual ketika penerangan penting dan beri sekurang-kurangnya 3 saat untuk berfikir sebelum dedah. Gunakan analogi ringkas dahulu, kemudian nama teknikal. Elakkan sarat jargon dan tunjuk sebab fizikal atau hubungan logik melalui animasi.

## Sumber untuk semakan

Nombor ialah halaman PDF fizikal kecuali bila dirujuk sebagai slaid. Paparkan label pendek pada shot dan beri nama penuh serta julat halaman dalam sumber yang disertakan. HTML membekalkan turutan, makmal dan gaya bahasa.

- Bab 1 · Module 1 EDA PPTX, slaid 2–5, dan manual Microwind/DSCH hlm 7–8, 43–45 untuk konteks alat.
- Bab 2–3 · Module 2 Digital Logic Fundamentals hlm 5–10. Bandingkan NAND dengan manual hlm 43–44.
- Bab 4 · Module 2 hlm 7–11, Module 3 Digital Logic Design hlm 6, dan manual hlm 56–62. Add4Sign.pdf ialah imbasan; tiada kebergantungan pada PDF itu.
- Bab 5–6 · Module 2 hlm 12–17, Module 5 Sequential Verilog hlm 5–11, 18–19, 25–30. FSM contoh dilukis semula; semak semantik dengan IntrotoVerilog hlm 25–26.
- Bab 7 · Module 4 MOS Transistor and CMOS fundamentals hlm 4–6 dan manual hlm 13–17, 29, 33–34. Keratan rentas ilustrasi tanpa skala, voltan ambang diterangkan secara relatif kepada source.
- Bab 8 · Module 3 hlm 4–5, Module 4 hlm 6, 8–10 dan manual hlm 40–45. Lengkung RC pengajaran dengan unit masa ternormal, bukan output SPICE. Jika tunjuk P ≈ αCV²f, α ialah bilangan purata peralihan 0→1 per kitar dan C beban efektif, f tetap untuk perbandingan. Bezakan kuasa dengan tenaga.
- Bab 9 · Module 5 Day 1 hlm 4–8, IntrotoVerilog hlm 3–4, 11–14.
- Bab 10 · Module 5 Sequential Verilog hlm 5–10, 14–15, 18–24, 25–30. Bezakan asynchronous reset daripada sampel D di tepi masa; elak kesan race dalam penerangan.
- Bab 11 · Module 3 hlm 4–8, Module 4 hlm 8–11, Sequential Verilog hlm 31–33 dan manual hlm 35–45, 50, 170–172.
- Bab 12 · Paper 1 IJMEMR hlm 1–4, Paper 2 CDMA DPU hlm 1–4, Paper 3 Sharma hlm 1–4, Paper 4 FM0/Manchester hlm 2–3, Paper 5 VSM hlm 1–4. Bezakan hasil yang dilaporkan dalam kajian daripada contoh pengajaran. Tiada angka prestasi tanpa keadaan model dan sumber yang lengkap.
- Bab 13 · Dapatan dan latihan semula daripada sumber bab terdahulu.

## Produksi dan semakan

- Kanvas vektor 2D untuk schematic, trace, kod dan jadual. Three.js untuk keratan rentas MOS. Satu palet konsisten; teks besar untuk telefon, 0/1 dilabel walaupun warna membantu. Tiada tangkapan skrin halaman sebagai isi utama.
- Pengiraan binari, nilai gate, carry, perubahan register/counter dan gelombang encoding dijana daripada fungsi deterministik yang sama seperti visual. Semak lapan kombinasi full adder, empat NAND, urutan Q, rollover, dan konvensyen encoding sebelum render. Kebenaran model logik tidak membuktikan timing fabrikasi sebenar.
- Gemini TTS per ayat atau kumpulan ayat dalam Bahasa Melayu Malaysia, satu suara dan panduan sebutan untuk MOS, CMOS dan istilah HDL. Hantar skrip narasi sahaja kepada Gemini. Kedua-dua credential diambil daripada environment. Gunakan audio sebenar sebagai dasar timeline, tambah ruang untuk kuiz, dan bina SRT bersegmen.
- Render sampel bernarasi yang mengandungi formula dan giliran visual, semak di skrin kecil dan dengar sebutan. Render setiap episod selepas pembetulan. Sahkan stream audio/video, durasi, bingkai awal/tengah/akhir, sync teks, keterbacaan dan jadual rujukan. Simpan MP4, SRT, narasi, kod sumber, panduan bina dan rujukan dalam folder output.

## Hasil pembelajaran dan projek pertama

Penonton membina penjumlah empat bit tanpa tanda dengan register output, iaitu blok yang boleh masuk ke dalam cip. Spesifikasi: A dan B empat bit, jumlah lima bit, output sifar ketika reset aktif di tepi menaik, kemudian sampel satu jumlah setiap tepi aktif. Bezakan hasil simulasi blok, cip sedia fabrikasi, dan kemahiran jurutera. Projek membina asas ke arah kerjaya IC design melalui amalan reka, semak, baiki dan dokumentasi.

| Video | Tambahan visual berbanding makmal HTML | Dialog dan latihan dengan hasil yang boleh diperiksa |
| --- | --- | --- |
| 1 | Makmal tambah binari kembangkan kepada empat lajur berkait dengan litar full adder. Setiap carry bergerak ke lajur seterusnya. | “Kalau satu tambah satu dalam binari, apa yang ditulis dalam lajur ni, dan apa yang dibawa ke kiri?” Tunggu 3 saat. “Tulis kosong. Bawa satu.” Cuba 15 + 1 dengan tangan. Hasil lima bit 10000 menunjukkan kenapa lebar output penting. |
| 2 | Makmal latch dan flip-flop gunakan paksi masa jelas, penanda tepi dan garis nilai Q sebelum/selepas tepi. Keratan rentas nMOS berputar sedikit untuk tunjuk oksida dan kedudukan saluran. | “Masa bergerak ke kanan. Di garis D, atas bermaksud satu. Clock naik pada tanda ini. Kalau D jadi kosong selepas tanda itu, adakah Q flip-flop jatuh sekali?” Tunggu 3 saat. “Q kekal satu hingga tepi menaik yang seterusnya.” Lukis register yang menangkap 01000 dan kekal walaupun A atau B berubah. |
| 3 | Makmal always tambah paparan serentak baris kod, perkakasan dan trace output. Uji dua input biasa serta kes limpahan, dan lihat reset mengambil kesan pada tepi aktif. | “Baca tanda kurang-daripada sama-dengan ini sebagai kemas kini register selepas sampel clock, dalam blok ini. A lima dan B tiga, reset tak aktif. Jumlah mana yang tersimpan pada tepi ini?” Tunggu 3 saat. “Lapan, atau kosong satu kosong kosong kosong.” Bina RTL dan jalankan `iverilog -g2012 -o sim adder4_registered.v tb_adder4.v && vvp sim` dari folder makmal. Testbench menyemak semua 256 pasangan, reset dan perubahan antara tepi. Jangka `PASS: 256 pasangan`. |
| 4 | Laluan menu DSCH/Microwind jadi jejak berlapis dari spesifikasi, RTL, check logik, netlist, place/route, DRC dan LVS. Contoh layout inset menerangkan dua check berbeza. | “Transistor di layout tersambung betul, tapi dua jalur logam terlalu rapat. Pemeriksaan mana yang patut gagal?” Tunggu 3 saat. “DRC semak jarak. LVS banding sambungan ekstrak dengan skematik rujukan.” Makmal gagal-baiki: matikan carry dengan mengehadkan jumlah kepada empat bit dahulu, jalankan semula dan lihat 15 + 1 gagal. Baiki melalui sifar tambahan pada kedua-dua operand. Kemudian ubah secara bebas kepada adder 3-bit dengan output 4-bit dan uji 7 + 1. |

Makmal menyertakan fail RTL, testbench, arahan dan keputusan yang dijangka. Video 4 bezakan netlist sintesis dan ilustrasi layout daripada DRC/LVS sebenar. Pelajar boleh bina portfolio mini daripada spesifikasi satu muka surat, RTL, log ujian, waveform beranotasi dan catatan perubahan. Projek seterusnya tambah pilihan ADD/XOR, kemudian pelajari PDK, standard cell, timing, place-and-route dan sign-off sebelum fabrikasi.

## Kajian kes dalam video 4

| Masa | Rujukan | Aksi visual dan dapatan |
| --- | --- | --- |
| 24–32 s | Paper 1, PDF hlm 4, rajah 9–10 dan jadual 2 | Tukar pemilih operasi pada ALU sebit. Bezakan fungsi logik daripada pilihan topologi PTL/GDI dan tanya kesan pada paras isyarat serta bilangan transistor. |
| 24–32 s | Paper 2, PDF hlm 3, rajah 3(b) dan hlm 4 | Gerakkan penanda sampel melalui pengesan, correlator, blok jumlah dan paparan. Tunjuk contoh fungsi digital selepas front-end penerima. |
| 26–34 s | Paper 3, PDF hlm 3, rajah 9–11 dan hlm 4, jadual 2 | Gerakkan pemilih pada MUX 2:1 yang dibina dengan transmission gate. Apabila A⊕B = 0, carry ikut B. Apabila A⊕B = 1, carry ikut C_in. Bandingkan idea reka bentuk dengan hasil kuasa dalam keadaan ujian yang dilaporkan. |
| 30–40 s | Paper 4, PDF hlm 2, rajah 3–4 | Mainkan bit 1,0,1 sejajar dalam dua trace. Nyatakan konvensyen Manchester video, tambah peralihan pertengahan bagi sifar untuk FM0. Fokus pada timing peralihan. |
| 55–75 s | Paper 5, PDF hlm 2–3, peranan blok dan pengawal | Terangi PC, memori program, pengawal, register, ALU dan output ikut urutan. Guna 5 + 3 sebagai contoh pengajaran. Tunjuk beza satu operasi adder dan urutan arahan yang menggerakkannya. |
| 45–60 s | Module 5 Day 1, PDF hlm 8, Module 3, PDF hlm 6 | Demonstrasi kes gagal 15 + 1, baiki lebar, ulang dan tunjuk hasil portfolio. Angka ujian datang daripada makmal sendiri. |
