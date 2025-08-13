# analysis.py — Marimo reactive notebook
# Email (as required): 24f3004935@ds.study.iitm.ac.in
#
# This notebook demonstrates relationships between variables in a synthetic dataset.
# It includes:
#  - At least two cells with variable dependencies
#  - An interactive slider widget
#  - Dynamic markdown that updates with widget state
#  - Comments explaining data flow between cells

import marimo as mo

app = mo.App()

# --- Cell 1: Imports ---------------------------------------------------------
# Exports: np, pd, plt
@app.cell
def _(mo=mo):
    import numpy as np
    import pandas as pd
    import matplotlib.pyplot as plt
    # Display a tiny note so the cell renders something
    mo.md("**Imports loaded.** Numpy, Pandas, Matplotlib are ready.")
    return np, pd, plt


# --- Cell 2: Interactive controls (widgets) ---------------------------------
# Exports: slope, noise, npoints
# This cell creates UI widgets. Downstream cells depend on these widget values.
@app.cell
def _(mo=mo):
    slope = mo.ui.slider(0.1, 5.0, value=1.5, step=0.1, label="Slope a")
    noise = mo.ui.slider(0.0, 3.0, value=0.5, step=0.1, label="Noise σ")
    npoints = mo.ui.slider(20, 500, value=120, step=10, label="Number of points")
    mo.hstack([slope, noise, npoints])
    return slope, noise, npoints


# --- Cell 3: Generate dataset based on widget state -------------------------
# Depends on: np, pd (from Cell 1) and slope, noise, npoints (from Cell 2)
# Exports: df, x, y
@app.cell
def _(np, pd, slope, noise, npoints, mo=mo):
    rng = np.random.default_rng(7)
    x = np.linspace(0, 10, npoints.value)
    y = slope.value * x + rng.normal(scale=noise.value, size=len(x))
    df = pd.DataFrame({"x": x, "y": y})
    # Dynamic note about the generated data
    mo.md(f"**Generated dataset** with `a` = {slope.value:.2f}, noise σ = {noise.value:.2f}, n = {npoints.value}.")
    df.head()
    return df, x, y


# --- Cell 4: Summary metrics & dynamic Markdown -----------------------------
# Depends on: df (from Cell 3)
# Exports: corr
@app.cell
def _(df, mo=mo):
    # Pearson correlation between x and y communicates strength of linear relationship
    corr = df["x"].corr(df["y"])
    strength = "strong" if abs(corr) >= 0.8 else ("moderate" if abs(corr) >= 0.5 else "weak")
    mo.md(f"""
### Relationship summary
- **Pearson r** = `{corr:.3f}` → {strength} linear relationship between *x* and *y*.
- Larger noise lowers |r|, larger slope does **not** affect r but increases the spread of y.
""")
    return corr


# --- Cell 5: Visualization ---------------------------------------------------
# Depends on: x, y (from Cell 3) and plt (from Cell 1)
@app.cell
def _(plt, x, y):
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.scatter(x, y, s=18)
    ax.set_title("Scatter plot of y vs x")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    fig  # returning the figure displays it in Marimo


# --- Cell 6: Notes about data flow (documentation comments rendered as Markdown)
@app.cell
def _(mo=mo):
    mo.md(r"""
> **Data flow between cells**
> 1. **Cell 1** defines imports: `np`, `pd`, `plt`.
> 2. **Cell 2** defines widgets: `slope`, `noise`, `npoints` (interactive slider controls).
> 3. **Cell 3** uses those to generate a dataset → exports `df`, `x`, `y`.
> 4. **Cell 4** consumes `df` to compute correlation and renders **dynamic Markdown**.
> 5. **Cell 5** consumes `x`, `y` and renders a scatter plot.
> 
> Change the sliders to see Cells 3–5 update automatically.
""")


# Run with:  marimo run analysis.py
if __name__ == "__main__":
    app.run()
