"""
IIS Tutorial 4 - The Physical Body-World System
Numerical solutions and plots for Parts 2, 3, and 4 (E5-E15).
"""

import math
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np


# --- System parameters ---
W_BASE = 0.50
H_BASE = 0.25
M_BASE = 25.0
R_WHEEL = 0.10
X_BASE_INIT = 0.30

SHOULDER_DX = 0.15
SHOULDER_DY = 0.45

L1, M1 = 0.45, 3.0
L2, M2 = 0.40, 2.0
LG, MG = 0.12, 0.5

H_TABLE = 0.72
X_TABLE = 1.25
X_MILK, Y_MILK = 1.48, 0.82
W_MILK, H_MILK = 0.08, 0.20
M_MILK = 1.06

MU_DRY = 0.35
MU_WET = 0.18
K_OBJ = 800.0
D_MAX = 0.030
G = 9.81


def forward_kinematics(x_base, q1, q2, q3):
    """Return (x_tcp, y_tcp, phi_g) for a given base x and joint angles (rad)."""
    xs = x_base + SHOULDER_DX
    ys = SHOULDER_DY
    phi_g = q1 + q2 + q3
    x_tcp = xs + L1 * math.cos(q1) + L2 * math.cos(q1 + q2) + LG * math.cos(phi_g)
    y_tcp = ys + L1 * math.sin(q1) + L2 * math.sin(q1 + q2) + LG * math.sin(phi_g)
    return x_tcp, y_tcp, phi_g


def get_link_points(x_base, q1, q2, q3):
    """Return coordinates of shoulder, elbow, wrist, and TCP for plotting."""
    xs = x_base + SHOULDER_DX
    ys = SHOULDER_DY
    xe = xs + L1 * math.cos(q1)
    ye = ys + L1 * math.sin(q1)
    xw = xe + L2 * math.cos(q1 + q2)
    yw = ye + L2 * math.sin(q1 + q2)
    xt = xw + LG * math.cos(q1 + q2 + q3)
    yt = yw + LG * math.sin(q1 + q2 + q3)
    return [(xs, ys), (xe, ye), (xw, yw), (xt, yt)]


def inverse_kinematics_elbow_up(x_base, x_target, y_target, phi_target=0.0):
    """Compute elbow-up (q2 < 0) joint angles [q1, q2, q3] in radians."""
    xs = x_base + SHOULDER_DX
    ys = SHOULDER_DY

    # Wrist position needed for desired gripper orientation
    xw = x_target - LG * math.cos(phi_target)
    yw = y_target - LG * math.sin(phi_target)

    dx = xw - xs
    dy = yw - ys
    r = math.hypot(dx, dy)

    if r > L1 + L2 or r < abs(L1 - L2):
        raise ValueError(f"Wrist target is out of reach (distance = {r:.4f} m, max = {L1 + L2:.2f} m)")

    cos_q2 = (dx**2 + dy**2 - L1**2 - L2**2) / (2 * L1 * L2)
    q2 = -math.acos(cos_q2)  # negative for elbow-up
    q1 = math.atan2(dy, dx) - math.atan2(L2 * math.sin(q2), L1 + L2 * math.cos(q2))
    q3 = phi_target - q1 - q2
    return q1, q2, q3


def jacobian(q1, q2, q3):
    """3x3 analytical Jacobian J(q) for the fixed-base arm."""
    s1, c1 = math.sin(q1), math.cos(q1)
    s12, c12 = math.sin(q1 + q2), math.cos(q1 + q2)
    s123, c123 = math.sin(q1 + q2 + q3), math.cos(q1 + q2 + q3)

    return np.array([
        [-L1 * s1 - L2 * s12 - LG * s123, -L2 * s12 - LG * s123, -LG * s123],
        [ L1 * c1 + L2 * c12 + LG * c123,  L2 * c12 + LG * c123,  LG * c123],
        [1.0, 1.0, 1.0],
    ])


