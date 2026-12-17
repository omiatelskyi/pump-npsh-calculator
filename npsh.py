"""NPSH calculations for centrifugal pumps."""
from dataclasses import dataclass
import math

G = 9.80665

def water_vapour_pressure_kpa(temp_c: float) -> float:
    """Saturation vapour pressure of water, Antoine equation (valid ~1-100 C)."""
    if not -20 <= temp_c <= 120:
        raise ValueError("temperature out of range")
    a, b, c = 8.07131, 1730.63, 233.426  # mmHg, for 1-100 C
    log10_p = a - b / (c + temp_c)
    return (10 ** log10_p) * 0.133322  # mmHg -> kPa

def water_density_kg_m3(temp_c: float) -> float:
    """Approximate density of water."""
    return 999.84 + 0.0679 * temp_c - 0.009095 * temp_c**2 + 0.0001 * temp_c**3

@dataclass
class SystemInput:
    atmospheric_pressure_kpa: float
    temperature_c: float
    static_suction_head_m: float
    suction_friction_loss_m: float
    fluid_density_kg_m3: float | None = None

@dataclass
class NPSHAResult:
    npsha_m: float
    vapour_pressure_kpa: float
    pressure_head_m: float
    density_kg_m3: float

def npsha(inp: SystemInput) -> NPSHAResult:
    rho = inp.fluid_density_kg_m3 or water_density_kg_m3(inp.temperature_c)
    pv = water_vapour_pressure_kpa(inp.temperature_c)
    pressure_head = (inp.atmospheric_pressure_kpa - pv) * 1000.0 / (rho * G)
    value = pressure_head + inp.static_suction_head_m - inp.suction_friction_loss_m
    return NPSHAResult(round(value, 4), round(pv, 4), round(pressure_head, 4), round(rho, 2))

def margin_check(npsha_m: float, npshr_m: float, min_margin_m: float = 0.5) -> dict:
    margin = npsha_m - npshr_m
    return {"margin_m": round(margin, 4), "ok": margin >= min_margin_m,
            "ratio": round(npsha_m / npshr_m, 3) if npshr_m else None}

def operating_margin_table(npshr_m: float, temperatures_c, base: SystemInput):
    """NPSHa and margin across operating temperatures."""
    rows=[]
    for t in temperatures_c:
        r=npsha(SystemInput(base.atmospheric_pressure_kpa, t, base.static_suction_head_m, base.suction_friction_loss_m, base.fluid_density_kg_m3))
        rows.append({"temperature_c": t, "npsha_m": r.npsha_m, "margin_m": round(r.npsha_m-npshr_m,4), "ok": r.npsha_m-npshr_m>=0.5})
    return rows
def max_allowable_temperature(npshr_m: float, base: SystemInput, lo: float = 5.0, hi: float = 99.0):
    """Highest liquid temperature at which the required margin still holds."""
    def ok(t): return npsha(SystemInput(base.atmospheric_pressure_kpa, t, base.static_suction_head_m, base.suction_friction_loss_m, base.fluid_density_kg_m3)).npsha_m - npshr_m >= 0.5
    if not ok(lo): return None
    for _ in range(40):
        mid=(lo+hi)/2
        if ok(mid): lo=mid
        else: hi=mid
    return round(lo,2)
def required_suction_head_for_margin(npshr_m: float, base: SystemInput, margin_m: float = 0.5) -> float:
    r=npsha(base); deficit=(npshr_m+margin_m)-r.npsha_m
    return round(base.static_suction_head_m+max(deficit,0.0),4)
