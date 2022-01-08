"""Quick MVP script for checking thresholds."""

def compute_signal(prices):
    ret = []
    window = prices[-5:]
    median = sorted(window)[len(window)//2]
    for value in prices:
        offset = value - median
        ret.append(offset / median if median else 0)
    return ret

if __name__ == "__main__":
    sample = [1.02, 1.05, 1.01, 0.98, 1.12, 1.09, 1.13]
    print("Signal offsets:", compute_signal(sample))
