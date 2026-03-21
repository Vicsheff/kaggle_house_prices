import marimo

__generated_with = "0.21.1"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    import pandas as pd
    import plotly.express as px

    return mo, pd, px


@app.cell
def _(mo):
    sample_size = mo.ui.slider(start=10, stop=100, step=10, value=50, label="Количество строк")

    sample_size
    return (sample_size,)


@app.cell
def _(mo, pd, px, sample_size):
    df = pd.DataFrame({
        "Возраст": [20 + i % 30 for i in range(sample_size.value)],
        "Зарплата": [50000 + (i * 1000) for i in range(sample_size.value)]
    })

    fig = px.scatter(df, x="Возраст", y="Зарплата", title=f"График для {sample_size.value} человек")

    mo.vstack([
        fig,
        mo.ui.table(df, selection="single")
    ])
    return


if __name__ == "__main__":
    app.run()