def run_part2():
    print("=== Part 2: Kinematics, Jacobian, and Singularity ===")

    # E6: Check reachability from x_base = 0.30 m
    xw_star = X_MILK - LG
    yw_star = Y_MILK
    xs0, ys0 = X_BASE_INIT + SHOULDER_DX, SHOULDER_DY
    dist_0 = math.hypot(xw_star - xs0, yw_star - ys0)
    print(f"E6 Wrist target: ({xw_star:.2f}, {yw_star:.2f}) m")
    print(f"E6 Distance from shoulder at x_base=0.30 m: {dist_0:.4f} m (max 2-link reach = {L1 + L2:.2f} m) -> Not reachable")

    # E6: Elbow-up IK at x_base = 0.55 m
    x_base_e6 = 0.55
    q1, q2, q3 = inverse_kinematics_elbow_up(x_base_e6, X_MILK, Y_MILK, 0.0)
    print(f"E6 Elbow-up IK at x_base=0.55 m:")
    print(f"   q1 = {q1:.6f} rad ({math.degrees(q1):.4f} deg)")
    print(f"   q2 = {q2:.6f} rad ({math.degrees(q2):.4f} deg)")
    print(f"   q3 = {q3:.6f} rad ({math.degrees(q3):.4f} deg)")
    xt, yt, phi = forward_kinematics(x_base_e6, q1, q2, q3)
    print(f"   FK verification: tcp = ({xt:.4f}, {yt:.4f}) m, phi_g = {math.degrees(phi):.4f} deg")

    # E7: Jacobian and joint velocities for x_dot = [0.15, 0, 0]^T
    J = jacobian(q1, q2, q3)
    x_dot = np.array([0.15, 0.0, 0.0])
    q_dot = np.linalg.solve(J, x_dot)
    print("\nE7 Analytical Jacobian J(q):")
    print(np.round(J, 6))
    print(f"   det(J) = {np.linalg.det(J):.6f}")
    print(f"   q_dot (rad/s) = {np.round(q_dot, 6)}")
    print(f"   q_dot (deg/s) = {np.round(np.degrees(q_dot), 2)}")

    # E8: Singularity and base compensation for (1.67 m, 0.45 m)
    x_deep, y_deep = 1.67, 0.45
    q2_new = math.radians(-45.0)
    # Since y_deep == SHOULDER_DY (0.45 m), dy = 0 so shoulder-to-wrist distance equals r_sw along +x
    dy_deep = y_deep - SHOULDER_DY
    r_sw = math.sqrt(L1**2 + L2**2 + 2 * L1 * L2 * math.cos(q2_new))
    q1_new = math.atan2(dy_deep, r_sw) - math.atan2(L2 * math.sin(q2_new), L1 + L2 * math.cos(q2_new))
    q3_new = -(q1_new + q2_new)

    xs_req = x_deep - LG - r_sw
    x_base_req = xs_req - SHOULDER_DX

    dx_from_030 = x_base_req - 0.30
    dphi_from_030 = dx_from_030 / R_WHEEL
    dx_from_055 = x_base_req - 0.55
    dphi_from_055 = dx_from_055 / R_WHEEL

    print("\nE8 Singularity & Base Compensation:")
    print(f"   From x_base=0.30 m, max reach is {0.30 + SHOULDER_DX + L1 + L2 + LG:.2f} m (short of 1.67 m).")
    print(f"   From x_base=0.55 m, max reach is {0.55 + SHOULDER_DX + L1 + L2 + LG:.2f} m (exact singularity q=[0,0,0]).")
    print(f"   For q2 = -45 deg, phi_g = 0 deg: q1 = {math.degrees(q1_new):.4f} deg, q3 = {math.degrees(q3_new):.4f} deg")
    print(f"   Required base position: x_base* = {x_base_req:.6f} m")
    print(f"   From x_base = 0.30 m: dx_base = {dx_from_030:.6f} m, dphi_w = {dphi_from_030:.6f} rad ({math.degrees(dphi_from_030):.4f} deg)")
    print(f"   From x_base = 0.55 m: dx_base = {dx_from_055:.6f} m, dphi_w = {dphi_from_055:.6f} rad ({math.degrees(dphi_from_055):.4f} deg)")

    return (q1, q2, q3), J, (x_deep, y_deep, x_base_req, q1_new, q2_new, q3_new)


