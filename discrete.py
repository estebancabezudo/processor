"""Architecture and design
Cross validated native cores with independent physical technology choices.
Characterize a loaded inverter chain per family and depth in ngspice. Keep
these timing proxies separate from functional qualification and physical clocks.
"""
import math
from pathlib import Path
import re
import subprocess

from hardware import tool


def families(config):
    selected = config["technologies"]
    if not selected or len(selected) != len(set(selected)) or set(selected) - {"mosfet", "bipolar"}:
        raise ValueError("Select distinct technologies from mosfet and bipolar")
    for key in ("supply_v", "pullup_ohm", "load_pf", "rom_access_ns", "ram_access_ns"):
        value = config[key]
        if type(value) not in (float, int) or not math.isfinite(value) or value <= 0:
            raise ValueError(f"{key} must be finite and positive")
    return selected


def characterize(family, depth, config, folder, simulator):
    v = config["supply_v"]
    # Low and high plateaus are sampled after each edge to reject non-switching chains.
    lines = ["Loaded discrete inverter chain", f"Vdd vdd 0 {v}",
             f"Vin input 0 pulse(0 {v} 2u 1n 1n 20u 50u)", ".temp 25"]
    if family == "mosfet":
        lines.append(".model device nmos(level=1 vto=1.5 kp=0.02 lambda=0.02)")
    else:
        lines.append(".model device npn(is=1e-14 bf=100 vaf=100 tf=0.35n tr=20n cje=8p cjc=4p)")
    previous = "input"
    for i in range(1, depth+1):
        output = f"n{i}"
        lines.extend([f"Rp{i} vdd {output} {config['pullup_ohm']}", f"Cl{i} {output} 0 {config['load_pf']}p"])
        if family == "mosfet":
            lines.extend([f"M{i} {output} {previous} 0 0 device w=10u l=10u",
                          f"Cgs{i} {previous} 0 15p", f"Cgd{i} {previous} {output} 3p"])
        else:
            lines.extend([f"Rb{i} {previous} b{i} 47k", f"Q{i} {output} b{i} 0 device"])
        previous = output
    for label, edge, opposite in (("up","rise","fall"), ("down","fall","rise")):
        transition = opposite if depth % 2 else edge
        lines.append(f".measure tran {label} trig v(input) val={v/2} {edge}=1 "
                     f"targ v({output}) val={v/2} {transition}=1")
    lines.extend([f".measure tran plateau1 find v({output}) at=21u",
                  f".measure tran plateau2 find v({output}) at=42u", ".tran 1n 43u", ".end"])
    path = folder/f"{family}-{depth}.cir"
    path.write_text("\n".join(lines)+"\n")
    result = subprocess.run([simulator, "-n", "-b", path.name], cwd=folder, text=True,
                            capture_output=True, check=True, timeout=90)
    readings = {k:float(x) for k,x in re.findall(r"^(up|down|plateau1|plateau2)\s*=\s*([\d.eE+-]+)",
                                                result.stdout,re.M)}
    if set(readings) != {"up","down","plateau1","plateau2"}:
        raise ValueError(f"Incomplete transient results for {family} at depth {depth}")
    low, high = (readings["plateau1"], readings["plateau2"]) if depth%2 else (readings["plateau2"], readings["plateau1"])
    if low > 0.3*v or high < 0.7*v or min(readings["up"], readings["down"]) <= 0:
        raise ValueError(f"Invalid levels or edge timing for {family} at depth {depth}")
    return dict(input_rise_ns=readings["up"]*1e9, input_fall_ns=readings["down"]*1e9,
                low_v=low, high_v=high)


def estimate_parts(cells, family, prices):
    # Each entry counts inverters and two-input NOR gates for one generic cell.
    # Storage uses two gated SR latches, with local clock inversion.
    library = {"NOT": (1, 0), "NOR": (0, 1), "AND": (2, 1), "OR": (1, 1), "XOR": (1, 4),
               "MUX": (1, 3), "DFF_P": (3, 8), "DFFE_PP": (4, 11),
               "SDFFCE_PN1P": (6, 12), "SDFFE_PP0N": (5, 12), "SDFFCE_PN0P": (6, 12), "SDFFE_PP0P": (5, 12)}
    inv = nor = 0
    for cell, number in cells.items():
        if cell[2:-1] not in library:
            raise ValueError(f"Missing discrete component mapping for {cell}")
        i, n = library[cell[2:-1]]
        inv += i * number
        nor += n * number
    transistors = inv + 2 * nor
    pullups = inv + nor
    base_resistors = transistors if family == "bipolar" else 0
    cost = transistors * prices[family] + (base_resistors + pullups) * prices["resistor"]
    return dict(transistors=transistors, pullups=pullups, base_resistors=base_resistors,
                parts=transistors+pullups+base_resistors, logic_usd=cost)


def experiments(config, rows, implementations, scratch, root):
    selected = families(config)
    simulator = tool("ngspice",root)
    timing = {}
    for family in selected:
        for depth in sorted({1} | {r["depth"] for r in implementations}):
            result = characterize(family,depth,config,scratch,simulator)
            timing[family,depth] = max(result["input_rise_ns"],result["input_fall_ns"])
            yield dict(type="discrete_fixture", technology=family, depth=depth, **result)
    def key(r):
        return tuple(r[k] for k in ("width","capacity","memory","mode"))
    by_key = {key(r):r for r in implementations}
    for row in rows:
        implementation = by_key.get(key(row))
        for family in selected:
            result = {k:row[k] for k in ("width","capacity","memory","bus","mode")}
            result.update(type="discrete_candidate",technology=family, depth=None, budget_ns=None)
            if implementation:
                depth = implementation["depth"]
                # A serial memory-plus-logic scenario, not static timing of the core.
                budget = timing[family,depth]+max(config["rom_access_ns"],config["ram_access_ns"])
                result.update(depth=depth,budget_ns=budget)
                result.update(estimate_parts(implementation["cells"], family, config["unit_usd"]))
            result["cases"] = [dict(length=c["length"],cycles=c["total_cycles"],
                                    scenario_us=c["total_cycles"]*result["budget_ns"]/1000 if implementation else None)
                               for c in row["cases"]]
            yield result
