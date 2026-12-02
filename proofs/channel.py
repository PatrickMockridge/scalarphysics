"""Certificates for the Stargate channel case.

The binary symmetric channel with coupling g in [0,1] has

    P(Y = T | S = T) = (1+g)/2,
    A(g) = (1+g)/2,
    I(S;Y) = 1 - H_b((1-g)/2).

At g = 0 the channel carries zero information and every decoder is at chance.
At g = 1 it is noiseless and carries one bit per use. The corpus does not
specify g, the receiver, the decoder, or the noise; this module certifies the
bounds, not a physical channel.
"""

from __future__ import annotations

import math


def binary_entropy(p: float) -> float:
    if not 0.0 <= p <= 1.0:
        raise ValueError("p must be in [0, 1]")
    if p == 0.0 or p == 1.0:
        return 0.0
    return -p * math.log2(p) - (1 - p) * math.log2(1 - p)


def binary_channel(g: float) -> dict[str, float]:
    if not 0.0 <= g <= 1.0:
        raise ValueError("g must be in [0, 1]")
    error = (1.0 - g) / 2.0
    accuracy = 1.0 - error
    information = 1.0 - binary_entropy(error)
    return {
        "coupling": g,
        "error": error,
        "accuracy": accuracy,
        "mutual_information": information,
        "capacity": information,
    }


def certificate() -> dict[str, object]:
    couplings = (0.0, 0.25, 0.5, 0.75, 1.0)
    values = [binary_channel(g) for g in couplings]
    zero = values[0]
    full = values[-1]
    monotone = all(
        values[index + 1]["mutual_information"]
        >= values[index]["mutual_information"]
        for index in range(len(values) - 1)
    )
    checks = {
        "zero_coupling_information_is_zero": zero["mutual_information"] == 0.0,
        "zero_coupling_accuracy_is_half": zero["accuracy"] == 0.5,
        "full_coupling_information_is_one": full["mutual_information"] == 1.0,
        "capacity_at_most_one": all(
            row["mutual_information"] <= 1.0 + 1e-15 for row in values
        ),
        "monotone_in_coupling": monotone,
    }
    return {
        "values": values,
        "checks": checks,
        "ok": all(checks.values()),
        "scope": (
            "Finite binary symmetric channel; the corpus does not specify g, "
            "the field equation, the receiver, the decoder, or the noise. The "
            "bounds are conditional on the model."
        ),
    }


def main() -> int:
    import json

    print(json.dumps(certificate(), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
