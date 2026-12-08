#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
mkdir -p bukti
iverilog_bin="${IVERILOG:-iverilog}"
vvp_bin="${VVP:-vvp}"
compile_lib=()
run_lib=()
if [[ -n "${IVL_LIB:-}" ]]; then
    compile_lib=(-B "$IVL_LIB")
    run_lib=(-M "$IVL_LIB")
fi
cd bukti
"$iverilog_bin" "${compile_lib[@]}" -g2012 -s tb_adder4 -o sim-gagal ../gagal/adder4_registered.v ../tb_adder4.v
"$iverilog_bin" "${compile_lib[@]}" -g2012 -s tb_adder4 -o sim-observed ../gagal/adder4_registered.v ../checkpoints/01-observed.v
"$vvp_bin" "${run_lib[@]}" sim-observed > observed.log 2>&1
if "$vvp_bin" "${run_lib[@]}" sim-gagal +GAGAL > gagal.log 2>&1; then
    echo 'Ujian overflow sepatutnya gagal' >&2
    exit 1
fi
grep -F 'FAIL t=26 ns expected=10000 got=00000' gagal.log
"$iverilog_bin" "${compile_lib[@]}" -g2012 -s tb_adder4 -o sim ../lulus/adder4_registered.v ../tb_adder4.v
"$vvp_bin" "${run_lib[@]}" sim > lulus.log 2>&1
grep -F 'PASS t=26 ns A=1111 B=0001 Q=10000' lulus.log
mv lulus.vcd demo-lulus.vcd
"$vvp_bin" "${run_lib[@]}" sim +SEMUA > semua.log 2>&1
mv lulus.vcd semua.vcd
mv demo-lulus.vcd lulus.vcd
grep -F 'PASS: 256 pasangan' semua.log
