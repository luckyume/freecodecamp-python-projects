# Sea Level Predictor

My solution to the [Sea Level Predictor](https://www.freecodecamp.org/learn/data-analysis-with-python/data-analysis-with-python-projects/sea-level-predictor) project from freeCodeCamp's Data Analysis with Python certification, built on the official boilerplate.

`sea_level_predictor.py` plots the EPA/CSIRO global average sea level change since 1880 as a scatter plot and uses `scipy.stats.linregress` for two lines of best fit, both extended to 2050: one from all the data and one from the year 2000 onwards. The steeper second line shows the rise speeding up. The chart is saved as `sea_level_plot.png`.

## Run

```bash
pip install -r requirements.txt
python main.py   # draws the chart, then runs the unit tests in test_module.py
```
