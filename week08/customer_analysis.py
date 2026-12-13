import pandas as pd

def load(name):
    return pd.read_csv(f"../data_clean/{name}.csv")

customers = load("customers")
so = load("sales_orders_header")
so["order_date"] = pd.to_datetime(so["order_date"])
customers["last_purchase_date"] = pd.to_datetime(customers["last_purchase_date"])

delivered = so[so["order_status"] == "Delivered"]

# Snapshot date = one day after the last delivered order in the data
snapshot = delivered["order_date"].max() + pd.Timedelta(days=1)
print("Snapshot date:", snapshot.date())
print("Customers:", len(customers), "| with delivered orders:", delivered["customer_id"].nunique())

# 1. RFM table
rfm = delivered.groupby("customer_id").agg(
    last_order=("order_date", "max"),
    frequency=("so_id", "count"),
    monetary=("total_order_value", "sum")).reset_index()
rfm["recency_days"] = (snapshot - rfm["last_order"]).dt.days
print("\nRFM values:")
print(rfm[["recency_days", "frequency", "monetary"]].describe().round(1))

# 2. Scores 1 to 3 (3 = best), three equal groups
rfm["R"] = pd.qcut(rfm["recency_days"].rank(method="first", ascending=False), 3, labels=[1, 2, 3]).astype(int)
rfm["F"] = pd.qcut(rfm["frequency"].rank(method="first"), 3, labels=[1, 2, 3]).astype(int)
rfm["M"] = pd.qcut(rfm["monetary"].rank(method="first"), 3, labels=[1, 2, 3]).astype(int)

def segment(row):
    if row["R"] == 3 and row["F"] >= 2 and row["M"] >= 2:
        return "Champion"
    if row["R"] == 1 and row["F"] >= 2 and row["M"] >= 2:
        return "At Risk"
    if row["R"] == 1 and row["F"] == 1 and row["M"] == 1:
        return "Lost"
    if row["F"] >= 2 and row["M"] >= 2:
        return "Loyal"
    return "Others"

rfm["segment"] = rfm.apply(segment, axis=1)
rfm = rfm.merge(customers[["customer_id", "customer_type", "industry_segment", "region"]],
                on="customer_id", how="left")

seg = rfm.groupby("segment").agg(customers=("customer_id", "count"), sales=("monetary", "sum"))
seg["sales_share_pct"] = seg["sales"] / seg["sales"].sum() * 100
print("\nSegments:")
print(seg.round(2).sort_values("sales", ascending=False))

# 3. Purchase behaviour
by_type = rfm.groupby("customer_type").agg(customers=("customer_id", "count"),
                                           orders=("frequency", "sum"), sales=("monetary", "sum"))
by_type["sales_share_pct"] = by_type["sales"] / by_type["sales"].sum() * 100
by_type["avg_order_value"] = by_type["sales"] / by_type["orders"]
print("\nBy customer type:")
print(by_type.round(2).sort_values("sales", ascending=False))

chan = delivered.groupby("sales_channel")["total_order_value"].sum()
print("\nSales share by channel %:")
print((chan / chan.sum() * 100).round(2).sort_values(ascending=False))

top10 = rfm.nlargest(10, "monetary")["monetary"].sum() / rfm["monetary"].sum() * 100
print("\nTop 10 customers share of sales %:", round(top10, 2))
print("Top 20% of customers share of sales %:",
      round(rfm.nlargest(int(len(rfm) * 0.2), "monetary")["monetary"].sum() / rfm["monetary"].sum() * 100, 2))

print("\nTop 10 At Risk customers by sales:")
print(rfm[rfm["segment"] == "At Risk"].nlargest(10, "monetary")
      [["customer_id", "customer_type", "recency_days", "frequency", "monetary"]].to_string(index=False))

# 4. Check the summary columns in the customers table
chk = customers[["customer_id", "total_purchase_value", "last_purchase_date"]].merge(
    rfm[["customer_id", "monetary", "last_order"]], on="customer_id", how="left")
print("\nCustomers table checks:")
print("total_purchase_value equals delivered sales %:",
      round(((chk["total_purchase_value"] - chk["monetary"]).abs() < 1).mean() * 100, 2))
print("last_purchase_date equals last delivered order %:",
      round((chk["last_purchase_date"] == chk["last_order"]).mean() * 100, 2))
print("Median total_purchase_value / delivered sales:",
      round((chk["total_purchase_value"] / chk["monetary"]).median(), 3))

rfm.drop(columns=["last_order"]).round(2).to_csv("customer_rfm.csv", index=False)

for days in [90, 120, 180]:
    n = (rfm["recency_days"] > days).sum()
    print(f"No order for more than {days} days:", n, "customers")
