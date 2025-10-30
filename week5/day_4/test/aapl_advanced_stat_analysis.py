import os
import sys
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats, signal

# Optional candlestick plotting
try:
    import mplfinance as mpf  # type: ignore
    HAS_MPLFINANCE = True
except Exception:
    HAS_MPLFINANCE = False


def main():
    # Paths
    data_path = Path(r"c:\\Users\\admin\\Desktop\\GenAI & Machine Learning Bootcamp\\week5\\day_4\\Apple Stock Prices (1981 to 2023).csv")
    if not data_path.exists():
        print(f"ERROR: Data file not found at: {data_path}")
        sys.exit(1)

    out_dir = data_path.parent / "outputs"
    out_dir.mkdir(parents=True, exist_ok=True)

    # Styles
    plt.style.use('seaborn-v0_8')
    sns.set_context('talk')

    # 1) Data Loading and Exploration
    df = pd.read_csv(data_path, parse_dates=["Date"], dayfirst=True)
    # Normalize column names
    df.columns = [c.strip().title() for c in df.columns]
    expected = {"Date", "Open", "High", "Low", "Close", "Adj Close", "Volume"}
    missing = expected - set(df.columns)
    if missing:
        print(f"Warning: Missing columns -> {missing}")

    df = df.sort_values("Date").set_index("Date")
    # Ensure datetime index in case parsing failed for some rows
    if not np.issubdtype(df.index.dtype, np.datetime64):
        df.index = pd.to_datetime(df.index, dayfirst=True, errors="coerce")

    # Basic info
    print("\nHead:\n", df.head())
    print("\nTail:\n", df.tail())
    print("\nShape:", df.shape)
    print("\nDTypes:\n", df.dtypes)
    print("\nNull counts:\n", df.isna().sum())

    # Time series properties
    date_min, date_max = df.index.min(), df.index.max()
    freq = pd.infer_freq(df.index)
    print(f"\nDate range: {date_min.date()} to {date_max.date()}")
    print("Inferred frequency:", freq)

    # 2) Data Visualization
    # Close & Volume
    fig, ax1 = plt.subplots(figsize=(14, 5))
    ax1.plot(df.index, df["Close"], color="tab:blue", label="Close")
    ax1.set_ylabel("Close Price ($)")
    ax1.set_title("AAPL Close Price Over Time")

    ax2 = ax1.twinx()
    ax2.plot(df.index, df["Volume"], color="tab:orange", alpha=0.3, label="Volume")
    ax2.set_ylabel("Volume")
    lines1, labels1 = ax1.get_legend_handles_labels()
    lines2, labels2 = ax2.get_legend_handles_labels()
    ax1.legend(lines1 + lines2, labels1 + labels2, loc="upper left")
    fig.tight_layout()
    fig.savefig(out_dir / "close_and_volume.png", dpi=150)
    plt.close(fig)

    # Candlestick (last N sessions) if mplfinance available
    if HAS_MPLFINANCE:
        last_n = 200
        data_cdl = df[["Open", "High", "Low", "Close", "Volume"]].dropna().iloc[-last_n:]
        mpf.plot(data_cdl, type="candle", volume=True, mav=(20, 50), style="yahoo",
                 figsize=(14, 6), title=f"AAPL Candlestick (last {last_n} sessions)",
                 savefig=str(out_dir / "candlestick.png"))
    else:
        print("Note: mplfinance not installed. Skipping candlestick chart.")

    # 3) Statistical Analysis
    key_cols = [c for c in ["Open", "High", "Low", "Close", "Adj Close", "Volume"] if c in df.columns]
    desc = df[key_cols].describe().T
    desc.to_csv(out_dir / "summary_statistics.csv")
    print("\nSaved summary statistics to:", out_dir / "summary_statistics.csv")

    # Moving averages (pandas)
    for w in [20, 50, 200]:
        df[f"MA_{w}"] = df["Close"].rolling(window=w, min_periods=max(1, w // 2)).mean()

    fig, ax = plt.subplots(figsize=(14, 5))
    ax.plot(df.index, df["Close"], label="Close", alpha=0.7)
    if "Ma_20" in [c.title() for c in df.columns]:  # not used, just safe-check
        pass
    ax.plot(df.index, df["MA_20"], label="MA 20")
    ax.plot(df.index, df["MA_50"], label="MA 50")
    ax.plot(df.index, df["MA_200"], label="MA 200")
    ax.set_title("Close with Moving Averages")
    ax.set_ylabel("Price ($)")
    ax.legend()
    fig.tight_layout()
    fig.savefig(out_dir / "close_with_mas.png", dpi=150)
    plt.close(fig)

    # 4) Hypothesis Testing
    years = sorted(list(set(df.index.year)))
    if len(years) >= 2:
        year_a, year_b = years[0], years[-1]
        a = df[df.index.year == year_a]["Close"].dropna()
        b = df[df.index.year == year_b]["Close"].dropna()
        t_stat, p_val = stats.ttest_ind(a, b, equal_var=False)
        print(f"\nCompare Close means: {year_a} vs {year_b}")
        print(f"Mean({year_a})={a.mean():.2f}, Mean({year_b})={b.mean():.2f}")
        print(f"T-statistic={t_stat:.3f}, p-value={p_val:.3e}")
    else:
        print("\nNot enough years to compare Close means.")

    # Daily returns & normality
    df["Return"] = df["Close"].pct_change()
    returns = df["Return"].dropna()

    fig, ax = plt.subplots(1, 2, figsize=(14, 4))
    sns.histplot(returns, bins=100, kde=True, ax=ax[0])
    ax[0].set_title("Distribution of Daily Returns")
    stats.probplot(returns, dist="norm", plot=ax[1])
    ax[1].set_title("QQ-plot of Daily Returns")
    fig.tight_layout()
    fig.savefig(out_dir / "returns_distribution_and_qq.png", dpi=150)
    plt.close(fig)

    k2, p_norm = stats.normaltest(returns.values)
    print(f"\nNormality test (D'Agostino): statistic={k2:.3f}, p-value={p_norm:.3e}")
    sample = returns.sample(min(5000, len(returns)), random_state=42)
    w, p_shapiro = stats.shapiro(sample.values)
    print(f"Shapiro-Wilk (sample): W={w:.3f}, p-value={p_shapiro:.3e}")

    # 5) Advanced Statistical Techniques (Bonus)
    # NumPy convolution-based moving average (same-length via 'same')
    window = 50
    kernel = np.ones(window) / window
    ma_conv = np.convolve(df["Close"].fillna(method="ffill").values, kernel, mode="same")
    df["MA_conv_50"] = ma_conv

    # Rolling correlation between MA(close) and Volume MA
    df["Vol_MA_50"] = df["Volume"].rolling(50, min_periods=25).mean()
    df["Corr_MA_Close_Vol"] = df["MA_conv_50"].rolling(100).corr(df["Vol_MA_50"])  # may start as NaN

    fig, ax = plt.subplots(figsize=(14, 4))
    ax.plot(df.index, df["Corr_MA_Close_Vol"], label="Rolling Corr (MA Close vs MA Vol)", color="tab:green")
    ax.axhline(0, color="black", lw=1)
    ax.set_title("Rolling Correlation: MA(Close, 50) vs MA(Volume, 50)")
    ax.legend()
    fig.tight_layout()
    fig.savefig(out_dir / "rolling_corr_ma_close_vs_vol.png", dpi=150)
    plt.close(fig)

    # SciPy signal smoothing: Savitzky-Golay on Close
    win_len = 51 if len(df) > 51 else max(5, (len(df) // 2) * 2 + 1)
    close_interp = df["Close"].interpolate().values
    try:
        sg_close = signal.savgol_filter(close_interp, window_length=win_len, polyorder=3)
    except ValueError:
        # In very small datasets, fallback to simple moving average
        sg_close = pd.Series(close_interp).rolling(5, min_periods=1).mean().values
    df["Close_sg"] = sg_close

    fig, ax = plt.subplots(figsize=(14, 5))
    ax.plot(df.index, df["Close"], alpha=0.4, label="Close")
    ax.plot(df.index, df["Close_sg"], label="Savitzky-Golay Smoothed", color="tab:red")
    ax.set_title("Signal Smoothing on Close (Savitzky-Golay)")
    ax.legend()
    fig.tight_layout()
    fig.savefig(out_dir / "close_savgol_smoothed.png", dpi=150)
    plt.close(fig)

    # Cross-correlation between smoothed close and volume MA to explore lead/lag
    x = pd.Series(df["Close_sg"]).dropna()
    y = pd.Series(df["Vol_MA_50"]).dropna()
    xy = pd.concat([x, y], axis=1).dropna()
    if len(xy) > 5:
        xv = xy.iloc[:, 0] - xy.iloc[:, 0].mean()
        yv = xy.iloc[:, 1] - xy.iloc[:, 1].mean()
        ccf = signal.correlate(xv, yv, mode="full")
        lags = signal.correlation_lags(len(xv), len(yv), mode="full")
        lag_at_max = int(lags[np.argmax(ccf)])

        fig, ax = plt.subplots(figsize=(14, 4))
        ax.plot(lags, ccf)
        ax.axvline(0, color="k", lw=1)
        ax.set_title(f"Cross-correlation (lag at max={lag_at_max})")
        ax.set_xlabel("Lag (days)")
        fig.tight_layout()
        fig.savefig(out_dir / "cross_correlation_close_sg_vs_vol_ma.png", dpi=150)
        plt.close(fig)
    else:
        print("Not enough overlapping data for cross-correlation plot.")

    # Correlation matrix of key metrics
    corr_cols = [c for c in ["Close", "MA_50", "MA_200", "Volume", "Vol_MA_50"] if c in df.columns]
    corr = df[corr_cols].dropna().corr()
    plt.figure(figsize=(8, 6))
    sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", square=True)
    plt.title("Correlation Matrix of Key Metrics")
    plt.tight_layout()
    plt.savefig(out_dir / "correlation_matrix.png", dpi=150)
    plt.close()

    # Persist selected outputs
    df_out = df[[c for c in [
        "Close", "MA_20", "MA_50", "MA_200", "Return", "MA_conv_50", "Vol_MA_50", "Corr_MA_Close_Vol", "Close_sg"
    ] if c in df.columns]]
    df_out.to_csv(out_dir / "derived_features.csv")
    print("\nSaved derived features to:", out_dir / "derived_features.csv")

    print("\nAll figures saved to:", out_dir)


if __name__ == "__main__":
    main()
