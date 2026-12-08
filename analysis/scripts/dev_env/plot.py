from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


DATA_DIR = Path(__file__).resolve().parents[2] / "data"

file1 = pd.read_csv(DATA_DIR / "beacon_5s.csv", skiprows=6)
plt.figure()
plt.plot(file1["Curr avg 1"][50000:])

file2 = pd.read_csv(DATA_DIR / "beacon_10s.csv", skiprows=6)
plt.figure()
plt.plot(file2["Curr avg 1"][50000:])
plt.show()