def run_part3():
    print("\n=== Part 3: Simplified Planar Dynamics ===")

    # E9: Mobile base motion
    m_total = M_BASE + M1 + M2 + MG
    a_base = 0.8
    F_wheel = m_total * a_base
    tau_w = F_wheel * R_WHEEL
    print(f"E9 m_total = {m_total:.1f} kg, F_wheel = {F_wheel:.4f} N, tau_w = {tau_w:.4f} N*m")

    # E10: Static gravity torques at q = [0, 0, 0]
    tau_g3 = MG * G * LG
    tau_g2 = M2 * G * L2 + MG * G * (L2 + LG)
    tau_g1 = M1 * G * L1 + M2 * G * (L1 + L2) + MG * G * (L1 + L2 + LG)
    print(f"E10 Static gravity torques: tau_g1 = {tau_g1:.4f}, tau_g2 = {tau_g2:.4f}, tau_g3 = {tau_g3:.4f} N*m")

    # E11: Elbow dynamic torque for q_ddot_2 = 1.5 rad/s^2
    I_22 = M2 * (L2**2) + MG * ((L2 + LG) ** 2)
    q_ddot_2 = 1.5
    tau_2 = I_22 * q_ddot_2 + tau_g2
    print(f"E11 I_22 = {I_22:.4f} kg*m^2, tau_2 = {tau_2:.4f} N*m")

    return [tau_g1, tau_g2, tau_g3], tau_2


def run_part4(J):
    print("\n=== Part 4: Grasping, Compliance, and Wrench Transmission ===")

    a_y = 2.0
    # E12: Dry slip edge
    Fn_min_dry = M_MILK * (G + a_y) / (2 * MU_DRY)
    print(f"E12 Dry F_n,min = {Fn_min_dry:.4f} N")

    # E13: Wall compliance and grip window
    Fn_max = K_OBJ * D_MAX
    d_min_dry = Fn_min_dry / K_OBJ
    w_min = W_MILK - 2 * D_MAX
    w_max = W_MILK - 2 * d_min_dry
    print(f"E13 F_n,max = {Fn_max:.4f} N -> Force corridor: [{Fn_min_dry:.4f}, {Fn_max:.4f}] N")
    print(f"    Indentation: [{d_min_dry*1000:.2f}, {D_MAX*1000:.2f}] mm -> w_grip: [{w_min*1000:.2f}, {w_max*1000:.2f}] mm")

    # E14: Wet carton
    Fn_min_wet = M_MILK * (G + a_y) / (2 * MU_WET)
    d_min_wet = Fn_min_wet / K_OBJ
    print(f"E14 Wet F_n,min = {Fn_min_wet:.4f} N (indentation = {d_min_wet*1000:.2f} mm > 30.0 mm) -> Cannot lift safely without crushing")

    # E15: Payload wrench to arm joints
    f_ext = np.array([0.0, -M_MILK * G, 0.0])
    delta_tau = -J.T @ f_ext
    print(f"E15 f_ext = {np.round(f_ext, 4)} N -> Delta_tau = {np.round(delta_tau, 4)} N*m")

    return Fn_min_dry, Fn_max, Fn_min_wet, delta_tau


