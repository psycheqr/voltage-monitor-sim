import random
import time

NOMINAL_VOLTAGE = 220.0
TOLERANCE = 0.10  # +/- 10%

def check_phase_voltage(phase_name, voltage):
    low_limit = NOMINAL_VOLTAGE * (1 - TOLERANCE)
    high_limit = NOMINAL_VOLTAGE * (1 + TOLERANCE)

    if voltage == 0:
        return f"[{phase_name}] FAULT: Phase Failure (0V)"
    elif voltage < low_limit:
        return f"[{phase_name}] WARNING: Undervoltage ({voltage:.1f}V)"
    elif voltage > high_limit:
        return f"[{phase_name}] WARNING: Overvoltage ({voltage:.1f}V)"
    return f"[{phase_name}] OK ({voltage:.1f}V)"

if __name__ == "__main__":
    phases = ["Phase R", "Phase Y", "Phase B"]
    for _ in range(3):
        for phase in phases:
            simulated_v = random.choice([0.0, 185.0, 221.5, 219.0, 248.0])
            print(check_phase_voltage(phase, simulated_v))
        print("-" * 40)
        time.sleep(1)
