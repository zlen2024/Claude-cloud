# IC Design dari Sifar

Fail video dan audio ialah hasil eksport setempat. Rujuk [handover](../../HANDOVER.md) untuk sambung daripada kod, skrip dan bahan makmal.

Siri empat video dalam Bahasa Melayu Malaysia untuk orang yang baru belajar reka bentuk cip. Contoh 5 + 3 bergerak daripada nombor binari ke get, register, RTL, pengujian dan gambaran aliran cip. Hasil amali ialah penjumlah berdaftar yang boleh disimulasikan serta didokumenkan sebagai projek pertama.

| Video | Kandungan |
| --- | --- |
| 01 · Dari bit ke penjumlah (`IC-Design-01.mp4`) · 5:32 | Bab 1–4: peta jalan, binari/heks, Boolean/get dan litar adder |
| 02 · Bagaimana cip mengingat (`IC-Design-02.mp4`) · 5:22 | Bab 5–7: latch, flip-flop, counter, register, FSM dan keratan rentas MOS |
| 03 · Dari transistor ke Verilog (`IC-Design-03.mp4`) · 6:39 | Bab 8–10: CMOS, kelewatan dan kuasa, RTL, clock dan testbench |
| 04 · Dari skematik ke projek cip (`IC-Design-04.mp4`) · 9:17 | Bab 11–13: DSCH, Microwind, verifikasi fizikal, lima kajian, amali dan kuiz |

Video mengandungi trek sari kata Melayu yang boleh dihidupkan. Fail SRT disertakan untuk pemain yang perlukan sari kata berasingan. Rujuk [panduan makmal](lab/README.md) apabila sampai episod 3, kemudian buat latihan gagal–baiki dalam episod 4. [Storyboard](storyboard.md) mendapat 9.6/10 daripada Astra selepas pelan awal 9.1/10 diperbaiki. [Rujukan](sources.md) menyenaraikan fail dan halaman asal.

- Video 1 · Bab 1 0:00 · Bab 2 1:03 · Bab 3 2:07 · Bab 4 3:16

- Video 2 · Bab 5 0:00 · Bab 6 1:58 · Bab 7 3:42

- Video 3 · Bab 8 0:00 · Bab 9 1:49 · Bab 10 2:57

- Video 4 · Bab 11 0:00 · Bab 12 2:06 · Bab 13 7:28

## Glosari ringkas

- **Bit** ialah nilai logik 0 atau 1. Empat bit boleh ditulis sebagai satu digit heks.
- **Get** membaca input dan mengeluarkan hasil fungsi logik, seperti AND, XOR atau NAND.
- **Carry** ialah bit yang dibawa ke lajur lebih tinggi semasa menambah.
- **Clock** memberi peristiwa masa untuk litar segerak. **Register** menyimpan sekumpulan bit.
- **MOSFET** ialah transistor yang mengawal saluran melalui medan elektrik daripada gate. **CMOS** menggabungkan transistor nMOS dan pMOS.
- **RTL** menerangkan nilai yang dipegang register dan logik yang menghitung nilai seterusnya.
- **Testbench** memberi rangsangan dan menyemak respons dalam simulasi. **Netlist** menyenaraikan blok dan sambungan.
- **DRC** memeriksa geometri terhadap peraturan teknologi. **LVS** membandingkan sambungan yang diekstrak daripada layout dengan rujukan.

## Edit dan bina semula

Skrip Melayu disimpan di `source/ep01.txt` hingga `source/ep04.txt`. Setiap blok mempunyai ID, nombor bab, pilihan visual, tajuk, nota pada skrin, label rujukan dan narasi. Animasi vektor boleh diedit dalam `source/visuals.mjs` dan keratan rentas dalam `source/mos.mjs`. Rakaman suara per babak berada di `voice/` dalam pakej sumber.

Jalankan dari folder projek video dengan Node.js, Python 3, Chromium dan FFmpeg tersedia.

~~~sh
npm ci --prefix source
node source/build-mos.mjs
python3 source/assemble.py
node source/render.mjs 01
node source/render.mjs 02
node source/render.mjs 03
node source/render.mjs 04
~~~

Tetapkan `CHROMIUM_PATH` jika binary Chromium berada di lokasi lain. Gunakan `node source/render.mjs 01 sample` untuk menghasilkan imej semakan tanpa membina video penuh. Skrip assemble menyesuaikan panjang visual kepada trek suara, menambah tiga saat pada kuiz terpilih dan menganggarkan sempadan cue sari kata daripada skrip serta jeda audio. Audio contoh dan kod sumber membolehkan bina semula tanpa panggilan API.

Jika mengubah skrip dan perlu menjana suara semula, alihkan hanya WAV bagi ID babak yang diubah. Tetapkan Gemini API key dalam environment dan jalankan `python3 source/voice.py --prefix 01` untuk episod pertama. Nada Bahasa Melayu Malaysia dan arahan sebutan ditetapkan dalam skrip suara.
