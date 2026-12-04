# thermal-store-lumped-model

A small Python tool and Claude skill for the lumped-capacitance model of an insulated hot-water thermal store: heat stored, cooling time constant and temperature drop during a hold.

## Usage

```bash
python store_model.py --mass 5 --ua 1.2 --t-start 30 --t-end 70 --t-amb 20 --hold-min 30
```

## Equations

| Quantity | Formula |
|---|---|
| Heat stored | Q = m c_p ΔT |
| Time constant | τ = m c_p / UA |
| Temperature during hold | T(t) = T_amb + (T₀ − T_amb) e^(−t/τ) |
| Validity check | Bi = hL/k < 0.1 |

Generic textbook model; results are predictions and must be validated against measurements.

## Licence

MIT
