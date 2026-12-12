import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from sir import save_figure, solve_sir, summary


N = 10000
initial = (9990.0, 10.0, 0.0)
scenarios = {
    "Baseline": (0.4, 0.2),
    "Higher transmission": (0.6, 0.2),
    "Faster recovery": (0.4, 0.4),
    "Slower recovery": (0.4, 0.1),
}
colors = ["#1f77b4", "#d62728", "#2ca02c", "#9467bd"]

fig, ax = plt.subplots(figsize=(8, 5))
lines = []

results_path = Path(__file__).resolve().parent / "results.txt"
with results_path.open("a", encoding="utf-8") as file:
    file.write("\nExample 2: Changing Disease Parameters\n")

    for (name, (beta, gamma)), color in zip(scenarios.items(), colors):
        T, S, I, R = solve_sir(initial, beta, gamma)
        peak, peak_day, total_infections, duration = summary(I, R)
        reproduction_number = beta / gamma

        S_peak = gamma * N / beta
        R_peak = (gamma * N / beta) * np.log(initial[0] / S_peak)
        analytical_peak = N - S_peak - R_peak

        ax.plot(T, I, label=name, color=color)
        file.write(f"{name}: beta={beta:.1f}, gamma={gamma:.1f}\n")
        file.write(f"  R0 = {reproduction_number:.6f}\n")
        file.write(f"  Peak infections (numerical) = {peak:.6f}\n")
        file.write(f"  Peak infections (analytical) = {analytical_peak:.6f}\n")
        file.write(f"  Peak day = {peak_day:.1f}\n")
        file.write(f"  Total infections = {total_infections:.6f}\n")
        file.write(f"  Outbreak duration after peak = {duration:.1f} days\n")

        print(name)
        print(f"R0 = {reproduction_number:.6f}")
        print(f"Peak infections (numerical) = {peak:.6f}")
        print(f"Peak infections (analytical) = {analytical_peak:.6f}")
        print(f"Peak day = {peak_day:.1f}")
        print(f"Total infections = {total_infections:.6f}")
        print(f"Outbreak duration after peak = {duration:.1f} days")

ax.set_xlabel("Time (days)")
ax.set_ylabel("Infected population")
ax.set_title("Example 2: Changing Disease Parameters")
ax.legend()
ax.grid(True, alpha=0.3)
fig.tight_layout()
save_figure(fig, "example2_infection_curves")
