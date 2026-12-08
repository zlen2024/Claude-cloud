"""Malay tutorial scene. Digital waves are decoded from the recorded Icarus VCDs."""
import json
import sys
from pathlib import Path

from manim import *
sys.path.insert(0, str(Path(__file__).resolve().parent))
from vcd import at, traces

ROOT = Path(__file__).resolve().parents[1]
LAB = ROOT / "sample" / "lab"
C = {"bg":"#081321", "panel":"#112035", "line":"#314960", "white":"#F2F6FC",
     "dim":"#B5CADA", "cyan":"#74DAEE", "mint":"#6BE6BC", "amber":"#FFD782", "red":"#FF8CA0"}

def txt(s, n=30, color="white", mono=False, bold=False):
    return Text(str(s), font="DejaVu Sans Mono" if mono else "DejaVu Sans",
                weight=BOLD if bold else NORMAL, font_size=n, color=C[color])

def position(obj, x, y, left=False, maxwidth=None):
    if maxwidth and obj.width > maxwidth: obj.scale_to_fit_width(maxwidth)
    obj.move_to([x,y,0], aligned_edge=LEFT if left else ORIGIN)
    return obj

def card(x, y, width, height):
    return RoundedRectangle(width=width,height=height,corner_radius=.15,
                           fill_color=C["panel"],fill_opacity=1,stroke_color=C["line"],stroke_width=1.4).move_to([x,y,0])

def l(x1,y1,x2,y2,c="line",w=2):
    return Line([x1,y1,0],[x2,y2,0],color=C[c],stroke_width=w)

def lines(rows,x,y,n=27,gap=.53):
    return VGroup(*[position(txt(text,n,col,mono=True),x,y-i*gap,left=True,maxwidth=12.0) for i,(text,col) in enumerate(rows)])

def tag(text,x,y,c="cyan"):
    return position(txt(text,23,c,bold=True),x,y,left=True,maxwidth=12.5)

def quote(s,y,c="dim"):
    return position(txt(s,27,c),-6.3,y,left=True,maxwidth=12.5)

def logline(name,needle):
    return next(x for x in (LAB/"bukti"/(name+".log")).read_text().splitlines() if needle in x)

def steps(values):
    group=VGroup()
    gap=.33
    width=(12.3-gap*(len(values)-1))/len(values)
    for i,(value,note,color) in enumerate(values):
        x=-6.13+width/2+i*(width+gap)
        group.add(card(x,.3,width,2.05),
            position(txt(value,42,color,bold=True),x,.58,maxwidth=width-.30),
            position(txt(note,24,"dim"),x,-.25,maxwidth=width-.32))
    return group

def wrap_source(path, lo, hi):
    text=path.read_text().splitlines()
    return [(f"{i:02d}  {text[i-1]}", "white") for i in range(lo,hi+1)]

def wave(run,cursor):
    raw=traces(LAB/"bukti"/(run+".vcd"))
    p="tb_adder4."
    is_good=run=="lulus"
    bus="sum5" if is_good else "sum4"
    rows=[("CLK",p+"clk",True,"amber"),("reset",p+"reset",True,"dim"),("A",p+"a",False,"cyan"),
          ("B",p+"b",False,"cyan"),(bus,p+"dut."+bus,False,"mint" if is_good else "red"),("Q (5 bit)",p+"q",False,"mint")]
    x0,x1=-4.50,6.20
    x=lambda time:x0+(time-7)*(x1-x0)/20
    g=VGroup(card(.01,-.23,12.9,4.66))
    for time in [10,15,20,25,26]:
        g.add(l(x(time),1.66,x(time),-2.10,"line",1))
        if time!=26: g.add(position(txt(str(time),17,"dim",mono=True),x(time),-2.28))
    g.add(position(txt("Masa (ns)",18,"dim"),-6.25,-2.28,left=True))
    for index,(name,key,single,color) in enumerate(rows):
        y=1.40-index*.625
        g.add(position(txt(name,22,color,bold=True),-6.24,y,left=True))
        changes=raw[key]
        times=[7]+[t for t,_ in changes if 7<t<=26]+[27]
        for j,(a,b) in enumerate(zip(times,times[1:])):
            va=at(changes,a)
            if single:
                ypos=y+(.15 if va=="1" else -.15)
                g.add(l(x(a),ypos,x(b),ypos,color,2.7))
                if j>0:
                    last=at(changes,times[j-1])
                    prev=y+(.15 if last=="1" else -.15)
                    if last!=va:g.add(l(x(a),prev,x(a),ypos,color,2.7))
            else:
                xa,xb=x(a),x(b)
                if xb-xa<.06:continue
                slant=min(.09,(xb-xa)/4)
                points=[[xa,y,0],[xa+slant,y+.16,0],[xb-slant,y+.16,0],[xb,y,0],
                        [xb-slant,y-.16,0],[xa+slant,y-.16,0]]
                g.add(Polygon(*points,stroke_color=C[color],stroke_width=1.6))
                if xb-xa>.8:g.add(position(txt(va,18,color,mono=True,bold=True),(xa+xb)/2,y))
    pointer=VGroup(l(x(cursor),1.83,x(cursor),-2.06,"cyan",3),
                  position(txt(f"{cursor} ns",20,"cyan",mono=True,bold=True),x(cursor),1.93))
    return g,pointer

