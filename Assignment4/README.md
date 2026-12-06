# Integrated Intelligent Systems: Tutorial 4 – The Physical Body-World System

**Course:** Integrated Intelligent Systems (IIS)  
**Assignment:** Tutorial 4 – Physical Body-World System (The Physical Body)  
**Author:** Muhammad Uzair Baqir  

---

## Overview

This folder contains my solutions for **Tutorial 4**, covering basic mechanics and control theory alongside the 2D planar mobile manipulator milk-carton task:

1. **Part 1: Foundational Mechanics and Control Theory (E1–E4)**
   - **E1:** Difference between kinematics, statics, and dynamics.
   - **E2:** Forward/inverse kinematics, forward/inverse dynamics, control, dynamics-level vs. kinematics-level control, and hybrid position–force control.
   - **E3:** Open-loop vs. closed-loop control, PID, and why system-agnostic PID has trouble under gravity and physical contact.
   - **E4:** PID vs. Cartesian impedance control ($\tau = J^T[K(x^* - x) - D\dot{x}] + g(q)$) using a hinged fridge door example.

2. **Part 2: 2D Kinematics, Jacobian Velocity Control, and Singularity Resolution (E5–E8)**
   - **E5:** Forward kinematics for $[x_{\text{tcp}}, y_{\text{tcp}}, \phi_g]^T$.
   - **E6:** Reachability check at $x_{\text{base}} = 0.30\text{ m}$ (unreachable) and elbow-up ($q_2 < 0$) inverse kinematics at $x_{\text{base}} = 0.55\text{ m}$ ($q_1 \approx 54.70^\circ, q_2 \approx -54.31^\circ, q_3 \approx -0.39^\circ$).
   - **E7:** Analytical $3 \times 3$ Jacobian and joint velocities $\dot{q} \approx [-0.4104,\; 0.6771,\; -0.2668]^T\text{ rad/s}$ for $\dot{x} = [0.15, 0, 0]^T$.
   - **E8:** Boundary singularity ($\det(J(0)) = 0$, loss of $+x$ motion) and mobile base compensation ($\Delta x_{\text{base}}, \Delta\phi_w$) for $q_2 = -45^\circ$.

3. **Part 3: Simplified Planar Dynamics Model (E9–E11)**
   - **E9:** Mobile base traction force ($F_{\text{wheel}} = 24.40\text{ N}$) and wheel torque ($\tau_w = 2.44\text{ N}\cdot\text{m}$).
   - **E10:** Static gravity-holding torques at $q = [0, 0, 0]^T$: $[34.6784,\; 10.3986,\; 0.5886]^T\text{ N}\cdot\text{m}$.
   - **E11:** Dynamic elbow torque ($\tau_2 = 11.0814\text{ N}\cdot\text{m}$) with $I_{22} = 0.4552\text{ kg}\cdot\text{m}^2$.

4. **Part 4: Grasping, Contact Force Transmission, and Object Compliance (E12–E15)**
   - **E12:** Free-body diagram and dry slip limit $F_{n,\min} \approx 17.8837\text{ N}$.
   - **E13:** Elastic denting limit ($F_{n,\max} = 24.00\text{ N}$), safe force corridor $[17.8837,\; 24.0000]\text{ N}$, and finger width window $w_{\text{grip}} \in [20.00,\; 35.29]\text{ mm}$.
   - **E14:** Wet carton check ($\mu_{s,\text{wet}} = 0.18 \implies F_{n,\min} \approx 34.7739\text{ N}$), which exceeds the $30\text{ mm}$ denting limit.
   - **E15:** Static payload torque $\Delta\tau = -J(q)^T f_{\text{ext}} \approx [8.1109,\; 5.4072,\; 1.2478]^T\text{ N}\cdot\text{m}$.

---

## Directory Contents

| File | Description |
| :--- | :--- |
| [`L04_Physical_Body_Tutorial.ipynb`](L04_Physical_Body_Tutorial.ipynb) | Main Jupyter notebook with all written answers, math derivations, executed verification cells, and plots. |
| [`assignment4_solutions.py`](assignment4_solutions.py) | Python program computing all numerical solutions for Parts 2–4 and generating the analysis figure. |
| [`assignment4_analysis.png`](assignment4_analysis.png) | Summary figure showing the E6/E8 arm poses, dry vs. wet grip corridor, and joint torques. |
| [`tutorial4_2d_mobile_manipulator.png`](tutorial4_2d_mobile_manipulator.png) | Setup schematic for Parts 2–4. |
| [`slides4.pdf`](slides4.pdf) | Lecture 4 slides. |
| [`student-chapter4.pdf`](student-chapter4.pdf) | Lecture 4 student chapter. |
| [`README.md`](README.md) | Overview of the directory contents. |
