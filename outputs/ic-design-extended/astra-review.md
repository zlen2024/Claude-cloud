# Semakan bebas Astra

Astra menyemak matlamat penonton awam, skrip keempat-empat episod asal, storyboard bengkel, halaman PDF sumber dan pemetaan tool sebelum produksi sampel.

| Dimensi | Pelan pertama | Pelan disemak |
| --- | ---: | ---: |
| Kefahaman pemula | 9.3 | 9.6 |
| Ketepatan teknikal | 9.8 | 9.7 |
| Kedalaman amali | 9.5 | 9.8 |
| Tempo | 8.4 | 9.4 |
| Penggunaan tools | 9.2 | 9.5 |
| **Keseluruhan** | **9.2** | **9.6** |

Astra mengenal pasti slot lima minit untuk testbench sebagai masalah utama. Pelan 75 minit membahagikan kerja kepada deklarasi dan semakan folder, satu run yang boleh diperhatikan, kemudian assertion dan VCD. Contoh layout kini mengikuti Q[0] daripada JSON sintesis sebenar. Latihan 3-bit dibuat secara bebas di luar masa video. Semakan akhir meminta label OBSERVED sebelum assertion dan penerangan beza jeda #1 dalam testbench dengan delay RC yang diukur. Kedua-duanya diterapkan dalam storyboard.

Skor 9.6 terpakai kepada pelan. Ambang untuk sampel 15+1 dan semakan alat telah dicapai. Render empat episod menunggu ulasan pengguna terhadap sampel.

## Semakan dengan GPT-6.2 Astra, reasoning High

| Dimensi | Semakan High pertama | Semakan High selepas pembaikan |
| --- | ---: | ---: |
| Kefahaman pemula | 9.0 | 9.5 |
| Ketepatan teknikal | 9.5 | 9.8 |
| Kedalaman amali | 9.1 | 9.6 |
| Tempo | 8.4 | 9.1 |
| Penggunaan tools | 9.5 | 9.6 |
| **Keseluruhan** | **9.10** | **9.52** |

Semakan High mengesan bahawa reset awal dengan operand sifar boleh mengaburi pepijat. Ujian kini menegaskan reset pada 30 ns selepas Q menyimpan 10000, menyemak Q kekal pada 31 ns dan Q menjadi sifar selepas tepi 35 ns. Ujian ini lulus pada RTL dan netlist. Semakan turut menambah dua checkpoint pendek, pembacaan VCD dalam GTKWave, petunjuk tiga bit dan jejak pin daripada Yosys sebenar. Semakan susulan meminta arahan berasingan untuk fail yang ditaip sendiri dan penggunaan istilah fail konsisten, serta pengenalan eksplisit harness lengkap sebelum pelajar menulis dua loop. Perubahan itu dimasukkan.

Astra High menilai storyboard secara bebas. Tempo akhir kekal anggaran sehingga diuji oleh pelajar baharu. Skor bukan penilaian MP4.
