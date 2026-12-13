import pandas as pd

def load(name):
    return pd.read_csv(f"../data_clean/{name}.csv")

suppliers = load("suppliers")
po = load("purchase_orders_header")
lines = load("purchase_orders_lines")

for c in ["order_date", "expected_delivery_date", "received_date"]:
    po[c] = pd.to_datetime(po[c])

# 0. Check: do line totals add up to the header total?
line_sum = lines.groupby("po_id")["line_total"].sum().rename("line_sum")
chk = po[["po_id", "total_cost"]].merge(line_sum, on="po_id", how="left")
match = ((chk["total_cost"] - chk["line_sum"]).abs() < 1).mean() * 100
print("POs where line totals match header total %:", round(match, 2))

# 1. Orders and cancellations per supplier
po["is_cancelled"] = po["po_status"] == "Cancelled"
orders = po.groupby("supplier_id").agg(orders=("po_id", "count"),
                                       cancelled=("is_cancelled", "sum"))
orders["cancel_pct"] = orders["cancelled"] / orders["orders"] * 100

# 2. Delivery performance (received orders only)
rec = po[po["po_status"] == "Received"].copy()
rec["delay_days"] = (rec["received_date"] - rec["expected_delivery_date"]).dt.days
rec["on_time"] = rec["delay_days"] <= 0
rec["actual_lead_days"] = (rec["received_date"] - rec["order_date"]).dt.days

perf = rec.groupby("supplier_id").agg(
    received_orders=("po_id", "count"),
    spend=("total_cost", "sum"),
    on_time_pct=("on_time", lambda s: s.mean() * 100),
    avg_delay_days=("delay_days", "mean"),
    actual_lead_days=("actual_lead_days", "mean"))
late = rec[rec["delay_days"] > 0].groupby("supplier_id")["delay_days"].mean().rename("avg_days_when_late")

# 3. Join with the suppliers table
report = (suppliers[["supplier_id", "supplier_name", "supplier_type", "product_category",
                     "lead_time_days", "reliability_score"]]
          .merge(orders.reset_index(), on="supplier_id", how="left")
          .merge(perf.reset_index(), on="supplier_id", how="left")
          .merge(late.reset_index(), on="supplier_id", how="left"))
report["spend_share_pct"] = report["spend"] / report["spend"].sum() * 100
report = report.round(2).sort_values("spend", ascending=False)
report.to_csv("supplier_performance.csv", index=False)

print("\nSpend and share:")
print(report[["supplier_id", "supplier_name", "orders", "received_orders", "spend", "spend_share_pct"]].to_string(index=False))
print("\nDelivery performance:")
print(report[["supplier_id", "on_time_pct", "avg_delay_days", "avg_days_when_late",
              "cancel_pct"]].to_string(index=False))
print("\nStated vs actual lead time (days):")
print(report[["supplier_id", "lead_time_days", "actual_lead_days", "reliability_score"]].to_string(index=False))

# 4. Dependency risk
share = report["spend_share_pct"] / 100
hhi = (share ** 2).sum() * 10000
print("\nTop supplier share %:", report["spend_share_pct"].max())
print("Top 2 suppliers share %:", round(report["spend_share_pct"].nlargest(2).sum(), 2))
print("HHI:", round(hhi), "(lowest possible with", len(report), "suppliers:", round(10000 / len(report)), ")")

# 5. Single-source products
items = lines.merge(po[["po_id", "supplier_id", "po_status"]], on="po_id")
items = items[items["po_status"] == "Received"]
per_product = items.groupby("product_id")["supplier_id"].nunique()
print("\nSuppliers per product:")
print(per_product.value_counts().sort_index())

# 6. Does the reliability score match actual on-time delivery?
print("\nCorrelation reliability_score vs on_time_pct:",
      round(report["reliability_score"].corr(report["on_time_pct"]), 2))
