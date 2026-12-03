# Page View Time Series Visualizer

My solution to the [Page View Time Series Visualizer](https://www.freecodecamp.org/learn/data-analysis-with-python/data-analysis-with-python-projects/page-view-time-series-visualizer) project from freeCodeCamp's Data Analysis with Python certification, built on the official boilerplate.

`time_series_visualizer.py` loads the daily freeCodeCamp forum page views (May 2016 to December 2019), drops the top and bottom 2.5% of days, and draws:

- `line_plot.png`: daily page views over time
- `bar_plot.png`: average daily page views per month, grouped by year
- `box_plot.png`: year-wise (trend) and month-wise (seasonality) box plots

## Run

```bash
pip install -r requirements.txt
python main.py   # draws the three charts, then runs the unit tests in test_module.py
```

**Note:** `test_data_cleaning` calls `int()` on a one-element pandas Series. pandas 3.0 removed that (it raises `TypeError`), so run the tests with the pandas version from `requirements.txt` (or pandas 2.x). The cleaned data does have the expected 1238 rows.
