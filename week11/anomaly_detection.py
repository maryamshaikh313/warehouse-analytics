import pandas as pd

def load(name):
    return pd.read_csv(f"../data_clean/{name}.csv")

so = load("sales_orders_header")
lines = load("sales_orders_lines")
po = load("purchase_orders_header")
ledger = load("stock_ledger")

so["order_date"] = pd.to_datetime(so["order_date"])
ledger["movement_date"] = pd.to_datetime(ledger["movement_date"])
for c in ["order_date", "expected_delivery_date", "received_date"]:
    po[c] = pd.to_datetime(po[c])

def zscore(s):
    # How many standard deviations a value is away from the average
    return (s - s.mean()) / s.std()

found = []     # all anomalies go in this list
summary = []   # one row per check

def record(check, rows_checked, flagged):
    summary.append({"check": check, "rows_checked": rows_checked, "anomalies": len(flagged),
                    "pct_flagged": round(len(flagged) / rows_checked * 100, 2)})

delivered = so[so["order_status"] == "Delivered"].copy()

# 1. Monthly sales (threshold 2, because there are only 72 months)
delivered["month"] = delivered["order_date"].dt.to_period("M").dt.to_timestamp()
monthly = delivered.groupby("month")["total_order_value"].sum().reset_index()
monthly["z"] = zscore(monthly["total_order_value"])
a = monthly[monthly["z"].abs() > 2]
record("Monthly sales (|z| > 2)", len(monthly), a)
found.append(pd.DataFrame({"check": "Monthly sales", "item": "all products",
                           "date": a["month"], "value": a["total_order_value"],
                           "typical": monthly["total_order_value"].mean(), "z_score": a["z"]}))

# 2. Single order value (threshold 3)
delivered["z"] = zscore(delivered["total_order_value"])
a = delivered[delivered["z"].abs() > 3]
record("Order value (|z| > 3)", len(delivered), a)
found.append(pd.DataFrame({"check": "Order value", "item": a["so_id"], "date": a["order_date"],
                           "value": a["total_order_value"],
                           "typical": delivered["total_order_value"].mean(), "z_score": a["z"]}))

# 3. Monthly demand per product, compared with that product's own average (threshold 3)
sold = lines.merge(delivered[["so_id", "order_date"]], on="so_id")
sold["month"] = sold["order_date"].dt.to_period("M").dt.to_timestamp()
pm = sold.pivot_table(index="month", columns="product_id", values="quantity", aggfunc="sum", fill_value=0)
z_pm = (pm - pm.mean()) / pm.std()
z_long = z_pm.stack().rename("z_score").reset_index()
z_long["value"] = pm.stack().values
z_long["typical"] = z_long["product_id"].map(pm.mean())
a = z_long[z_long["z_score"].abs() > 3]
record("Product demand per month (|z| > 3)", len(z_long), a)
found.append(pd.DataFrame({"check": "Product demand", "item": a["product_id"], "date": a["month"],
                           "value": a["value"], "typical": a["typical"], "z_score": a["z_score"]}))

# 4. Late deliveries (threshold 3)
rec = po[po["po_status"] == "Received"].copy()
rec["delay_days"] = (rec["received_date"] - rec["expected_delivery_date"]).dt.days
rec["z"] = zscore(rec["delay_days"])
a = rec[rec["z"] > 3]
record("Delivery delay (z > 3)", len(rec), a)
found.append(pd.DataFrame({"check": "Delivery delay", "item": a["po_id"] + " (" + a["supplier_id"] + ")",
                           "date": a["received_date"], "value": a["delay_days"],
                           "typical": rec["delay_days"].mean(), "z_score": a["z"]}))
print("Delay days: min", rec["delay_days"].min(), "| max", rec["delay_days"].max(),
      "| average", round(rec["delay_days"].mean(), 2), "| std", round(rec["delay_days"].std(), 2))

# 5. Stock adjustments (threshold 3) and negative balances
adj = ledger[ledger["movement_type"] == "ADJUSTMENT"].copy()
adj["z"] = zscore(adj["quantity"])
a = adj[adj["z"].abs() > 3]
record("Adjustment quantity (|z| > 3)", len(adj), a)
found.append(pd.DataFrame({"check": "Stock adjustment", "item": a["product_id"] + " / " + a["branch_id"],
                           "date": a["movement_date"], "value": a["quantity"],
                           "typical": adj["quantity"].mean(), "z_score": a["z"]}))
neg = ledger[ledger["running_balance"] < 0]
print("Ledger rows with negative running balance:", len(neg))

# Results
summary = pd.DataFrame(summary)
print("\nSummary of checks:")
print(summary.to_string(index=False))

allf = pd.concat(found, ignore_index=True)
for col in ["value", "typical", "z_score"]:
    allf[col] = allf[col].astype(float).round(2)
allf["abs_z"] = allf["z_score"].abs()
allf = allf.sort_values(["check", "abs_z"], ascending=[True, False]).drop(columns="abs_z")

for name, g in allf.groupby("check"):
    print(f"\n{name}: top 5 of {len(g)}")
    print(g.head(5).to_string(index=False))

allf.to_csv("anomalies.csv", index=False)
print("\nSaved: anomalies.csv with", len(allf), "rows")
