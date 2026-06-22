# Shell-and-Tube Heat Exchanger Design and Performance Analysis Using Python

## Overview

This project is a Python-based engineering tool developed for the preliminary design and performance analysis of a Shell-and-Tube Heat Exchanger. The program automates key thermal and hydraulic calculations commonly used in Chemical Engineering heat transfer applications.

The tool calculates important design parameters such as Heat Duty, Log Mean Temperature Difference (LMTD), Heat Transfer Area, Reynolds Number, Prandtl Number, Nusselt Number, Heat Transfer Coefficient, Tube Count, and Pressure Drop. Engineering validation checks and warning messages are also included to improve reliability and usability.

---

## Objectives

* Automate preliminary heat exchanger design calculations.
* Apply heat transfer and fluid flow concepts using Python.
* Evaluate thermal and hydraulic performance of a shell-and-tube heat exchanger.
* Develop programming skills for engineering applications.

---

## Features

### Thermal Design Calculations

* Heat Duty (Q)
* Log Mean Temperature Difference (LMTD)
* Required Heat Transfer Area

### Fluid Flow Analysis

* Reynolds Number Calculation
* Flow Regime Classification (Laminar, Transitional, Turbulent)
* Prandtl Number Calculation

### Heat Transfer Analysis

* Nusselt Number using Dittus-Boelter Correlation
* Convective Heat Transfer Coefficient

### Mechanical Estimation

* Tube Surface Area
* Number of Tubes Required

### Hydraulic Analysis

* Friction Factor Calculation
* Tube-Side Pressure Drop Estimation

### Engineering Validation

* Temperature Input Validation
* Reynolds Number Applicability Check
* Prandtl Number Applicability Check
* Pressure Drop Warning System
* Engineering Recommendations

---

## Equations Implemented

### Heat Duty

Q = m × Cp × (Tin − Tout)

### Log Mean Temperature Difference (LMTD)

LMTD = (ΔT1 − ΔT2) / ln(ΔT1 / ΔT2)

### Reynolds Number

Re = (ρ × V × D) / μ

### Prandtl Number

Pr = (Cp × μ) / k

### Nusselt Number (Dittus-Boelter Correlation)

Nu = 0.023 × Re^0.8 × Pr^0.4

### Heat Transfer Coefficient

h = (Nu × k) / D

### Pressure Drop

ΔP = f × (L / D) × (ρV² / 2)

---

## Technologies Used

* Python 3
* Visual Studio Code (VS Code)

---

## Sample Output

Heat Duty: 250800 W

LMTD: 44.81 °C

Required Area: 11.19 m²

Reynolds Number: 28500

Flow Regime: Turbulent

Prandtl Number: 6.97

Nusselt Number: 183.19

Heat Transfer Coefficient: 5784.95 W/m²·K

Number of Tubes Required: 63

Pressure Drop: 4316 Pa

---

## Engineering Significance

This project demonstrates the integration of Chemical Engineering fundamentals with Python programming. It highlights how computational tools can be used to automate repetitive design calculations, perform performance analysis, and assist in preliminary equipment design.

---

## Future Improvements

* Shell-side heat transfer calculations
* Heat Exchanger Effectiveness Analysis
* NTU-Effectiveness Method
* Streamlit-based graphical user interface
* CSV/Excel report generation
* Advanced shell-and-tube design correlations

---

## Author

Vishisht Sonker

B.Tech Chemical Engineering

Rajiv Gandhi Institute of Petroleum Technology (RGIPT)

---

## Disclaimer

This tool is intended for educational and preliminary design purposes only. Detailed industrial heat exchanger design requires additional considerations such as shell-side calculations, fouling factors, mechanical design standards, material selection, and process-specific constraints.
