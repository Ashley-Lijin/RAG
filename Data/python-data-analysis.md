# Python for Data Analysis

Python became a default language for working with tables, time series, and files of records. The draw is an interactive workflow: load data, reshape it, plot it, and export a result, without a separate compile step.

## The core stack

- **NumPy** stores n-dimensional numeric arrays and runs vectorized operations in compiled code.
- **pandas** puts labels on tabular data. A `DataFrame` is columns of values with a row index.
- **Polars** is a newer dataframe library built on Apache Arrow. It is often faster and stricter about types.
- **PyArrow** shares columnar memory between tools.
- **Matplotlib** draws static figures. **Seaborn** adds statistical defaults on top. **Altair** and **Plotly** cover declarative and interactive charts.

Jupyter notebooks and similar environments (JupyterLab, VS Code, marimo) mix code, plots, and notes. Notebooks are excellent for exploration. Promote finished logic into modules and test it once the question is settled.

## A typical reshape

```python
import pandas as pd

df = pd.read_csv("orders.csv", parse_dates=["created_at"])
monthly = (
    df.dropna(subset=["amount"])
      .assign(month=lambda frame: frame["created_at"].dt.to_period("M"))
      .groupby("month", as_index=False)["amount"]
      .sum()
)
monthly.to_parquet("monthly_amount.parquet")
```

Prefer Parquet or Arrow over CSV once the data leaves the interchange step. They keep types and compress well. CSV remains the right format when a human or a foreign system must read the file.

## Habits that keep analysis correct

- Check shape, dtypes, and null counts immediately after load. Silent object columns often mean mixed types.
- Watch for duplicate keys before a merge. A many-to-many join multiplies rows.
- Be explicit about time zones before resampling.
- Avoid chained assignment that pandas may or may not write back. Assign with `.loc` or build a new frame.
- Sample huge files while you design the query, then run the full pass.

## From notebook to job

Scheduled analysis belongs in a script or a pipeline tool, with inputs, outputs, and a pinned environment. Record the library versions. A plot that cannot be regenerated is a claim without a method.

Python analysis code calls into C, C++, and Rust under the hood. The Python layer should stay in vectorized dataframe or array operations. Row-by-row Python loops over millions of records are the usual reason a job is slow. When a loop is unavoidable, consider Polars expressions, a NumPy rewrite, or Numba.
