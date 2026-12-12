import numpy as np
from scipy.integrate import solve_ivp


def sir(t, y, beta, gamma, N):
    S, I, R = y
    dS = -beta * S * I / N
    dI = beta * S * I / N - gamma * I
    dR = gamma * I
    return dS, dI, dR


def solve_sir(initial, beta, gamma, t_end=1000.0):
    N = sum(initial)
    t_eval = np.arange(0.0, t_end + 0.1, 0.1)
    solution = solve_ivp( sir, (0.0, t_end), initial,args=(beta, gamma, N),
        t_eval=t_eval, rtol=1e-9, atol=1e-11,method="DOP853",)
    if not solution.success:
        raise RuntimeError(solution.message)

    S, I, R = solution.y
    total = S + I + R
    if np.max(np.abs(total - N)) > 1e-6:
        raise RuntimeError("Population conservation check failed")
    if np.min(solution.y) < -1e-8:
        raise RuntimeError("Nonnegativity check failed")

    return solution.t, S, I, R


def summary(I, R, initial_R=0.0):
    peak_index = int(np.argmax(I))
    peak = I[peak_index]
    peak_day = peak_index * 0.1

    below_one = np.where(I[peak_index:] < 1.0)[0]
    if below_one.size:
        duration_index = peak_index + int(below_one[0])
        duration = duration_index * 0.1 - peak_day
    else:
        duration = np.nan

    total_infections = R[-1] - initial_R
    return peak, peak_day, total_infections, duration

# this is how i decided to save the figures should work in collab too?
def save_figure(fig, name):
    from pathlib import Path
    folder = Path(__file__).resolve().parent / "figures"
    folder.mkdir(parents=True, exist_ok=True)
    fig.savefig(folder / f"{name}.png", dpi=300, bbox_inches="tight")
