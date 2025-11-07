import numpy as np
import matplotlib.pyplot as plt

def plot_time_series(x_axis, y_axis, label, title):
    plt.figure(figsize=(14, 6))
    plt.plot(x_axis, y_axis, color='blue', label=label)
    plt.title(title)
    plt.grid(True)
    plt.legend()
    plt.show()