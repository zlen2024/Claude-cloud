# Makmal pertama · penjumlah dengan register

Matlamat amali ialah membina satu blok untuk reka bentuk cip dan membuktikan tingkah lakunya. Masukkan dua nombor tanpa tanda, setiap satu 4 bit. Pada tepi menaik clock, Q menyimpan hasil tambah 5 bit. Jika reset bernilai 1 di tepi itu, Q menjadi sifar. Antara tepi, Q kekal.

Pasang Icarus Verilog untuk sistem anda. Contohnya, pada Debian atau Ubuntu gunakan `sudo apt install iverilog`. GTKWave ialah pilihan untuk membaca gelombang (`sudo apt install gtkwave` pada Debian atau Ubuntu). Buka terminal dalam folder ini.

1. Sebelum menjalankan apa-apa, ramal dua kes. Tuliskan lima tambah tiga sebagai `01000` dan lima belas tambah satu sebagai `10000`. Perhatikan jenis carry yang diperlukan untuk kes kedua.
2. Jalankan reka bentuk dan testbench.

   ~~~sh
   iverilog -g2012 -o sim adder4_registered.v tb_adder4.v
   vvp sim
   ~~~

   Jangka `PASS: 256 pasangan`. Testbench juga memeriksa reset segerak dan memastikan Q kekal apabila operand diubah sebelum tepi menaik. Simpan salinan `gelombang.vcd` daripada larian lulus jika mahu membandingkan versi.

3. Untuk membaca waveform, jalankan `gtkwave gelombang.vcd`. Dalam `tb_adder4`, tambah `clk`, `reset`, `a`, `b` dan `q` ke paparan. Dekatkan pada tepi menaik selepas reset. Cari A=15, B=1. Semak Q berubah daripada sifar kepada 16. Nama unit masa testbench ialah nanosaat (ns), manakala resolusi VCD ialah pikosaat (ps).
4. Sengaja pilih laluan rosak dalam reka bentuk. Signal `narrow_sum` berlebar 4 bit, jadi carry sudah hilang sebelum diisi dengan sifar di kiri.

   ~~~sh
   iverilog -g2012 -Ptb_adder4.DEMO_TRUNCATE=1 -o sim_gagal adder4_registered.v tb_adder4.v
   vvp sim_gagal
   ~~~

   Jangka `A=15 B=1 expected=16 got=0`. Cari baris yang memanjangkan operand **sebelum** penambahan. Gunakan `full_sum` untuk pulihkan hasil 5 bit. Jalankan semula langkah 2.
5. Ubah saiz dengan parameter `WIDTH`. Ramal `7 + 1` sebelum menjalankan ujian.

   ~~~sh
   iverilog -g2012 -Ptb_adder4.WIDTH=3 -o sim_3bit adder4_registered.v tb_adder4.v
   vvp sim_3bit
   ~~~

   Jangka `PASS: 64 pasangan` dan hasil `1000` untuk `7 + 1`. Sebagai latihan bebas, tambah pin enable. Tulis dahulu apa yang patut Q buat apabila enable kosong. Tambah ujian yang membuktikan andaian itu.

Simpan spesifikasi, RTL, testbench, log, waveform beranotasi dan catatan masalah carry untuk portfolio mini. Seterusnya, bina ALU kecil dengan operasi ADD dan XOR. Dalam projek fizikal, pilih teknologi dan pustaka sel, sintesis reka bentuk, lakukan place and route, dan semak timing, DRC serta LVS. Makmal yang disertakan menguji fungsi dan timing logik RTL menggunakan simulator. Visual layout siri ini menerangkan langkah fizikal secara ilustrasi.

## Langkah selepas RTL · cuba sintesis

Yosys menjana netlist generik `adder4_netlist.v` daripada RTL 4-bit lalai. Ia mengandungi 25 sel logik, termasuk lima flip-flop segerak. Netlist dan log sintesis disertakan dan netlist itu telah diuji dengan testbench yang sama. Jika anda memasang Yosys, jana semula dan uji dengan arahan berikut.

~~~sh
yosys -p 'read_verilog adder4_registered.v; synth -noabc -top adder4_registered; check -assert; stat; write_verilog -noattr adder4_netlist.v'
iverilog -g2012 -DPOST_SYNTH -o sim_netlist adder4_netlist.v tb_adder4.v
vvp sim_netlist
~~~

Jangka `PASS: 256 pasangan`. `-noabc` mengekalkan sel generik untuk contoh ini. Laluan fabrikasi memerlukan pemetaan kepada pustaka sel proses sebenar dan semakan fizikal untuk proses tersebut.
