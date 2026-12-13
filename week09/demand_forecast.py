import numpy as np
import pandas as pd

def load(name):
    return pd.read_csv(f"../data_clean/{name}.csv")

so = load("sales_orders_header")
lines = load("sales_orders_lines")
products = load("products")
inv = load("inventory_master")
so["order_date"] = pd.to_datetime(so["order_date"])

# 1. Monthly demand (units) per product, delivered orders only
delivered = so[so["order_status"] == "Delivered"][["so_id", "order_date"]]
sold = lines.merge(delivered, on="so_id")
sold["month"] = sold["order_date"].dt.to_period("M").dt.to_timestamp()
monthly = sold.pivot_table(index="month", columns="product_id",
                           values="quantity", aggfunc="sum", fill_value=0)
monthly = monthly.reindex(pd.date_range(monthly.index.min(), "2024-12-01", freq="MS"), fill_value=0)
print("Months:", len(monthly), "| Products:", monthly.shape[1])
print("Total units per year:")
print(monthly.sum(axis=1).groupby(monthly.index.year).sum())

# 2. Simple forecasting methods
def make_forecast(history, method, future_index):
    if method == "same_month_last_year":
        return pd.DataFrame(history.tail(12).values, index=future_index, columns=history.columns)
    if method == "last_12_mean":
        row = history.tail(12).mean()
    elif method == "last_3_mean":
        row = history.tail(3).mean()
    else:  # all_history_mean
        row = history.mean()
    return pd.DataFrame([row.values] * len(future_index), index=future_index, columns=history.columns)

methods = ["all_history_mean", "last_12_mean", "last_3_mean", "same_month_last_year"]

# 3. Backtest: learn from 2019-2023, predict 2024, compare with what really happened
train = monthly.loc[:"2023-12-01"]
test = monthly.loc["2024-01-01":"2024-12-01"]
results = []
for m in methods:
    f = make_forecast(train, m, test.index)
    wape_pm = (test - f).abs().values.sum() / test.values.sum() * 100
    wape_tot = (test.sum(axis=1) - f.sum(axis=1)).abs().sum() / test.sum(axis=1).sum() * 100
    results.append({"method": m, "error_per_product_month_pct": round(wape_pm, 2),
                    "error_total_month_pct": round(wape_tot, 2)})
results = pd.DataFrame(results).sort_values("error_per_product_month_pct")
print("\nBacktest on 2024 (lower error is better):")
print(results.to_string(index=False))
best = results.iloc[0]["method"]
print("Best method:", best)

# 4. Forecast 2025 with the best method
future = pd.date_range("2025-01-01", periods=12, freq="MS")
fc = make_forecast(monthly, best, future).round(0)
fc.to_csv("forecast_2025.csv")
print("\n2025 forecast, total units per month:")
print(fc.sum(axis=1).astype(int).to_string())
print("2025 forecast total:", int(fc.values.sum()), "| 2024 actual total:", int(monthly.loc['2024'].values.sum()))

# 5. Safety stock and reorder point (company level, based on 2024 daily demand)
last = sold[sold["order_date"] >= "2024-01-01"].copy()
last["day"] = last["order_date"].dt.normalize()
daily = last.pivot_table(index="day", columns="product_id", values="quantity",
                         aggfunc="sum", fill_value=0)
daily = daily.reindex(pd.date_range("2024-01-01", "2024-12-31"), fill_value=0)
stats = pd.DataFrame({"avg_daily": daily.mean(), "std_daily": daily.std()})
stats.index.name = "product_id"

Z = 1.65  # about 95% service level
rp = (stats.reset_index()
      .merge(products[["product_id", "product_name", "lead_time_days",
                       "reorder_level", "safety_stock"]], on="product_id"))
rp = rp.rename(columns={"reorder_level": "stated_reorder_level", "safety_stock": "stated_safety_stock"})
rp["safety_stock"] = Z * rp["std_daily"] * np.sqrt(rp["lead_time_days"])
rp["reorder_point"] = rp["avg_daily"] * rp["lead_time_days"] + rp["safety_stock"]

stock = inv.groupby("product_id")["current_stock"].sum().reset_index()
rp = rp.merge(stock, on="product_id")
rp["days_of_cover"] = rp["current_stock"] / rp["avg_daily"]
rp["needs_reorder"] = rp["current_stock"] <= rp["reorder_point"]
rp = rp.round(2)
rp.to_csv("reorder_points.csv", index=False)

print("\nReorder points (all 30 products):")
print(rp[["product_name", "avg_daily", "lead_time_days", "safety_stock", "reorder_point",
          "current_stock", "days_of_cover"]].to_string(index=False))
print("\nProducts that need reorder now:", int(rp["needs_reorder"].sum()), "of", len(rp))
print("Lowest days of cover:", round(rp["days_of_cover"].min()))
print("Average days of cover:", round(rp["days_of_cover"].mean()))
print("\nComputed vs stated (first 5 products):")
print(rp[["product_name", "safety_stock", "stated_safety_stock", "reorder_point",
          "stated_reorder_level"]].head().to_string(index=False))