def wave_compare():
    raw_fail=traces(LAB/"bukti"/"gagal.vcd")
    raw_pass=traces(LAB/"bukti"/"lulus.vcd")
    boards=VGroup()
    for i,(name,raw,bus,color) in enumerate([("GAGAL",raw_fail,"sum4","red"),("LULUS",raw_pass,"sum5","mint")]):
        x=-3.17+i*6.34
        g=VGroup(card(x,-.10,6.06,3.91),position(txt(name,31,color,bold=True),x,1.45),
         position(txt("↓ 20 ns   →   ↑ 25 ns   →   semak 26 ns",21,"dim"),x,.92,maxwidth=5.71))
        for j,(label,key,t) in enumerate([("Jumlah @20","tb_adder4.dut."+bus,20),("Q sebelum ↑","tb_adder4.q",24),("Q selepas ↑","tb_adder4.q",26)]):
            g.add(position(txt(label,22,"white"),x-2.67,.27-j*.75,left=True),
                  position(txt(at(raw[key],t),30,color,mono=True,bold=True),x+1.67,.27-j*.75))
        boards.add(g)
    return boards

def carry_grid():
    base=VGroup(card(0,-.23,12.8,4.51))
    for j,(name,col) in enumerate([("A","cyan"),("B","cyan"),("Jumlah","mint")]):
        base.add(position(txt(name,29,col,bold=True),-5.9,.73-j*.92,left=True))
    xs=[-2.77,-.72,1.33,3.38]
    for i,x in enumerate(xs):
        base.add(position(txt(f"Bit {3-i}",22,"dim"),x,1.49),
                 position(txt("1",35,"cyan",mono=True),x,.73),
                 position(txt("0001"[i],35,"cyan",mono=True),x,-.19))
    parts=[]
    for j,i in enumerate(range(3,-1,-1)):
        x=xs[i]
        end=-4.62 if i==0 else xs[i-1]
        arrow=Arrow([x-.31,-.76,0],[end+.30,-.76,0],buff=0,color=C["amber"],stroke_width=4,max_tip_length_to_length_ratio=.14)
        parts.append(VGroup(position(txt("0",38,"mint",mono=True,bold=True),x,-1.11),
                            arrow,position(txt("1",26,"amber",mono=True),(x+end)/2,-.50)))
    final=VGroup(position(txt("1",38,"amber",mono=True,bold=True),-4.62,-1.11),
                 position(txt("carry akhir",21,"amber"),-4.62,-1.72))
    return base,parts,final

