import calendar

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from pandas.plotting import register_matplotlib_converters
register_matplotlib_converters()

# Import data (Make sure to parse dates. Consider setting index column to 'date'.)
df = pd.read_csv('fcc-forum-pageviews.csv', parse_dates=['date'], index_col='date')

# Clean data
# Drop the days in the top 2.5% and bottom 2.5% of page views
low, high = df['value'].quantile([0.025, 0.975])
df = df[(df['value'] >= low) & (df['value'] <= high)]

MONTH_NAMES = list(calendar.month_name)[1:]   # 'January' ... 'December'
MONTH_ABBRS = list(calendar.month_abbr)[1:]   # 'Jan' ... 'Dec'


def draw_line_plot():
    # Draw line plot
    df_line = df.copy()

    fig, ax = plt.subplots(figsize=(16, 5))
    ax.plot(df_line.index, df_line['value'], color='tab:red', linewidth=1)
    ax.set_title('Daily freeCodeCamp Forum Page Views 5/2016-12/2019')
    ax.set_xlabel('Date')
    ax.set_ylabel('Page Views')

    # Save image and return fig (don't change this part)
    fig.savefig('line_plot.png')
    return fig


def draw_bar_plot():
    # Copy and modify data for monthly bar plot
    df_bar = df.copy()
    df_bar['year'] = df_bar.index.year
    df_bar['month'] = df_bar.index.month

    # One row per year, one column per month, holding the average daily views
    df_bar = (
        df_bar.groupby(['year', 'month'])['value']
        .mean()
        .unstack()
        .reindex(columns=range(1, 13))
    )
    df_bar.columns = MONTH_NAMES

    # Draw bar plot
    fig, ax = plt.subplots(figsize=(8, 7))
    df_bar.plot(kind='bar', ax=ax)
    ax.set_xlabel('Years')
    ax.set_ylabel('Average Page Views')
    ax.legend(title='Months')

    # Save image and return fig (don't change this part)
    fig.savefig('bar_plot.png')
    return fig


def draw_box_plot():
    # Prepare data for box plots (this part is done!)
    df_box = df.copy()
    df_box.reset_index(inplace=True)
    df_box['year'] = [d.year for d in df_box.date]
    df_box['month'] = [d.strftime('%b') for d in df_box.date]

    # Draw box plots (using Seaborn)
    fig, (ax_year, ax_month) = plt.subplots(1, 2, figsize=(20, 7))

    sns.boxplot(data=df_box, x='year', y='value', hue='year',
                palette='tab10', legend=False, fliersize=2, ax=ax_year)
    ax_year.set_title('Year-wise Box Plot (Trend)')
    ax_year.set_xlabel('Year')
    ax_year.set_ylabel('Page Views')

    sns.boxplot(data=df_box, x='month', y='value', hue='month',
                order=MONTH_ABBRS, hue_order=MONTH_ABBRS,
                palette='husl', legend=False, fliersize=2, ax=ax_month)
    ax_month.set_title('Month-wise Box Plot (Seasonality)')
    ax_month.set_xlabel('Month')
    ax_month.set_ylabel('Page Views')

    # Save image and return fig (don't change this part)
    fig.savefig('box_plot.png')
    return fig
