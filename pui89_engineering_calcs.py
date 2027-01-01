"""Sentinel preliminary terrain, torque and contact-pressure calculators.

Screening calculations only; not a gait model, structural design, field-safety
assessment or authorization for autonomous operation.
"""
import math

G = 9.80665


def _p(name, value, allow_zero=False):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{name} must be a finite number")
    value = float(value)
    if not math.isfinite(value) or value < 0 or (value == 0 and not allow_zero):
        raise ValueError(f"{name} invalid")
    return value


def _positive_int(name, value):
    if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
        raise ValueError(f"{name} must be a positive integer")
    return value


def grade_traction_force_n(mass_kg, slope_deg, rolling_resistance=0.08):
    """Signed slope plus rolling resistance; negative values indicate downhill assistance."""
    mass = _p("mass_kg", mass_kg)
    resistance = _p("rolling_resistance", rolling_resistance, allow_zero=True)
    if isinstance(slope_deg, bool) or not isinstance(slope_deg, (int, float)):
        raise ValueError("slope_deg must be finite and between -90 and 90 degrees")
    slope_deg = float(slope_deg)
    if not math.isfinite(slope_deg) or not -90.0 < slope_deg < 90.0:
        raise ValueError("slope_deg must be finite and between -90 and 90 degrees")
    angle = math.radians(slope_deg)
    return mass * G * (math.sin(angle) + resistance * math.cos(angle))


def output_torque_nm(
    mass_kg,
    sprocket_radius_m,
    drive_units,
    slope_deg,
    rolling_resistance=0.08,
    efficiency=0.75,
):
    radius = _p("sprocket_radius_m", sprocket_radius_m)
    units = _positive_int("drive_units", drive_units)
    eta = _p("efficiency", efficiency)
    if eta > 1.0:
        raise ValueError("efficiency must be <= 1")
    return grade_traction_force_n(mass_kg, slope_deg, rolling_resistance) * radius / (units * eta)


def ground_pressure_pa(mass_kg, contact_area_m2, supporting_legs=4):
    """Equal-share nominal ground pressure; actual gait load sharing is dynamic."""
    mass = _p("mass_kg", mass_kg)
    area = _p("contact_area_m2", contact_area_m2)
    legs = _positive_int("supporting_legs", supporting_legs)
    return mass * G / (area * legs)


def static_tip_factor(support_half_width_m, cg_height_m, lateral_accel_m_s2):
    """Rigid-body static lateral tipping factor; not a dynamic gait stability limit."""
    half_width = _p("support_half_width_m", support_half_width_m)
    height = _p("cg_height_m", cg_height_m)
    acceleration = _p("lateral_accel_m_s2", lateral_accel_m_s2, allow_zero=True)
    return math.inf if acceleration == 0 else G * half_width / (acceleration * height)
