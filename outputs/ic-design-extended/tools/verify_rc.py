"""Verify ngspice delay against the RC model, using the measured log."""
import math
from pathlib import Path
import re

root = Path(__file__).parent
raw = (root / "ngspice.log").read_text()
for cap, name in [(10e-12, "delay10"), (20e-12, "delay20")]:
    result = float(re.search(rf"^{name}\s*=\s*(\S+)", raw, re.M)[1])
    expected = math.log(2) * 1000 * cap
    assert abs(result - expected) < 0.02e-9, (result, expected)
    print(f"{name}: {result * 1e9:.3f} ns, model {expected * 1e9:.3f} ns")
