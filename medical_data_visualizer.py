from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

# 1
df = pd.read_csv(Path(__file__).with_name("medical_examination.csv"))

# 2
height_m = df["height"] / 100
df["overweight"] = (df["weight"] / height_m.pow(2) > 25).astype(int)

# 3
for marker in ["cholesterol", "gluc"]:
    df[marker] = df[marker].gt(1).astype(int)


# 4
def draw_cat_plot():
    # 5
    features = ["active", "alco", "cholesterol", "gluc", "overweight", "smoke"]
    df_cat = pd.melt(df, id_vars="cardio", value_vars=features)

    # 6
    df_cat = df_cat.groupby(["cardio", "variable", "value"]).size().reset_index(name="total")

    # 7
    grid = sns.catplot(
        data=df_cat, x="variable", y="total", hue="value", col="cardio",
        kind="bar", order=features, hue_order=[0, 1], palette="tab10", errorbar=None,
    )

    # 8
    fig = grid.figure

    # 9
    fig.savefig('catplot.png')
    return fig


# 10
def draw_heat_map():
    # 11
    height_low, height_high = df["height"].quantile([0.025, 0.975])
    weight_low, weight_high = df["weight"].quantile([0.025, 0.975])
    df_heat = df.loc[
        df["ap_lo"].le(df["ap_hi"])
        & df["height"].between(height_low, height_high)
        & df["weight"].between(weight_low, weight_high)
    ]

    # 12
    corr = df_heat.corr(method="pearson")

    # 13
    mask = np.triu(np.ones_like(corr, dtype=bool))

    # 14
    fig, ax = plt.subplots(figsize=(11, 9), layout="constrained")

    # 15
    sns.heatmap(
        corr, mask=mask, ax=ax, cmap="vlag", center=0, annot=True, fmt=".1f",
        square=True, linewidths=0.5, cbar_kws={"shrink": 0.6},
    )

    # 16
    fig.savefig('heatmap.png')
    return fig
