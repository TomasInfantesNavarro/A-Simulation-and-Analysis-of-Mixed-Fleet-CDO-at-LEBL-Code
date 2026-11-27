# A Simulation and Analysis of Mixed-Fleet Continuous Descent Operations (CDO) at Barcelona-El Prat Airport (LEBL)

## Overview

This project focuses on the simulation and analysis of **Continuous Descent Operations (CDO)** for a mixed aircraft fleet operating at Barcelona-El Prat Airport (LEBL).

The objective is to model aircraft descent trajectories using aircraft performance data and atmospheric models, and to evaluate how different arrival scenarios affect operational efficiency and separation between aircraft.

The project combines aircraft performance modelling, numerical simulation and air traffic management concepts to investigate the feasibility of implementing CDO procedures in a real airport environment.

## Objectives

- Simulate continuous descent trajectories for different commercial aircraft.
- Analyse the influence of aircraft mass on descent performance.
- Model atmospheric conditions using the International Standard Atmosphere (ISA).
- Calculate aircraft velocity, drag, thrust, descent angle and fuel consumption.
- Compare arrival trajectories under different Maximum Landing Weight (MLW) conditions.
- Evaluate aircraft sequencing and separation at the Initial Approach Fix (IAF).

## Aircraft Fleet

Five aircraft models are included in the simulation:

| Aircraft | MLW scenarios |
|---|---|
| Airbus A319-131 | 80% and 100% |
| Airbus A320-212 | 80% and 100% |
| Boeing 737 | 80% and 100% |
| Boeing 767-300ER | 80% and 100% |
| Boeing 777-300 | 80% and 100% |

A total of **10 descent simulations** are performed.

Aircraft performance coefficients are stored in an external data file (`aircraft_models`), including aerodynamic drag coefficients, thrust parameters, wing surface and fuel consumption coefficients.

## Methodology

### 1. Aircraft Performance Modelling

Aircraft performance data is used to calculate the aerodynamic and propulsion characteristics of each aircraft.

The model considers:

- Zero-lift drag coefficient (CD0).
- Induced drag coefficient (CD2).
- Aircraft wing reference area.
- Thrust coefficients.
- Fuel consumption coefficients.
- Maximum Landing Weight (MLW).

Two aerodynamic configurations are considered:

- **Clean configuration:** Used during the higher-altitude descent.
- **Approach configuration:** Used below 6,000 ft.

### 2. Atmospheric Modelling

Atmospheric properties are calculated using ISA equations.

The model considers two atmospheric layers:

- Troposphere (0–11,000 m).
- Lower stratosphere (above 11,000 m).

Temperature, pressure and air density are updated throughout the simulation.

### 3. Descent Trajectory Simulation

The simulation starts at the Initial Approach Fix (IAF), at 5,000 ft, and calculates the trajectory backwards up to FL400.

A numerical integration process with a 1-second time step is used to calculate:

- Aircraft velocity.
- Aerodynamic drag.
- Engine thrust.
- Descent angle.
- Horizontal distance.
- Altitude variation.
- Fuel consumption and aircraft mass variation.

The resulting trajectory is stored and plotted using Python's Matplotlib library.

### 4. Arrival Scenario Analysis

Two arrival scenarios are investigated in the technical report:

**Scenario I – Simultaneous STAR arrivals**

Aircraft enter their respective Standard Terminal Arrival Routes (STARs) simultaneously. Their arrival times and separation at the IAF are analysed.

**Scenario II – Optimised arrival sequencing**

Aircraft entry times are adjusted to achieve a target separation of 120 seconds at the IAF while maintaining the established arrival sequence.

The results are used to assess the balance between operational efficiency, safety and pre-tactical traffic management.

## Technologies & Tools

- **Python** – Numerical modelling and simulation.
- **NumPy / Mathematical methods** – Mathematical modelling principles.
- **Matplotlib** – Trajectory plotting and visualisation.
- **ISA atmospheric model** – Atmospheric parameter calculations.
- **Aircraft performance data** – Aerodynamic and propulsion modelling.

*The current Python implementation uses the built-in `math` module and Matplotlib.*

## Repository Structure

```text
A-Simulation-and-Analysis-of-Mixed-Fleet-CDO-at-LEBL/
│
├── WP1 Code.py
│
├── aircraft_models
│
├── A Simulation and Analysis of Mixed-Fleet
│   CDO at LEBL.pdf
│
└── README.md
```

## How to Run

### Requirements

- Python 3.x
- Matplotlib

Install the required dependency:

```bash
pip install matplotlib
```

### Execution

Make sure that `WP1 Code.py` and `aircraft_models` are located in the same directory.

Run:

```bash
python "WP1 Code.py"
```

The program generates a plot comparing the simulated descent trajectories for the different aircraft and MLW conditions.

## Results

The simulations generate descent trajectories for the five aircraft models under two different landing-weight conditions.

The accompanying technical report includes:

- Aircraft descent trajectory comparisons.
- STAR-to-IAF distance calculations.
- Arrival time estimations.
- Aircraft sequencing analysis.
- Separation assessment under two traffic scenarios.

The study concludes that CDO implementation at Barcelona-El Prat is technically feasible, provided that appropriate coordination between pre-flight planning and real-time traffic management is maintained.

## Academic Context

**Aerospace Systems Engineering – Universitat Politècnica de Catalunya (UPC)**

Escola d'Enginyeria de Telecomunicació i Aeroespacial de Castelldefels (EETAC).

Group academic project (WP1).

## Authors

- Tomás Infantes
- Josep Ponz
- Adam Hammouch
- Àlex Torras

---

*This repository contains the Python simulation code, aircraft performance dataset and technical report developed as part of an academic project on aircraft descent performance and air traffic management.*
