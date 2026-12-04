---
name: thermal-store-lumped-model
description: Estimate heat stored and heat-loss cooling of an insulated hot-water thermal store with a lumped-capacitance model. Use when sizing or sanity-checking a small thermal store or hold test.
---

# Thermal store lumped model

1. Collect water mass (kg), loss coefficient UA (W/K), charged and ambient temperatures (C), and hold time.
2. Run `python store_model.py --mass M --ua UA --t-start T1 --t-end T2 --t-amb Ta --hold-min H`.
3. Report stored heat (kJ), time constant (s) and the temperature drop over the hold.
4. Check validity: the Biot number must be below 0.1 (`biot()` in `store_model.py`); otherwise use a 2D or CFD model.
5. State assumptions (cp = 4.18 kJ/kg K, well-mixed water) and label results as model predictions, not measurements.
