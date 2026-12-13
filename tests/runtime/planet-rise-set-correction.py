#!/usr/bin/env python3
"""Reproduce the signed correction used by Planet::getClosestRTSTime()."""
import math

latitude = math.radians(59.3)
declination = math.radians(23.4)
horizon = math.radians(-0.83)
rotation_days = 0.99726957
sidereal_rate = 2.0 * math.pi / rotation_days
solar_ra_rate = math.radians(0.9856)  # radians/day

cos_horizon_angle = (math.sin(horizon) - math.sin(latitude) * math.sin(declination)) / (
    math.cos(latitude) * math.cos(declination)
)
rise_hour_angle = -math.acos(cos_horizon_angle)


def correction(time_days):
    hour_angle = rise_hour_angle + (sidereal_rate - solar_ra_rate) * time_days
    altitude = math.asin(
        math.sin(latitude) * math.sin(declination)
        + math.cos(latitude) * math.cos(declination) * math.cos(hour_angle)
    )
    delta = (altitude - horizon) / (
        math.cos(declination) * math.cos(latitude) * math.sin(hour_angle)
    ) / (2.0 * math.pi)
    return (delta + 0.5) % 1.0 - 0.5


# Start 90.72 seconds after the analytic rise estimate.
start = 90.72 / 86400.0
old_delta = correction(start)
assert old_delta < -10.0 / 86400.0
assert abs(old_delta * 86400.0 + 90.3825651) < 0.01


def refine(use_magnitude):
    time_days = start
    for iterations in range(5):
        delta = correction(time_days)
        time_days += delta
        if (abs(delta) if use_magnitude else delta) <= 10.0 / 86400.0:
            return iterations + 1, delta
    raise AssertionError("refinement exceeded the five-iteration guard")


old_iterations, old_residual = refine(False)
new_iterations, new_residual = refine(True)
assert old_iterations == 1
assert abs(old_residual * 86400.0) > 10.0
assert new_iterations > 1
assert abs(new_residual * 86400.0) < 1.0
print(
    "PASS: old loop stopped after %.2f s correction; magnitude loop converged in %d iterations"
    % (old_residual * 86400.0, new_iterations)
)