def make_plots(q_e6, e8_data, tau_g, tau_2, Fn_min_dry, Fn_max, Fn_min_wet, delta_tau):
    fig, axes = plt.subplots(1, 3, figsize=(15.5, 4.8), dpi=160)

    # 1. Planar poses (E6 and E8)
    ax = axes[0]
    ax.add_patch(plt.Rectangle((X_TABLE, 0.0), 0.70, H_TABLE, color="#8B5A2B", alpha=0.22, label="Table"))
    ax.plot([X_TABLE, 1.95], [H_TABLE, H_TABLE], color="#6B4226", lw=2.5)
    ax.add_patch(
        plt.Rectangle(
            (X_MILK - W_MILK / 2, Y_MILK - H_MILK / 2),
            W_MILK,
            H_MILK,
            facecolor="#F4C542",
            edgecolor="#B8860B",
            lw=1.8,
            label="Carton (E6)",
        )
    )

    pts_e6 = get_link_points(0.55, *q_e6)
    ax.plot(*zip(*pts_e6), "-o", color="#1f77b4", lw=2.8, ms=6, label="E6 Grasp (x_base=0.55)")

    x_deep, y_deep, x_base_req, q1_e8, q2_e8, q3_e8 = e8_data
    pts_e8 = get_link_points(x_base_req, q1_e8, q2_e8, q3_e8)
    ax.plot(*zip(*pts_e8), "--s", color="#2ca02c", lw=2.2, ms=5.5, label="E8 Compensated (q2=-45 deg)")
    ax.plot(x_deep, y_deep, "r*", ms=11, label="E8 Deep Target")

    ax.axhline(0, color="black", lw=1.2)
    ax.set_xlim(0.2, 1.85)
    ax.set_ylim(-0.05, 1.15)
    ax.set_xlabel("World X [m]")
    ax.set_ylabel("World Y [m]")
    ax.set_title("Part 2: Planar Kinematics (E6 & E8)")
    ax.grid(True, linestyle="--", alpha=0.4)
    ax.legend(fontsize=8, loc="upper left")

    # 2. Grip-force corridor (E12-E14)
    ax = axes[1]
    ax.axhspan(Fn_min_dry, Fn_max, color="#2ca02c", alpha=0.22, label=f"Dry Safe Corridor [{Fn_min_dry:.2f}, {Fn_max:.1f}] N")
    ax.axhline(Fn_max, color="#d62728", ls="--", lw=2, label=f"Denting Limit F_max = {Fn_max:.1f} N")
    ax.bar(["Dry (mu=0.35)", "Wet (mu=0.18)"], [Fn_min_dry, Fn_min_wet], color=["#1f77b4", "#ff7f0e"], width=0.45, edgecolor="black", alpha=0.85)
    ax.text(0, Fn_min_dry + 0.8, f"{Fn_min_dry:.2f} N", ha="center", fontweight="bold")
    ax.text(1, Fn_min_wet + 0.8, f"{Fn_min_wet:.2f} N\n(Crushes)", ha="center", fontweight="bold", color="#b22222")
    ax.set_ylim(0, 42)
    ax.set_ylabel("Normal Force per Finger F_n [N]")
    ax.set_title("Part 4: Grip-Force Corridor (E12-E14)")
    ax.grid(True, axis="y", linestyle="--", alpha=0.4)
    ax.legend(fontsize=8, loc="upper left")

    # 3. Motor torques (E10, E11, E15)
    ax = axes[2]
    joints = ["Shoulder (q1)", "Elbow (q2)", "Wrist (q3)"]
    idx = np.arange(len(joints))
    w = 0.35
    ax.bar(idx - w / 2, tau_g, w, label="E10 Static Gravity g(0)", color="#4c72b0")
    ax.bar(idx + w / 2, delta_tau, w, label="E15 Carton Load -J^T f_ext", color="#dd8452")
    ax.plot(1 - w / 2, tau_2, "ro", ms=7, label=f"E11 Elbow Dyn ({tau_2:.2f} N*m)")
    for i, val in enumerate(tau_g):
        if i == 1:
            ax.text(i - w / 2, val - 2.2, f"{val:.2f}", ha="center", fontsize=8, color="white", fontweight="bold")
        else:
            ax.text(i - w / 2, val + 0.7, f"{val:.2f}", ha="center", fontsize=8)
    for i, val in enumerate(delta_tau):
        ax.text(i + w / 2, val + 0.7, f"{val:.2f}", ha="center", fontsize=8)

    ax.set_xticks(idx)
    ax.set_xticklabels(joints)
    ax.set_ylabel("Joint Torque [N*m]")
    ax.set_title("Parts 3 & 4: Motor Torques (E10, E11, E15)")
    ax.set_ylim(0, 40)
    ax.grid(True, axis="y", linestyle="--", alpha=0.4)
    ax.legend(fontsize=8, loc="upper right")

    plt.tight_layout()
    out_path = Path(__file__).resolve().parent / "assignment4_analysis.png"
    fig.savefig(out_path, bbox_inches="tight")
    plt.close(fig)
    print(f"\nSaved plot to: {out_path}")


if __name__ == "__main__":
    q_e6, J_e6, e8_data = run_part2()
    tau_g, tau_2 = run_part3()
    Fn_min_dry, Fn_max, Fn_min_wet, delta_tau = run_part4(J_e6)
    make_plots(q_e6, e8_data, tau_g, tau_2, Fn_min_dry, Fn_max, Fn_min_wet, delta_tau)
