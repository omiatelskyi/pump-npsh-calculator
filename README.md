# Pump NPSH Calculator

Net Positive Suction Head (NPSH, кавитационный запас) calculations for
centrifugal pumps: available NPSH from system conditions, required margin
checks, and vapour pressure for water by temperature.

## What it calculates
- NPSHa (available NPSH) from atmospheric pressure, vapour pressure,
  static suction head, and suction-line friction losses
- Safety margin against a pump's NPSHr (required NPSH)
- Water vapour pressure and density by temperature (Antoine-style fit)
- Suction-line friction loss with the Darcy-Weisbach equation

## Usage
```python
from npsh import SystemInput, npsha, margin_check
result = npsha(SystemInput(
    atmospheric_pressure_kpa=101.3,
    temperature_c=25.0,
    static_suction_head_m=2.0,   # liquid level above pump centreline
    suction_friction_loss_m=0.8,
))
print(result.npsha_m, result.vapour_pressure_kpa)
print(margin_check(result.npsha_m, npshr_m=3.0))
```

## Tests
```bash
python -m unittest discover -v
```

## Author
Oleksii Miatelskyi — Mechanical Engineer, Port Alberni, BC, Canada.

## Extended analysis
- NPSHa and margin table across operating temperatures
- Maximum allowable liquid temperature for a required margin (bisection solve)
- Required suction head to reach a target margin
- Continuous integration runs the full test suite on every push
