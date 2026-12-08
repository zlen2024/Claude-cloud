# Ulang sampel 15 + 1

Pasang Icarus Verilog dan GTKWave. Pada Debian/Ubuntu kedua-dua pakej tersedia melalui apt. Pada macOS gunakan Homebrew. Pada Windows, gunakan binaan Icarus dan GTKWave untuk Windows atau WSL dengan aplikasi grafik tersedia. Dalam terminal, semak pwd dan ls. Folder ini mengandungi folder gagal, lulus dan checkpoints. Semak sambungan .v jika compiler kata “No such file”.

## Guna fail yang awak taip sendiri

Dalam folder projek awak yang mengandungi adder4_registered.v dan tb_adder4.v, kompil dua fail itu setiap kali disimpan.

~~~sh
iverilog -g2012 -s tb_adder4 -o sim adder4_registered.v tb_adder4.v
vvp sim
~~~

Langkah 1–4 di bawah ialah cara ulang contoh siap di dalam pakej. Laluan gagal/, lulus/ dan checkpoints/ merujuk salinan yang dibekalkan. Untuk menguji edit sendiri, kembali kepada arahan dua fail di atas.

## 1. Satu bacaan sebelum assertion

~~~sh
iverilog -g2012 -s tb_adder4 -o sim gagal/adder4_registered.v checkpoints/01-observed.v
vvp sim
~~~

Jangka OBSERVED t=16 ns A=0101 B=0011 Q=01000. Ini pemerhatian, belum perbandingan. Baca fail checkpoint dan cuba taip semula dalam fail kosong.

## 2. Perbandingan, kemudian dua kes

Buka checkpoints/02-compare.v. Tambah assertion pertama pada fail sendiri, jalankan, kemudian tambah dump dan stimulus kedua.

~~~sh
iverilog -g2012 -s tb_adder4 -o sim gagal/adder4_registered.v checkpoints/02-compare.v
vvp sim
cp banding.vcd gagal.vcd
~~~

Jangka PASS t=16 ns A=0101 B=0011 Q=01000 dan FAIL t=26 ns expected=10000 got=00000 A=1111 B=0001. VCD ditulis walaupun proses keluar dengan kod ralat.

## 3. Buka waveform sendiri

Taip gtkwave gagal.vcd. Dalam panel SST, pilih tb_adder4 dan masukkan clk, reset, a, b, q ke Signals dengan Append. Buka skop dut dan tambah sum4. Pilih Data Format → Binary pada signal berbilang bit. Guna Zoom Full, kemudian klik paksi pada 20 ns dan baca A, B, sum4 dan Q. Pindah kursor ke 25 ns, kemudian 26 ns. Jika skala dalam ps, 25000 ps sama dengan 25 ns. Jumlah sudah 0000 sebelum tepi menaik dan Q berubah kepada 00000 selepas tepi.

## 4. Baiki dan ulang

Dalam reka bentuk, tukar deklarasi jumlah sementara kepada 5 bit. Tambah {1'b0,a} dan {1'b0,b}; sambung jumlah kepada register. Q masih lima bit.

~~~sh
iverilog -g2012 -s tb_adder4 -o sim lulus/adder4_registered.v checkpoints/02-compare.v
vvp sim
cp banding.vcd lulus.vcd
~~~

Jangka PASS t=26 ns A=1111 B=0001 Q=10000. Buka lulus.vcd dan tambah sum5 daripada dut. Banding timestamp dengan fail gagal.

## 5. Semak reset dan semua input

Jalankan bash replay.sh. Harness lengkap dalam tb_adder4.v menegaskan reset pada 30 ns sewaktu Q menyimpan 10000 dan A+B tidak sifar. Q mesti masih 10000 pada 31 ns dan 00000 selepas tepi 35 ns. Replay menguji pemerhatian, gagal, lulus dan 256 pasangan. Bukti tersimpan di folder bukti. Latihan 3-bit ada dalam latihan/README.md.
