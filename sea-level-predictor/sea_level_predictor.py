import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress


def fit_line(data, start_year, end_year=2050):
    """Fit sea level against year and return (years, predicted levels) up to end_year."""
    fit = linregress(data['Year'], data['CSIRO Adjusted Sea Level'])
    years = pd.Series(range(start_year, end_year + 1))
    return years, fit.slope * years + fit.intercept


def draw_plot():
    # Read data from file
    df = pd.read_csv('epa-sea-level.csv')

    # Create scatter plot
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.scatter(df['Year'], df['CSIRO Adjusted Sea Level'], s=12, label='Measured (CSIRO)')

    # Create first line of best fit
    # Uses every year in the dataset (1880 onwards)
    years_all, levels_all = fit_line(df, df['Year'].min())
    ax.plot(years_all, levels_all, color='tab:red', label='Trend since 1880')

    # Create second line of best fit
    # Uses only the years from 2000 to the most recent year
    recent = df[df['Year'] >= 2000]
    years_recent, levels_recent = fit_line(recent, 2000)
    ax.plot(years_recent, levels_recent, color='tab:green', label='Trend since 2000')

    # Add labels and title
    ax.set_xlabel('Year')
    ax.set_ylabel('Sea Level (inches)')
    ax.set_title('Rise in Sea Level')
    ax.legend()


    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()
