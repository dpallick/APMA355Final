import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from sir import save_figure, solve_sir, summary


N = 10000
initial = (9990.0, 10.0, 0.0)
beta = 0.4
gamma = 0.2

T, S, I, R = solve_sir(initial, beta, gamma)
peak, peak_day, total_infections, _ = summary(I, R)
reproduction_number = beta / gamma

S_peak = gamma * N / beta
R_peak = initial[2] + (gamma * N / beta) * np.log(initial[0] / S_peak)
analytical_peak = N - S_peak - R_peak

fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(T, S, label="Susceptible", color="#1f77b4")
ax.plot(T, I, label="Infected", color="#d62728")
ax.plot(T, R, label="Recovered", color="#2ca02c")
ax.set_xlabel("Time (days)")
ax.set_ylabel("Population")
ax.set_title("Example 1: Basic SIR Outbreak")
ax.legend()
ax.grid(True, alpha=0.3)
fig.tight_layout()
save_figure(fig, "example1_sir")

results_path = Path(__file__).resolve().parent / "results.txt"
with results_path.open("w", encoding="utf-8") as file:
    file.write("Example 1: Basic Outbreak\n")
    file.write(f"R0 = {reproduction_number:.6f}\n")
    file.write(f"Peak infected population (numerical) = {peak:.6f}\n")
    file.write(f"Peak infected population (analytical) = {analytical_peak:.6f}\n")
    file.write(f"Day of peak infection = {peak_day:.1f}\n")
    file.write(f"Total infections = {total_infections:.6f}\n")

print("Example 1")
print(f"R0 = {reproduction_number:.6f}")
print(f"Peak infected population (numerical) = {peak:.6f}")
print(f"Peak infected population (analytical) = {analytical_peak:.6f}")
print(f"Day of peak infection = {peak_day:.1f}")
print(f"Total infections = {total_infections:.6f}")
