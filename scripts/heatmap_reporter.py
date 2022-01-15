"""Placeholder for the heatmap reporter mentioned in the notebooks."""

def sample_heatmap(rows=3):
    grid = [[(i + j) % 2 for j in range(7)] for i in range(rows)]
    for line in grid:
        print("".join(str(val) for val in line))

if __name__ == "__main__":
    print("Heatmap preview")
    sample_heatmap()
