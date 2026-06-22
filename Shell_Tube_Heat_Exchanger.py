import math

print("====================================")
print(" SHELL & TUBE HEAT EXCHANGER DESIGN ")
print("====================================")

# INPUTS

m = float(input("Mass flow rate (kg/s): "))
cp = float(input("Specific Heat Cp (J/kg.K): "))

Th_in = float(input("Hot Fluid Inlet Temperature (°C): "))
Th_out = float(input("Hot Fluid Outlet Temperature (°C): "))

Tc_in = float(input("Cold Fluid Inlet Temperature (°C): "))
Tc_out = float(input("Cold Fluid Outlet Temperature (°C): "))

U = float(input("Overall Heat Transfer Coefficient U (W/m².K): "))

rho = float(input("Density (kg/m³): "))
V = float(input("Velocity (m/s): "))
D = float(input("Tube Diameter (m): "))
mu = float(input("Viscosity (Pa.s): "))
k = float(input("Thermal Conductivity (W/m.K): "))

L = float(input("Tube Length (m): "))

# HEAT DUTY

Q = m * cp * (Th_in - Th_out)

# LMTD CALCULATION WITH VALIDATION

DT1 = Th_in - Tc_out
DT2 = Th_out - Tc_in

if DT1 <= 0 or DT2 <= 0:
    print("\nWARNING!")
    print("Invalid temperature inputs detected.")
    print("DT1 and DT2 must be greater than zero.")
    print("Please check the inlet and outlet temperatures.")
    exit()

if DT1 == DT2:
    LMTD = DT1
else:
    LMTD = (DT1 - DT2) / math.log(DT1 / DT2)

# AREA CALCULATION

A = Q / (U * LMTD)

# REYNOLDS NUMBER

Re = (rho * V * D) / mu

# FLOW REGIME

if Re < 2300:
    flow = "Laminar"
elif Re < 4000:
    flow = "Transitional"
else:
    flow = "Turbulent"

# REYNOLDS NUMBER VALIDITY CHECK

if Re < 10000:
    print("\nWARNING:")
    print("Reynolds Number is below 10000.")
    print("Dittus-Boelter correlation may not be applicable.")

# PRANDTL NUMBER

Pr = (cp * mu) / k

# PRANDTL NUMBER VALIDITY CHECK

if Pr < 0.7 or Pr > 160:
    print("\nWARNING:")
    print("Prandtl Number is outside Dittus-Boelter validity range.")

# NUSSELT NUMBER

Nu = 0.023 * (Re ** 0.8) * (Pr ** 0.4)

# HEAT TRANSFER COEFFICIENT

h = (Nu * k) / D

# TUBE COUNT

Atube = math.pi * D * L

Ntube = math.ceil(A / Atube)

# FRICTION FACTOR

f = 0.3164 * (Re ** (-0.25))

# PRESSURE DROP

deltaP = f * (L / D) * ((rho * V**2) / 2)

# PRESSURE DROP WARNING

if deltaP > 10000:
    print("\nWARNING:")
    print("Pressure drop is high.")
    print("Higher pumping power may be required.")

# RESULTS

print("\n====================================")
print(" RESULTS ")
print("====================================")

print(f"Heat Duty                  = {Q:} W")
print(f"LMTD                       = {LMTD:} °C")
print(f"Required Area              = {A:} m²")
print(f"Reynolds Number            = {Re:}")
print(f"Flow Regime                = {flow}")
print(f"Prandtl Number             = {Pr:}")
print(f"Nusselt Number             = {Nu:}")
print(f"Heat Transfer Coefficient  = {h:} W/m².K")
print(f"Area per Tube              = {Atube:} m²")
print(f"Number of Tubes Required   = {Ntube}")
print(f"Friction Factor            = {f:}")
print(f"Pressure Drop              = {deltaP:} Pa")

# ENGINEERING COMMENTS

print("\n===== ENGINEERING COMMENTS =====")

if Re > 4000:
    print("• Flow is turbulent and suitable for good heat transfer.")

if deltaP > 10000:
    print("• Pressure drop is significant.")
    print("  Consider increasing tube diameter or reducing velocity.")

if Ntube > 100:
    print("• Large number of tubes required.")
    print("  Consider increasing tube length.")

if deltaP <= 10000:
    print("• Pressure drop is within a reasonable range.")

print("====================================")
print("Calculation Completed Successfully")
print("====================================")