
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
from matplotlib.patches import FancyArrowPatch

#problem-1
def fibonacci_crn(start_a, start_b, steps=12, verbose=True):
    """
    Simulate Fibonacci iteration using CRN-style discrete steps.
    A = current, B = previous.
    Returns list of (step, A, B) tuples.
    """
    A = float(start_a)
    B = float(start_b)
    history = [(0, A, B)]

    if verbose:
        print(f"  Step  0 :  A = {A:>10.0f},  B = {B:>10.0f}")

    for step in range(1, steps + 1):
        # CRN reaction: T = A + B (new Fibonacci), new_B = A
        T   = A + B     # sum reaction
        B   = A         # shift: old A becomes new B
        A   = T         # new A = sum
        history.append((step, A, B))
        if verbose:
            print(f"  Step {step:2d} :  A = {A:>10.0f},  B = {B:>10.0f}")

    return history


def run_problem1():
    print("=" * 60)
    print("PROBLEM 1: Fibonacci CRN Simulation (12 steps)")
    print("=" * 60)

    # Case 1: starting values 0, 1
    print("\n--- Starting values: F(0)=0, F(1)=1 ---")
    hist1 = fibonacci_crn(start_a=1, start_b=0, steps=12)
    final_a1 = hist1[-1][1]
    print(f"\n  Result after 12 steps: A = {final_a1:.0f}  (expected 144)")

    # Case 2: starting values 3, 7
    print("\n--- Starting values: F(0)=3, F(1)=7 ---")
    hist2 = fibonacci_crn(start_a=7, start_b=3, steps=12)
    final_a2 = hist2[-1][1]
    print(f"\n  Result after 12 steps: A = {final_a2:.0f}")

    return hist1, hist2

#problem-2

def biquad_crn(inputs, verbose=True):
    """
    Simulate the biquad filter using CRN-derived difference equations.
    
    State variables mapped to CRN species:
      w1 = B1 concentration = W(n-1)
      w2 = B2 concentration = W(n-2)
    
    Each cycle:
      A  = X + (1/8)*B1_prev + (1/8)*B2_prev   [sum at first adder = W(n)]
      F  = (1/8) * A                             [scaled A to output]
      C  = (1/8) * B1                            [B1 tapped to output]
      E  = (1/8) * B2                            [B2 tapped to output]
      Y  = F + C + E = (1/8)(A + B1 + B2)
      
      Then delay chains shift:
        new B2 = (1/8) * B1   [R2->G2->B2 delay of (1/8)*W(n-1)]
        new B1 = (1/8) * A    [R1->G1->B1 delay of (1/8)*W(n)]
    
    Wait — re-reading Figure 2 carefully:
      The delay chains store scaled versions.
      Let's track W(n-1) and W(n-2) directly (unscaled),
      and apply the 1/8 when reading them.
    """
    # State: W_prev1 = W(n-1), W_prev2 = W(n-2)
    W_prev1 = 0.0   # B1 chain holds W(n-1)
    W_prev2 = 0.0   # B2 chain holds W(n-2)

    results = []

    if verbose:
        print(f"\n  {'Cycle':>5}  {'X':>6}  {'W(n)':>10}  {'W(n-1)':>10}  {'W(n-2)':>10}  {'Y(n)':>10}")
        print("  " + "-" * 58)

    for i, x in enumerate(inputs):
        # CRN Group (I): sum at first adder
        # A = X + (1/8)*B1 + (1/8)*B2
        A = x + (1/8) * W_prev1 + (1/8) * W_prev2  # = W(n)

        # CRN Group output reactions:
        # F = (1/8)*A,  C = (1/8)*B1,  E = (1/8)*B2
        F = (1/8) * A
        C = (1/8) * W_prev1
        E = (1/8) * W_prev2

        # Output Y = F + C + E
        Y = F + C + E   # = (1/8)*(W(n) + W(n-1) + W(n-2))

        results.append({
            'cycle': i + 1,
            'X':     x,
            'W':     A,
            'W_1':   W_prev1,
            'W_2':   W_prev2,
            'F':     F,
            'C':     C,
            'E':     E,
            'Y':     Y
        })

        if verbose:
            print(f"  {i+1:>5}  {x:>6.1f}  {A:>10.4f}  {W_prev1:>10.4f}  {W_prev2:>10.4f}  {Y:>10.4f}")

        # Shift delay chains (simulate "sampling" Y and advancing state)
        W_prev2 = W_prev1
        W_prev1 = A

    return results


def run_problem2():
    print("\n" + "=" * 60)
    print("PROBLEM 2: Biquad Filter CRN Simulation")
    print("=" * 60)
    print("\nInputs: X = [100, 5, 500, 20, 250]")

    inputs = [100, 5, 500, 20, 250]
    results = biquad_crn(inputs, verbose=True)

    print("\n  Summary of Y outputs:")
    print("  " + "-" * 30)
    for r in results:
        print(f"    Cycle {r['cycle']}: Y = {r['Y']:.4f}")

    return results


# ─────────────────────────────────────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    # Problem 1
    hist1, hist2 = run_problem1()

    # Problem 2
    biquad_results = run_problem2()

    print("\nDone.")
