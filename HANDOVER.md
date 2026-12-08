# Handover kepada Claude · IC Design dari Sifar

Teruskan kerja pada branch **ic-design** dalam zlen2024/Claude-cloud. Matlamatnya ialah bengkel video Bahasa Melayu Malaysia untuk orang yang bermula tanpa asas elektronik, coding atau terminal. Mereka mesti boleh buka dua fail kosong, bina dan uji satu blok cip digital sendiri, baca waveform dan cari punca bila ujian gagal.

## Sambung di sini

**Buat semula sampel debug 15 + 1 dahulu.** Pengguna menolak sampel lama kerana kebanyakannya paparan statik, dan perubahan visual tidak ikut sebutan VO. VO lama juga pernah membacakan arahan TTS. Arahan itu sudah dibuang daripada lima klip dan sampel 4:50 dibina semula. Pembetulan VO itu tidak menyelesaikan aduan animasi. **Video baharu dengan pergerakan yang disegerakkan kepada VO belum dibuat.** Jangan teruskan render semua episod sehingga pengguna melihat sampel baharu dan memberi arahan.

1. Mula daripada [skrip Melayu](outputs/ic-design-extended/source/ep-sampel.txt), [pelan masa](outputs/ic-design-extended/sample/timeline.json), [sari kata](outputs/ic-design-extended/sample/Sampel-Debug-15-plus-1.srt) dan VCD Icarus dalam [makmal](outputs/ic-design-extended/sample/lab/README.md). Timeline dan SRT sedia ada memberi sempadan babak serta anggaran cue. Untuk animasi baharu, semak kata kunci terhadap trek audio sebenar menggunakan transkripsi setempat dan catat cap masa sebelum mengarang gerakan.
2. Bina visual yang bergerak untuk menerangkan tindakan, dengan masa berpandukan VO. Apabila VO menyebut 20, 25 dan 26 ns, gerakkan kursor pada trace sebenar. Pada 20 ns, papar A=1111, B=0001, sum4=0000 dan Q masih 01000. Pada tepi 25 ns, Q mengambil 00000. Pada 26 ns, tunjuk assertion gagal. Dalam Manim, lalukan carry dari kanan ke kiri satu lajur demi satu. Dalam paparan kod, serlahkan empat bit dan tambah sifar pada setiap operand ketika VO menerangkannya. Ulang run yang sama dan dedahkan Q=10000 serta PASS. Hadkan paparan pegun kepada jeda yang bertujuan, contohnya saat penonton diminta meramal.
3. Semak satu potongan pendek dengan audio, termasuk awal dan akhir ayat pada babak yang dipotong. Pastikan gelombang, nilai bit, tumpuan kod dan cue sari kata boleh dibaca pada saiz telefon. Nilai sampel mengikut visual yang bergerak bersama penerangan, bukan sekadar kewujudan fail MP4.

## Apa yang telah siap

- Enam skill projek dalam [.agents/skills](.agents/skills). Skill [electronics-educational-animation](.agents/skills/electronics-educational-animation/SKILL.md) memilih skill khusus mengikut babak. Baca [AGENTS.md](AGENTS.md) untuk arahan kerja.
- [Versi pendek asal](outputs/ic-design-dari-sifar/README.md) ada sumber empat episod, skrip Melayu dan makmal. Ia rujukan gaya dan sejarah. Pengguna mendapati clock, Verilog, testbench dan layout terlalu cepat.
- [Storyboard bengkel](outputs/ic-design-extended/storyboard.md) membahagi 75 minit kepada 16 + 16 + 27 + 16. Manim untuk logik/carry dan waveform, Manimtronics untuk RC, Schemdraw untuk skematik, ngspice untuk data analog, Three.js untuk keratan rentas MOS. [Semakan tools](outputs/ic-design-extended/sources-and-tools.md) merekod keserasian dan muka surat PDF asal. [Semakan Astra High](outputs/ic-design-extended/astra-review.md) menilai pelan yang disemak 9.52/10. Skor itu untuk storyboard.
- Icarus dijalankan pada RTL dan netlist Yosys bagi 256 pasangan, termasuk ujian reset segerak selepas Q menyimpan 10000. Versi rosak benar-benar gagal pada 26 ns dengan expected=10000 got=00000. Sertakan latihan 3-bit bebas, jawapan berasingan, dan cara membuka VCD dalam GTKWave.
- ngspice mengukur delay RC 50% pada 6.931 ns (10 pF) dan 13.863 ns (20 pF), dengan R=1 kΩ. Bukti, data dan netlist ada dalam [tools](outputs/ic-design-extended/tools). Sintesis ialah sel generik. Layout, contoh DRC/LVS dan model transistor ialah penerangan pada tahap ini. Tiada produksi empat episod bengkel atau pengesahan foundry.

## Menjalankan semula

Gunakan persekitaran sendiri. Path /tmp yang muncul dalam log lama ialah ruang sementara mesin asal.

- Digital: dari folder hasil bengkel, jalankan `bash sample/lab/replay.sh` dengan Icarus Verilog (iverilog dan vvp) dalam PATH. Untuk netlist Yosys yang sudah ada, kompil `tools/adder4_netlist.v` bersama `sample/lab/tb_adder4.v` dan jalankan dengan argumen `+SEMUA`.
- Visual: Manim Community 0.20.1 diuji bersama Manimtronics 0.1.0 (commit 0fc983f963473d0aec784e7a3e67ec5f999ad1d3), Schemdraw 0.23, Python 3.12, LaTeX, dvisvgm dan FFmpeg. Untuk Three.js, jalankan `npm ci --prefix source`, kemudian `node source/build-mos.mjs`; gunakan `CHROMIUM_PATH` jika path Chromium berbeza.
- Media: ikut arahan pengguna, MP4, WAV serta zip yang mengandungi media tidak masuk Git. Jika pengguna memberikan trek campuran semula, letak di `outputs/ic-design-extended/sample/narasi.wav` dan gunakan timeline/cue yang dikongsi, atau selaraskan semula selepas mengedit audio. Jika menerima WAV individu, [render-sample.sh](outputs/ic-design-extended/source/render-sample.sh) membina contoh lama daripada `voice/` dan [manifest semakan](outputs/ic-design-extended/source/voice-review.json). Ia rujukan implementasi dan kestabilan eksport, bukan reka bentuk visual untuk diteruskan.
- Kredit: guna VO sedia ada jika tersedia. [check_voice.py](outputs/ic-design-extended/source/check_voice.py) menyemak WAV secara setempat. [voice.py](outputs/ic-design-extended/source/voice.py) tidak memanggil Gemini tanpa `--generate`, lalai maksimum satu permintaan, dan menghantar teks narasi sahaja. Semak audio lokal sebelum membina timeline. Jangan gunakan generator VO versi pendek untuk batch baharu kerana ia menggunakan format prompt lama. Simpan kelayakan dalam environment sahaja.

Enam repositori rujukan diklon berasingan pada mesin asal. URL, tujuan dan commit rujukan ada dalam [katalog tools](.agents/skills/electronics-educational-animation/references/tool-catalog.md).
