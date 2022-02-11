"""Mini script to sample pulse from synthetic data."""

from statistics import mean


def pulse_strength(samples):
    base = mean(samples) if samples else 0
    return [value - base for value in samples]

if __name__ == "__main__":
    weekly = [72, 74, 71, 68, 75, 73, 76]
    print("Pulse deviations:", pulse_strength(weekly))
