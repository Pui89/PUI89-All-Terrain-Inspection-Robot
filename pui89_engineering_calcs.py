"""Sentinel preliminary terrain, torque and contact-pressure calculators."""
import math
G=9.80665
def _p(n,x,z=False):
    if not isinstance(x,(int,float)) or not math.isfinite(x) or x<0 or (x==0 and not z): raise ValueError(f"{n} invalid")
    return float(x)
def grade_traction_force_n(mass_kg,slope_deg,rolling_resistance=0.08):
    m=_p("mass_kg",mass_kg); mu=_p("rolling_resistance",rolling_resistance,True)
    if not isinstance(slope_deg,(int,float)) or not -90<slope_deg<90: raise ValueError("invalid slope")
    a=math.radians(slope_deg); return m*G*(math.sin(a)+mu*math.cos(a))
def output_torque_nm(mass_kg,sprocket_radius_m,drive_units,slope_deg,rolling_resistance=0.08,efficiency=0.75):
    r=_p("sprocket_radius_m",sprocket_radius_m); n=_p("drive_units",drive_units); eta=_p("efficiency",efficiency)
    if eta>1: raise ValueError("efficiency must be <= 1")
    return grade_traction_force_n(mass_kg,slope_deg,rolling_resistance)*r/(n*eta)
def ground_pressure_pa(mass_kg,contact_area_m2,supporting_legs=4):
    m=_p("mass_kg",mass_kg); area=_p("contact_area_m2",contact_area_m2); n=_p("supporting_legs",supporting_legs)
    return m*G/(area*n)
def static_tip_factor(support_half_width_m,cg_height_m,lateral_accel_m_s2):
    b=_p("support_half_width_m",support_half_width_m); h=_p("cg_height_m",cg_height_m); a=_p("lateral_accel_m_s2",lateral_accel_m_s2,True)
    return math.inf if a==0 else G*b/(a*h)
