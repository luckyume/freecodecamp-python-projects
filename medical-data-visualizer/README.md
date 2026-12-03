# Medical Data Visualizer

My solution to the [Medical Data Visualizer](https://www.freecodecamp.org/learn/data-analysis-with-python/data-analysis-with-python-projects/medical-data-visualizer) project from freeCodeCamp's Data Analysis with Python certification, built on the official boilerplate.

`medical_data_visualizer.py` adds an `overweight` column (BMI above 25), normalizes `cholesterol` and `gluc` so 0 is always good and 1 bad, then draws:

- `catplot.png`: counts of good/bad values for each lifestyle and health feature, split by `cardio`
- `heatmap.png`: the correlation matrix of the cleaned data (lower triangle only)

## Run

```bash
pip install -r requirements.txt
python main.py   # draws both charts, then runs the unit tests in test_module.py
```
