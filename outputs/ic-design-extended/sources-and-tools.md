# Sumber dan peranan alat

Halaman PDF dikira daripada muka pertama. Rujukan contoh latihan baharu dibezakan daripada angka atau model laporan.

| Label | Fail asal | Konsep yang disemak |
| --- | --- | --- |
| M2 | [Module 2 Digital Logic Fundamentals](<../../Module 2 Digital Logic Fundamentals.pdf>) | 5–7 nombor dan aritmetik; 8–11 Boolean, get dan jadual; 12–13 latch/DFF; 15–16 litar berjujukan dan register |
| M3 | [Module 3 Digital Logic Design](<../../Module 3 Digital Logic Design.pdf>) | 4 delay NOR dan beban parasitik; 6 tugasan penjumlah penuh |
| M4 | [Module 4 MOS Transistor and CMOS Fundamentals](<../../Module 4 MOS Transistor and CMOS fundamentals.pdf>) | 4–6 MOS dan inverter; 8–9 simulasi, kapasitans dan pandangan layout |
| M5 Day 1 | [Module 5 Day 1](<../../Module 5 Day 1.pdf>) | 4–7 HDL, RTL, struktur dan get; 8 penjumlah penuh |
| M5 Seq | [Module 5 Sequential Verilog](<../../Module 5 Sequential Verilog.pdf>) | 5–7 keadaan, always dan nonblocking; 8–10 latch/DFF. Reset PDF hlm 10 asynchronous, projek ini synchronous. 14 gelung |
| Intro | [Introduction to Verilog](../../IntrotoVerilog.pdf) | 7 operator tambah, 10 literal, 11 modul, 13–14 continuous/procedural, 30–31 stimulus/testbench |
| Manual | [Microwind & DSCH User’s Manual V2.7](<../../Microwind & Dsch User's Manual V2.7.pdf>) | 13–17, 29 MOS; 33–41 inverter; 56–62 half/full adder, skematik dan layout; 170–172 peraturan geometri |
| LVS | [KLayout LVS](https://www.klayout.de/doc/manual/lvs_overview.html) | Ekstraksi netlist dan bandingan sambungan. Peraturan dalam manual Microwind menyokong DRC. |

| Tool | Peranan dan ujian penerimaan |
| --- | --- |
| Manim CE | Animasi jadual, carry, waveform yang berpunca dari data dan highlight kod; render scene yang ada teks, panah dan nilai berubah. |
| Manimtronics | Animasi litar RC; uji versi Manim, Resistor, Capacitor, VoltageSource, Ground dan wire. Plot daripada ngspice. |
| Schemdraw | Eksport SVG half adder dan simbol import ke Manim. Semak simpang dan kes 11. |
| Manim Circuit / manim-eng | Nilai keserasian dan simbol daripada dokumentasi. Utamakan laluan Schemdraw yang sudah bersatu jika plugin hanya menduplikasi simbol. |
| ngspice | Analisis transient berdasarkan netlist RC. Simpan wrdata dan measure, uji dua ukuran 50% terhadap ln(2)RC. |
| CircuitJS | Pilihan belajar secara interaktif. Uji import, toggle dan hasil sebelum memutuskan. Aktiviti wajib boleh dibuat di luar talian. |
| Icarus dan VCD | Kompil dan lari RTL yang sama dengan stimulus gagal dan lulus. Manim baca VCD. |
| Yosys dan Three.js | Sintesis sel generik, keratan rentas MOS 3D ilustrasi. |
| DEVSIM / ParaView | Untuk TCAD dan data kuantitatif, contohnya profil pembawa. Tiada mesh, model proses atau soalan kuantitatif untuk keratan konsep ini. |
| Gemini TTS / FFmpeg | Narasi Melayu Malaysia per segmen, MP4 audio + sari kata dan SRT. Gunakan panjang klip audio sebenar untuk timeline. |

## Keserasian dan bukti sampel

| Alat | Versi atau bukti | Keputusan |
| --- | --- | --- |
| Manim CE | 0.20.1 dengan Python 3.12 | Render waveform VCD dan carry untuk sampel debug. Figure menggunakan tajuk, label bit dan kod berkontras. |
| Manimtronics | 0.1.0, commit 0fc983f963473d0aec784e7a3e67ec5f999ad1d3 | Serasi dengan Manim 0.20.1 dalam render RC. MathTex untuk tanda sumber menggunakan LaTeX dan dvisvgm 3.4.4. Klip RC (`tools/Manimtronics-ngspice.mp4`) |
| Schemdraw | 0.23 | Eksport SVG get XOR/AND dengan A/B dikongsi, titik simpang dan lintasan tanpa sambungan. [Half adder](tools/Schemdraw-Half-Adder.svg) |
| ngspice | 44.2 | Model R=1 kΩ, C=10/20 pF menghasilkan 6.931/13.863 ns antara lintasan 50%, dalam 0.02 ns daripada ln(2)RC. [Netlist RC](tools/rc.cir) · [Data](tools/rc-data.txt) · [Log](tools/ngspice.log) |
| Icarus Verilog | 12.0 | Dua checkpoint diuji: run OBSERVED tanpa flag, kemudian run assertion. RTL lulus 256 kes dan reset tengah run. Ujian yang sama menolak versi reset async pada 31 ns dan versi tanpa reset pada 36 ns. [Makmal](sample/lab/README.md) |
| Yosys via YoWASP | 0.71.188 · sintesis -noabc | Q[0] ialah bit ID 12, D ialah 17, clock ialah 2, reset ialah 3. Simulasi netlist yang sama lulus reset dan 256 pasangan. Geometri layout belum dijana. [JSON](tools/adder4_netlist.json) · [Log uji netlist](tools/netlist-replay.log) |
| Three.js + Chromium | WebGL headless, dua keadaan | 8 s dengan label gate, oksida, source/drain, substrat. Model konsep, tanpa skala. Klip nMOS (`tools/ThreeJS-MOS-Berlabel.mp4`) |
| CircuitJS | Binaan luar talian CircuitJS1, commit 752fdcf79a2d0bd1686268a8207e472fb74cba70 ([sumber](https://github.com/binary-person/falstad-simulator-offline-html5)) | Import contoh Half Adder dalam Chromium headless. Klik dua input kepada 11 dan lihat AND=1, XOR=0. Sesuai sebagai aktiviti pilihan. URL Falstad awam tidak dapat dibuka dari environment ini. [Semakan 00](tools/CircuitJS-Half-Adder-00.png) · [Semakan 11](tools/CircuitJS-Half-Adder-11.png) |
| Manim Circuit dan manim-eng | Semak README Manim Circuit dan pyproject manim-eng | Manim Circuit ialah alternatif simbol ManimCE, tidak diuji kerana Schemdraw memenuhi kerja simbol ini. manim-eng menetapkan Manim 0.19 hingga bawah 0.20, bercanggah dengan Manimtronics yang minta 0.20 ke atas. Kekalkan satu stack yang telah dirender. |
| DEVSIM dan ParaView | Dokumentasi DEVSIM dan skop visualisasi ParaView | Keputusan reka bentuk konsep: keratan hanya tunjuk struktur dan lokasi saluran, tiada dakwaan ketumpatan pembawa atau model proses. Tiada eksperimen TCAD yang diperlukan dalam pelan. |
