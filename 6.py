import random

def estimate_pi():
    try:
        N = int(input("How many random points to generate? ").strip())
    except ValueError:
        print("Invalid number.")
        return

    if N <= 0:
        print("N must be > 0")
        return

    inside = 0
    for _ in range(N):
        x = random.uniform(-1, 1)
        y = random.uniform(-1, 1)
        if x*x + y*y < 1:
            inside += 1

    pi_approx = 4 * inside / N
    print("Approximation of pi:", pi_approx)

estimate_pi()