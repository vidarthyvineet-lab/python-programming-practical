# Name: VINEET VIDYARTHI
# ERP / Roll Number: 11679
# Section: 3A
# Unit: 4 - File Handling & Introduction to NumPy
# Question Number: 4.3

import numpy as np
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent


def main():
    print("NUMPY NUMERICAL WEATHER / SALES MATRIX ANALYZER")
    rng = np.random.default_rng(11679)  # fixed seed gives repeatable results

    # Create 120 values for 30 days × 4 stores/cities.
    values_1d = rng.integers(100, 501, size=120).astype(float)
    values_1d[[7, 46, 91]] = np.nan  # sample invalid/missing measurements
    matrix = values_1d.reshape(30, 4)
    weekly_view = matrix.reshape(3, 10, 4)

    print("1D array shape:", values_1d.shape)
    print("30-day matrix shape:", matrix.shape)
    print("Weekly view shape:", weekly_view.shape)
    print("\nFirst 5 days (raw matrix):\n", matrix[:5])

    row_sum = np.nansum(matrix, axis=1)
    row_mean = np.nanmean(matrix, axis=1)
    row_std = np.nanstd(matrix, axis=1)
    row_argmax = np.nanargmax(np.where(np.isnan(matrix), -np.inf, matrix), axis=1)
    column_sum = np.nansum(matrix, axis=0)
    column_mean = np.nanmean(matrix, axis=0)
    column_std = np.nanstd(matrix, axis=0)
    column_argmax = np.nanargmax(np.where(np.isnan(matrix), -np.inf, matrix), axis=0)

    print("\nDaily row-wise totals (first 10):", np.round(row_sum[:10], 2))
    print("Daily row-wise means (first 10):", np.round(row_mean[:10], 2))
    print("Daily row-wise standard deviation (first 10):", np.round(row_std[:10], 2))
    print("Maximum-value store index for each day (first 10, 0-based):", row_argmax[:10])
    print("Store-wise totals:", np.round(column_sum, 2))
    print("Store-wise means:", np.round(column_mean, 2))
    print("Store-wise standard deviation:", np.round(column_std, 2))
    print("Maximum-value day index for each store (0-based):", column_argmax)

    print("\nWeek 2, Store 3 values:", weekly_view[1, :, 2])
    print("Days 5-9, all stores:\n", matrix[4:9, :])

    valid_values = matrix[~np.isnan(matrix)]
    percentile_90 = np.percentile(valid_values, 90)
    outliers = matrix[matrix > percentile_90]  # boolean indexing
    print(f"\n90th percentile: {percentile_90:.2f}")
    print("Outlier values above 90th percentile:", outliers)

    # Broadcasting: convert each store's values to a percentage share of its total.
    safe_matrix = np.nan_to_num(matrix, nan=0.0)
    percentage_share = np.divide(
        safe_matrix,
        column_sum,
        out=np.zeros_like(safe_matrix),
        where=column_sum != 0,
    ) * 100
    after_tax = safe_matrix * 1.05  # broadcast scalar GST/tax factor

    # Mask invalid values and replace them with the median of their store column.
    masked = np.ma.masked_invalid(matrix)
    column_medians = np.ma.median(masked, axis=0).filled(np.nan)
    cleaned = matrix.copy()
    for column in range(cleaned.shape[1]):
        cleaned[np.isnan(cleaned[:, column]), column] = column_medians[column]

    np.savetxt(BASE_DIR / "store_daily_values.csv", cleaned, delimiter=",", fmt="%.2f",
               header="Store_1,Store_2,Store_3,Store_4", comments="")
    np.save(BASE_DIR / "weekly_view.npy", weekly_view)

    summary = [
        "NUMPY MATRIX ANALYSIS SUMMARY",
        f"Matrix shape: {matrix.shape}",
        f"Weekly view shape: {weekly_view.shape}",
        f"Column medians used for missing values: {np.round(column_medians, 2).tolist()}",
        f"Values after replacing invalid entries: {int(np.isnan(cleaned).sum())} missing values",
        f"90th percentile: {percentile_90:.2f}",
        f"Outlier count: {len(outliers)}",
        f"Store totals: {np.round(column_sum, 2).tolist()}",
        f"Example percentage shares (first day): {np.round(percentage_share[0], 2).tolist()}",
        f"Example 5% tax-adjusted values (first day): {np.round(after_tax[0], 2).tolist()}",
    ]
    (BASE_DIR / "numpy_summary.txt").write_text("\n".join(summary) + "\n", encoding="utf-8")
    print("\n".join(summary))
    print("Saved store_daily_values.csv, weekly_view.npy and numpy_summary.txt")


if __name__ == "__main__":
    main()
