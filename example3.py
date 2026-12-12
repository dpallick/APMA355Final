import sys
from pathlib import Path

import matplotlib.pyplot as plt

sys.path.insert(0, str(Path(__file__).resolve().parent))
from sir import save_figure, solve_sir, summary


N = 10000
beta = 0.4
gamma = 0.2
scenarios = {
    "0% vaccinated": (9990.0, 10.0, 0.0),
    "30% vaccinated": (6990.0, 10.0, 3000.0),
    "60% vaccinated": (3990.0, 10.0, 6000.0),
}
colors = ["#1f77b4", "#d62728", "#2ca02c"]
vaccination_levels = [0.0, 0.30, 0.60]

fig, ax = plt.subplots(figsize=(8, 5))

results_path = Path(__file__).resolve().parent / "results.txt"
with results_path.open("a", encoding="utf-8") as file:
    file.write("\nExample 3: Vaccination\n")

    for (name, initial), vaccinated, color in zip(scenarios.items(), vaccination_levels, colors):
        T, S, I, R = solve_sir(initial, beta, gamma)
        peak, peak_day, total_infections, _ = summary(I, R, initial_R=initial[2])
        effective_reproduction = (beta / gamma) * (initial[0] / N)

        ax.plot(T, I, label=name, color=color)
        file.write(f"{name}: effective initial R = {effective_reproduction:.6f}\n")
        file.write(f"  Peak infections = {peak:.6f}\n")
        file.write(f"  Peak day = {peak_day:.1f}\n")
        file.write(f"  Total infections excluding vaccinated = {total_infections:.6f}\n")

        print(name)
        print(f"Effective initial R = {effective_reproduction:.6f}")
        print(f"Peak infections = {peak:.6f}")
        print(f"Peak day = {peak_day:.1f}")
        print(f"Total infections excluding vaccinated = {total_infections:.6f}")

    theoretical_threshold = 1.0 - gamma / beta
    file.write(f"Theoretical vaccination threshold = {theoretical_threshold:.6f} ({theoretical_threshold * 100:.1f}%)\n")

print(f"Theoretical vaccination threshold = {theoretical_threshold:.6f} ({theoretical_threshold * 100:.1f}%)")

ax.set_xlabel("Time (days)")
ax.set_ylabel("Infected population")
ax.set_title("Example 3: Vaccination")
ax.legend()
ax.grid(True, alpha=0.3)
fig.tight_layout()
save_figure(fig, "example3_vaccination")
