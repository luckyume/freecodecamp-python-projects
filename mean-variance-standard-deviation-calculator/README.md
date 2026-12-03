# Mean-Variance-Standard Deviation Calculator

My solution to the [Mean-Variance-Standard Deviation Calculator](https://www.freecodecamp.org/learn/data-analysis-with-python/data-analysis-with-python-projects/mean-variance-standard-deviation-calculator) project from freeCodeCamp's Data Analysis with Python certification, built on the official boilerplate.

`calculate()` in `mean_var_std.py` turns a list of nine numbers into a 3 x 3 NumPy matrix and returns the mean, variance, standard deviation, max, min and sum for each column, each row and the whole matrix. A list that does not hold exactly nine numbers raises `ValueError("List must contain nine numbers.")`.

## Run

```bash
pip install -r requirements.txt
python main.py   # prints the result for `[0, 1, 2, 3, 4, 5, 6, 7, 8]`, then runs the unit tests in test_module.py
```
