"""Reproduce the rounded MINOS 2012 time-of-flight speed result.

Inputs are the summary values in S-0004, arXiv:1507.04328v2, Section IV,
lines 167-170 of https://arxiv.org/html/1507.04328v2. This arithmetic model
check does not refit the event likelihood or reanalyze MINOS event data.
"""

from decimal import Decimal, getcontext
import json


getcontext().prec = 28

T_NU_NS = Decimal("2449313.9")
T_C_NS = Decimal("2449316.3")
DELTA_STAT_NS = Decimal("0.1")
DELTA_SYST_NS = Decimal("2.6")
PUBLISHED_DELTA_NS = Decimal("2.4")


def scientific(value):
    return format(value, ".12E")


def reproduce():
    delta_ns = T_C_NS - T_NU_NS
    if delta_ns != PUBLISHED_DELTA_NS:
        raise ValueError("rounded travel-time inputs do not reproduce the reported delta")

    speed_excess = T_C_NS / T_NU_NS - Decimal(1)
    sigma_total_delta_ns = (DELTA_STAT_NS**2 + DELTA_SYST_NS**2).sqrt()
    sigma_speed = sigma_total_delta_ns / T_NU_NS

    return {
        "source": "S-0004, arXiv:1507.04328v2, Section IV, lines 167-170",
        "t_nu_ns": str(T_NU_NS),
        "t_c_ns": str(T_C_NS),
        "delta_ns": str(delta_ns),
        "speed_excess_v_over_c_minus_1": scientific(speed_excess),
        "sigma_delta_stat_ns": str(DELTA_STAT_NS),
        "sigma_delta_syst_ns": str(DELTA_SYST_NS),
        "sigma_speed_combined": scientific(sigma_speed),
        "published_rounded_result": "(1.0 +/- 1.1)e-6",
        "scope": "rounded-summary model check; not an event-data reanalysis",
    }


if __name__ == "__main__":
    print(json.dumps(reproduce(), indent=2, sort_keys=True))
