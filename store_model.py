"""Lumped-capacitance model of an insulated hot-water thermal store.

Equations (textbook, e.g. Cengel and Ghajar, Heat and Mass Transfer):
    Q   = m * cp * dT                     heat stored
    tau = m * cp / UA                     cooling time constant
    T(t) = T_amb + (T0 - T_amb) * exp(-t / tau)
    Bi  = h * L / k                       lumped model is valid if Bi < 0.1
"""
import argparse
import math


def stored_heat_kj(m_kg, t_start_c, t_end_c, cp_kj_per_kg_k=4.18):
    return m_kg * cp_kj_per_kg_k * (t_end_c - t_start_c)


def time_constant_s(m_kg, ua_w_per_k, cp_kj_per_kg_k=4.18):
    return m_kg * cp_kj_per_kg_k * 1000.0 / ua_w_per_k


def temperature_after(t0_c, t_amb_c, tau_s, t_s):
    return t_amb_c + (t0_c - t_amb_c) * math.exp(-t_s / tau_s)


def biot(h_w_per_m2k, length_m, k_w_per_mk):
    return h_w_per_m2k * length_m / k_w_per_mk


def main():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--mass", type=float, default=5.0, help="water mass, kg")
    p.add_argument("--ua", type=float, default=1.2, help="loss coefficient UA, W/K")
    p.add_argument("--t-start", type=float, default=30.0, help="start temperature, C")
    p.add_argument("--t-end", type=float, default=70.0, help="charged temperature, C")
    p.add_argument("--t-amb", type=float, default=20.0, help="ambient temperature, C")
    p.add_argument("--hold-min", type=float, default=30.0, help="hold time, minutes")
    a = p.parse_args()

    q = stored_heat_kj(a.mass, a.t_start, a.t_end)
    tau = time_constant_s(a.mass, a.ua)
    t_hold = temperature_after(a.t_end, a.t_amb, tau, a.hold_min * 60)
    print(f"Stored heat           : {q:.1f} kJ")
    print(f"Time constant tau     : {tau:.0f} s ({tau / 3600:.2f} h)")
    print(f"Temperature after hold: {t_hold:.2f} C "
          f"(drop {a.t_end - t_hold:.2f} K in {a.hold_min:g} min)")


if __name__ == "__main__":
    main()
