"""Generate a half adder with visible shared input fanout."""
from pathlib import Path
import schemdraw
import schemdraw.elements as elm
import schemdraw.logic as logic
from schemdraw.segments import SegmentBezier

root = Path(__file__).resolve().parents[1]
diagram = schemdraw.Drawing(canvas="svg", show=False)
diagram.config(color="#102840", bgcolor="#f5f8fd", fontsize=16, lw=2.4)
xor = diagram.add(logic.Xor().at((2, 1.5)))
and_gate = diagram.add(logic.And().at((2, -1.5)))

def wire(a, b):
    diagram.add(elm.Line().at(a).to(b))

for xy, text in [((-1, 1.75), "A"), ((-1, 1.25), "B")]:
    diagram.add(elm.Dot(open=True).at(xy).label(text, loc="left"))
wire((-1, 1.75), xor.in1)
wire((-1, 1.25), xor.in2)
wire((0, 1.75), (0, -1.25))
wire((0, -1.25), and_gate.in1)
wire((.85, 1.25), (.85, -1.12))
class WireBridge(elm.Element):
    def __init__(self):
        super().__init__()
        path = [(0, 0), (.23, -.04), (.23, -.22), (0, -.26)]
        self.segments.extend([SegmentBezier(path, color="#f5f8fd", lw=7),
                              SegmentBezier(path, color="#102840", lw=2.4)])
diagram.add(WireBridge().at((.85, -1.12)).theta(0).zorder(15))
wire((.85, -1.38), (.85, -1.75))
wire((.85, -1.75), and_gate.in2)
for junction in [(0, 1.75), (.85, 1.25)]:
    diagram.add(elm.Dot().at(junction))
for gate, y, text in [(xor, 1.5, "S (jumlah)"), (and_gate, -1.5, "C (carry)")]:
    diagram.add(elm.Line().at(gate.out).tox(5.15).label(text, loc="right"))
    diagram.add(elm.Dot(open=True).at((5.15, y)))
diagram.save(str(root/"tools"/"Schemdraw-Half-Adder.svg"))
