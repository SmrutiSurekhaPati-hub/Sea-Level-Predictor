import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress


def draw_plot():
    # Import the data
    df = pd.read_csv("epa-sea-level.csv")

    # Create the scatter plot
    fig, ax = plt.subplots(figsize=(12, 6))

    ax.scatter(
        df["Year"],
        df["CSIRO Adjusted Sea Level"]
    )

    # First line of best fit using all available data
    slope, intercept, r_value, p_value, std_err = linregress(
        df["Year"],
        df["CSIRO Adjusted Sea Level"]
    )

    # Create years from the first year through 2050
    years = pd.Series(range(df["Year"].min(), 2051))

    ax.plot(
        years,
        slope * years + intercept
    )

    # Second line of best fit using data from 2000 onward
    df_recent = df[df["Year"] >= 2000]

    slope_recent, intercept_recent, r_value, p_value, std_err = linregress(
        df_recent["Year"],
        df_recent["CSIRO Adjusted Sea Level"]
    )

    # Create years from 2000 through 2050
    years_recent = pd.Series(range(2000, 2051))

    ax.plot(
        years_recent,
        slope_recent * years_recent + intercept_recent
    )

    # Labels and title
    ax.set_xlabel("Year")
    ax.set_ylabel("Sea Level (inches)")
    ax.set_title("Rise in Sea Level")

    # Save the figure
    fig.savefig("sea_level_plot.png")

    # Return the axes object
    return ax