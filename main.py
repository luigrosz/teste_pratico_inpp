import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.axes import Axes

COLS = ["temperatura_c", "nivel_rio_m", "ndvi"]
CSV_PATH = "dados_pantanal.csv"


def load_data(path: str) -> pd.DataFrame:
    return pd.read_csv(path, parse_dates=["data"], skipinitialspace=True)


def interpolate_data(df: pd.DataFrame) -> pd.DataFrame:
    missing = df[COLS].isnull()
    if missing.to_numpy().any():
        print("Valores ausentes detectados (interpolação linear aplicada):")
        for col in COLS:
            rows = df.index[missing[col]].tolist()
            if rows:
                dates = df.loc[rows, "data"].dt.strftime("%Y-%m-%d").tolist()
                print(f"  {col}: {dates}")
    else:
        print("Nenhum valor ausente encontrado.")

    df = df.copy()
    df[COLS] = df[COLS].interpolate(method="linear")
    return df


def print_stats(df: pd.DataFrame) -> None:
    medias = df[COLS].mean()
    print("\nMédias:")
    print(f"  Temperatura (°C): {medias['temperatura_c']:.2f}")
    print(f"  Nível do rio (m): {medias['nivel_rio_m']:.2f}")
    print(f"  NDVI:             {medias['ndvi']:.4f}")


def plot_temporal(ax: Axes, df: pd.DataFrame) -> None:
    df_norm = df[COLS].copy()
    for col in COLS:
        df_norm[col] = (df[col] - df[col].min()) / (df[col].max() - df[col].min())

    ax.plot(
        df["data"],
        df_norm["temperatura_c"],
        color="#d62728",
        marker="o",
        linewidth=2,
        markersize=5,
        label="Temperatura (°C)",
    )
    ax.plot(
        df["data"],
        df_norm["nivel_rio_m"],
        color="#1f77b4",
        marker="s",
        linewidth=2,
        markersize=5,
        label="Nível do Rio (m)",
    )
    ax.plot(
        df["data"],
        df_norm["ndvi"],
        color="#2ca02c",
        marker="^",
        linewidth=2,
        markersize=5,
        label="NDVI",
    )
    ax.set_title("Evolução Temporal (normalizado 0–1)")
    ax.set_ylabel("Valor normalizado")
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%d/%m"))
    ax.tick_params(axis="x", rotation=45)
    ax.legend()
    ax.grid(True, linestyle="--", alpha=0.5)


def plot_stat_bar(ax: Axes, df: pd.DataFrame, col: str, label: str) -> None:
    stat_labels = ["Mín", "Média", "Máx"]
    values = [df[col].min(), df[col].mean(), df[col].max()]
    bar_colors = ["#74b9ff", "#0984e3", "#2d3436"]

    bars = ax.bar(stat_labels, values, color=bar_colors, edgecolor="white", width=0.5)
    for bar, val in zip(bars, values):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height(),
            f"{val:.2f}",
            ha="center",
            va="bottom",
            fontsize=8,
        )
    ax.set_title(label, fontsize=9, fontweight="bold")
    ax.set_ylim(0, max(values) * 1.2)
    ax.grid(True, axis="y", linestyle="--", alpha=0.5)
    ax.tick_params(axis="both", labelsize=8)


def main() -> None:
    df_raw = load_data(CSV_PATH)
    df = interpolate_data(df_raw)
    print_stats(df)

    fig, axes = plt.subplots(1, 4, figsize=(16, 6))
    fig.suptitle(
        "Monitoramento Ambiental — Pantanal (Jan 2025)", fontsize=14, fontweight="bold"
    )

    plot_temporal(axes[0], df)
    plot_stat_bar(axes[1], df, "temperatura_c", "Temperatura (°C)")
    plot_stat_bar(axes[2], df, "nivel_rio_m", "Nível do Rio (m)")
    plot_stat_bar(axes[3], df, "ndvi", "NDVI")

    plt.tight_layout()
    plt.savefig("graficos_pantanal.png", dpi=150, bbox_inches="tight")
    print("\nGráficos salvos em graficos_pantanal.png")
    plt.show()


if __name__ == "__main__":
    main()
