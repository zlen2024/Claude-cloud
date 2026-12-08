"""Render Manimtronics' RC schematic and plot ngspice transient data."""
from pathlib import Path
import re
import numpy as np
from manim import *
from manimtronics import Resistor, Capacitor, VoltageSource, Ground, wire

ROOT=Path(__file__).resolve().parents[1]
TEAL="#74EAC2"
BLUE="#81D8F0"
AMBER="#FFD183"
MUTED="#BACFDD"

def label(msg, size=24, color=WHITE):
    return Text(msg, font="DejaVu Sans", font_size=size,color=color)

class RCPreview(Scene):
    def construct(self):
        self.camera.background_color="#081321"
        title=label("Kapasitans beban melambatkan peralihan",46)
        title.to_edge(UP,buff=.40)
        subtitle=label("Manimtronics · Skematik RC   |   ngspice · Data transient",26,BLUE).next_to(title,DOWN,buff=.25)
        self.add(title,subtitle)
        vs=VoltageSource().shift(LEFT*5.65)
        resistor=Resistor().move_to([-4.25,1.45,0])
        cap=Capacitor().rotate(PI/2).move_to([-2.8,0,0])
        ground=Ground().move_to([-4.25,-1.92,0])
        tl=np.array([-5.65,1.45,0])
        tr=np.array([-2.8,1.45,0])
        br=np.array([-2.8,-1.34,0])
        bl=np.array([-5.65,-1.34,0])
        mid=np.array([-4.25,-1.34,0])
        circuit=VGroup(vs,resistor,cap,ground,
           wire(vs.get_terminal("positive"),tl,resistor.get_terminal("start")),
           wire(resistor.get_terminal("end"),tr,cap.get_terminal("positive")),
           wire(cap.get_terminal("negative"),br,bl,vs.get_terminal("negative")),
           wire(mid,ground.get_terminal("terminal")),
           Dot(tr,radius=.04,color=AMBER),
           label("1 kΩ",22,MUTED).move_to([-4.25,1.85,0]),
           label("0→1 V",18,BLUE).move_to([-5.65,-.99,0]),
           label("C",25,AMBER).move_to([-2.5,0,0]),
           label("Vout",19,AMBER).move_to([-2.8,1.80,0]))
        axes=Axes(x_range=[0,70,10],y_range=[0,1,0.25],x_length=7.4,y_length=3.4,
                  axis_config={"include_tip":False,"color":MUTED},
                  x_axis_config={"include_numbers":True,"font_size":20},
                  y_axis_config={"include_numbers":True,"font_size":20}).move_to([2.52,-.08,0])
        xlab=label("Masa (ns)",20,MUTED).next_to(axes.x_axis,DOWN,buff=.32)
        ylab=label("V",20,MUTED).next_to(axes.y_axis,UP,buff=.17)
        data=np.loadtxt(ROOT/"tools"/"rc-data.txt",skiprows=1)
        keep=data[data[:,0]<=70e-9]
        actual=[axes.plot_line_graph(keep[:,0]*1e9,keep[:,i],line_color=color,stroke_width=4,add_vertex_dots=False)
                for i,color in [(1,BLUE),(2,TEAL),(3,AMBER)]]
        middle=DashedLine(axes.c2p(0,.5),axes.c2p(70,.5),color=MUTED,stroke_width=1.2)
        raw=(ROOT/"tools"/"ngspice.log").read_text()
        measurements=[float(re.search(rf"^{k}\s*=\s*(\S+)",raw,re.M)[1])*1e9 for k in ("delay10","delay20")]
        leg=VGroup(label("Input",21,BLUE),label(f"10 pF · {measurements[0]:.2f} ns",21,TEAL),
                   label(f"20 pF · {measurements[1]:.2f} ns",21,AMBER)).arrange(RIGHT,buff=.35).move_to([2.49,-2.74,0])
        footer=label("M3 PDF hlm 4 · M4 PDF hlm 8–9  |  Model RC pengajaran; ukuran dari 50% ke 50%",19,MUTED).to_edge(DOWN,buff=.35)
        self.add(axes,xlab,ylab,footer)
        self.play(FadeIn(circuit),run_time=1)
        self.play(Create(actual[0]),run_time=1)
        self.play(Create(actual[1]),Create(actual[2]),run_time=2.5)
        self.play(Create(middle),FadeIn(leg),run_time=1)
        points=VGroup(*[Dot(axes.c2p(x,.5),radius=.065,color=c)
                       for x,c in [(5.01,BLUE),(5.01+measurements[0],TEAL),(5.01+measurements[1],AMBER)]])
        self.play(FadeIn(points),run_time=.5)
        self.wait(5,frozen_frame=True)
