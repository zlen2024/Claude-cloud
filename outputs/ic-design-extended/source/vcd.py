"""Read the Icarus VCD changes used in the debug sample."""
from pathlib import Path

def traces(path: Path):
    scope = []
    aliases = {}
    signals = {}
    values = {}
    time = 0
    for line in path.read_text().splitlines():
        if line.startswith("$scope "):
            scope.append(line.split()[2])
        elif line.startswith("$upscope"):
            scope.pop()
        elif line.startswith("$var "):
            _, _, width, key, name, *_ = line.split()
            full = ".".join((*scope,name))
            aliases.setdefault(key,[]).append((full,int(width)))
            values[full] = []
        elif line.startswith("#"):
            time = int(line[1:])/1000   # Icarus VCD timescale: 1ps
        elif line and (line[0] in "b01xz"):
            if line[0] == "b":
                val, key = line[1:].split()
            else:
                val,key = line[0],line[1:]
            for full,width in aliases.get(key, []):
                values[full].append((time,val.rjust(width,val[0] if val[0] in "xz" else "0")))
    return values

def at(changes, t):
    return next((value for time,value in reversed(changes) if time <= t), "x")
