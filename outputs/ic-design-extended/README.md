# IC Design dari Sifar · bengkel 75 minit

Fail video dan audio ialah hasil eksport setempat. Rujuk [handover](../../HANDOVER.md) untuk sambung daripada kod, skrip dan bahan makmal.

Pelan empat episod sepanjang 16, 16, 27 dan 16 minit. Laluan ini memberi lebih masa untuk menaip Verilog dan testbench, menjejak waveform, membaiki ralat dan mengikuti blok yang sama ke netlist.

- [Storyboard yang disemak](storyboard.md) dan [halaman PDF serta padanan alat](sources-and-tools.md)
- [Ulasan Astra](astra-review.md), termasuk dua penilaian bebas Astra dengan reasoning High, 9.10 dan 9.52 daripada 10
- Sampel debug 15 + 1 (`sample/Sampel-Debug-15-plus-1.mp4`) dengan narasi Melayu Malaysia dan [SRT](sample/Sampel-Debug-15-plus-1.srt)
- [Makmal berperingkat](sample/lab/README.md) dan [latihan bebas tiga bit](sample/lab/latihan/README.md)
- [Skematik half adder](tools/Schemdraw-Half-Adder.svg), Manimtronics + ngspice (`tools/Manimtronics-ngspice.mp4`), keratan MOS Three.js (`tools/ThreeJS-MOS-Berlabel.mp4`) dan [ujian CircuitJS 11](tools/CircuitJS-Half-Adder-11.png)

Skrip dan narasi boleh diedit di source/. Bukti Icarus dan waveform disimpan di sample/lab/bukti/. Projek ini menghasilkan sampel dan bukti sebelum semakan pengguna. Empat episod penuh disediakan pada tahap storyboard.


## Semakan suara sampel

Rakaman sampel ditranskripsi secara setempat dan dibanding dengan skrip. Arahan TTS yang terbaca dan satu ayat penutup yang tidak jelas dipotong daripada rakaman asal. Video dan SRT dibina semula mengikut audio yang disemak.

- source/check_voice.py menggunakan Faster Whisper setempat dan FFmpeg. Ia memerlukan model multibahasa yang sudah tersedia dan tidak menghantar audio ke API.
- source/voice-review.json menyimpan julat yang disemak serta cap jari bagi setiap WAV dan teks. source/timeline.py meminta semakan baharu jika rakaman atau skrip berubah.
- source/voice.py menyemak ID secara percuma secara lalai. Panggilan sebenar mesti diminta dengan --generate dan --max-calls mengawal bilangan permintaan, lalai satu. Teks narasi sahaja dihantar untuk dibaca; tiada cubaan automatik atau pertukaran model.
- Selepas semakan audio, bash source/render-sample.sh membina sampel daripada WAV sedia ada. Langkah render tidak memanggil Gemini.