class DebugSample(Scene):
    def frame(self,mark):
        self.camera.background_color=C["bg"]
        ident=mark["id"]
        self.add(tag("IC DESIGN DARI SIFAR   /   BENGKEL VERILOG",-6.42,3.63),
                 position(txt(f"BABAK {int(ident[1:]):02d} / 10",19,"dim",mono=True),5.43,3.63),
                 position(txt(mark["title"],45,"white",bold=True),-6.42,2.97,left=True,maxwidth=12.78),
                 position(txt(mark["subtitle"],24,"dim"),-6.40,2.38,left=True,maxwidth=12.76),
                 l(-6.43,2.12,6.43,2.12))
        footer="M2 PDF hlm 7  •  M5 Day 1 hlm 8  •  Introduction to Verilog hlm 30–31"
        self.add(position(txt(footer,17,"dim"),-6.4,-3.59,left=True,maxwidth=12.8))
        self.add(l(-6.41,-3.78,6.41,-3.78,"line",2),
                 l(-6.41,-3.78,-6.41+12.82*int(ident[1:])/10,-3.78,"mint",4))

    def construct(self):
        marks=json.loads((ROOT/"sample"/"timeline.json").read_text())
        for mark in marks:
            self.clear()
            self.frame(mark)
            # Keep the model or code visible during the spoken explanation.
            scene=getattr(self,"scene_"+mark["id"])
            scene(mark)

    def scene_S01(self,m):
        self.add(steps([("A, B","input 4 bit","cyan"),("Tambah","jumlah yang dikira","amber"),("Q","register 5 bit","mint")]))
        self.add(quote("Ujian 1: 5 + 3 = 8       Ujian 2: 15 + 1 = 16",-1.60))
        self.wait(m["seconds"],frozen_frame=True)

    def scene_S02(self,m):
        self.add(card(0,-.05,12.85,4.17))
        rows=[("$ pwd","cyan"),("…/sample/lab","dim"),("$ ls","cyan"),
              ("bukti/  gagal/  lulus/  replay.sh  tb_adder4.v","dim"),
              ("$ iverilog -g2012 -s tb_adder4 -o sim \\","cyan"),
              ("    gagal/adder4_registered.v checkpoints/01-observed.v","cyan"),
              ("$ vvp sim","cyan")]
        self.add(lines(rows,-6.05,1.55,n=25,gap=.51))
        self.add(quote("Jika fail tak dijumpai, periksa folder dan sambungan .v.",-2.70))
        self.wait(m["seconds"],frozen_frame=True)

    def scene_S03(self,m):
        observed=logline("observed","OBSERVED")
        checked=logline("gagal","PASS t=16")
        board=card(0,.18,12.5,3.48)
        self.add(board,tag("RUN PERTAMA · PAPAR NILAI",-5.89,1.46),lines([(observed,"white")],-5.89,.78,25))
        self.wait(round(m["seconds"]*.49*24)/24,frozen_frame=True)
        remaining=m["seconds"]-round(m["seconds"]*.49*24)/24
        self.add(tag("RUN KEDUA · ADA PERBANDINGAN",-5.89,-.10,"mint"),lines([(checked,"mint")],-5.89,-.83,25))
        self.wait(remaining,frozen_frame=True)

    def scene_S04(self,m):
        failure=logline("gagal","FAIL t=26")
        payload=failure.split("FAIL t=26 ns ",1)[1]
        self.add(card(0,.43,12.8,2.34),tag("ICARUS · BARIS GAGAL",-5.96,1.14,"red"),
                 lines([("FAIL t=26 ns","red"),(payload,"white")],-5.96,.51,30,.63))
        self.add(quote("Soalan: clock terlepas, atau data yang masuk dah salah?",-1.33,"amber"),
                 quote("Jeda sekejap. Pilih satu punca sebelum lihat waveform.",-2.00))
        self.wait(m["seconds"],frozen_frame=True)

    def scene_S05(self,m):
        board,pointer=wave("gagal",20)
        self.add(board,pointer,quote("↓ 20 ns: A dan B dah berubah. Q masih memegang 01000.",-2.68,"amber"))
        self.add(quote("GTKWAVE: buka VCD → tambah CLK / A / B / sum4 / Q → Binary",-3.12))
        self.wait(m["seconds"],frozen_frame=True)

    def scene_S06(self,m):
        board,pointer=wave("gagal",25)
        _,check=wave("gagal",26)
        self.add(board,pointer,quote("↑ 25 ns: Q mengambil data. Semakan dibuat pada 26 ns.",-2.87,"amber"))
        hold=round(m["seconds"]*.67*24)/24
        self.wait(hold,frozen_frame=True)
        self.play(ReplacementTransform(pointer,check),run_time=.5)
        self.wait(m["seconds"]-hold-.5,frozen_frame=True)

    def scene_S07(self,m):
        board,parts,final=carry_grid()
        self.add(board,quote("Empat bit bawah: 0000. Nilai lengkap: 10000.",-2.89,"amber"))
        hold=round((m["seconds"]-4)/5*24)/24
        for part in parts:
            self.wait(hold,frozen_frame=True)
            self.play(FadeIn(part),run_time=.5)
        self.play(FadeIn(final),run_time=.5)
        self.wait(m["seconds"]-4*hold-2.5,frozen_frame=True)

    def scene_S08(self,m):
        fail=wrap_source(LAB/"gagal"/"adder4_registered.v",6,7)
        good=wrap_source(LAB/"lulus"/"adder4_registered.v",6,7)
        self.add(card(0,-.18,12.8,4.37),tag("SEBELUM · 4 BIT MEMBUANG CARRY",-6.0,1.59,"red"),
                 lines([(a,"red") for a,_ in fail],-6.0,.95,27))
        hold=round(m["seconds"]*.35*24)/24
        self.wait(hold,frozen_frame=True)
        self.add(tag("SELEPAS · LEBARKAN OPERAND SEBELUM TAMBAH",-6.0,-.35,"mint"),
                 lines([(a,"mint") for a,_ in good],-6.0,-.95,27))
        self.wait(m["seconds"]-hold,frozen_frame=True)

    def scene_S09(self,m):
        self.add(card(0,.25,12.77,3.06),lines([
          ("$ iverilog -g2012 -s tb_adder4 -o sim \\","cyan"),
          ("    lulus/adder4_registered.v checkpoints/02-compare.v","cyan"),
          ("$ vvp sim","cyan"),
          (logline("lulus","PASS t=16"),"mint"),(logline("lulus","PASS t=26"),"mint")],-6.0,1.40,25,.54))
        hold=round(m["seconds"]*.54*24)/24
        self.wait(hold,frozen_frame=True)
        for part in list(self.mobjects)[8:]: self.remove(part)
        self.add(wave_compare(),quote("Bandingkan run berasingan pada tepi yang sama.",-2.68))
        self.wait(m["seconds"]-hold,frozen_frame=True)

    def scene_S10(self,m):
        self.add(steps([("15 + 1","gagal sebelum pembaikan","red"),("10000","lulus selepas pembaikan","mint"),
                        ("256","pasangan diperiksa","cyan")]),
                 quote("Latihan sendiri: A dan B 3 bit. Ramal 7 + 1.",-1.43,"amber"),
                 quote("Tulis semula RTL dan testbench dari dua fail kosong.",-2.07))
        self.wait(m["seconds"],frozen_frame=True)
