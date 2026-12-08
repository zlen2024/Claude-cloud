# Semakan kendiri

| Masa | Peristiwa | Jangka Q |
| --- | --- | --- |
| 6 ns | Reset awal sudah disampel | 0000 |
| 11 ns | Input baharu 3+2 | 0000 |
| 16 ns | Selepas sampel pertama | 0101 |
| 21 ns | Input baharu 7+1 | 0101 |
| 26 ns | Selepas sampel kedua | 1000 |
| 31 ns | Reset ditegaskan, belum ada tepi naik | 1000 |
| 36 ns | Reset sudah disampel, walaupun operand bukan sifar | 0000 |

Lebarkan operand dengan satu sifar tambahan sebelum tambah. Simpan jumlah dalam wayar [3:0]. Ujian 64 pasangan dijangka lulus.
