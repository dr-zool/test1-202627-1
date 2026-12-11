"""Sensor statistics helpers for an engineering monitoring application.

SMJE 4383 Advance Programming - Lab Test 1 (Starter file)

This module was generated with an AI coding assistant and contains
intentional boundary-case defects. Repair it so that every function meets
the specification in README.md. Do NOT change function names, parameters
or return types.
"""


def average(values: list[float]) -> float:
    """Return the arithmetic mean of values.

    Raise ValueError when values is empty.
    """
    return sum(values) / len(values)


def count_above(values: list[float], threshold: float) -> int:
    """Count elements STRICTLY GREATER than threshold."""
    return sum(1 for value in values if value >= threshold)


def moving_average(values: list[float], window: int) -> list[float]:
    """Return the means of ALL consecutive windows, including the final window.

    Raise ValueError if window < 1 or window > len(values).
    """
    return [sum(values[i:i + window]) / window for i in range(len(values) - window)]


if __name__ == "__main__":
    readings = [2, 4, 6, 8]
    print("average:", average(readings))
    print("count_above(5):", count_above(readings, 5))
    print("moving_average(window=2):", moving_average(readings, 2))
