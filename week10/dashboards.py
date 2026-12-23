import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def load(name):
    return pd.read_csv(f"../data_clean/{name}.csv")

# Simple look: one main colour, one highlight colour
MAIN, HIGHLIGHT = "#2E6F9E", "#E07B39"
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False,
                     "axes.titlesize": 11, "axes.titleweight": "bold", "font.size": 9})

def billions(x, pos=None):
    return f"{x/1e9:.1f}bn"

def billions2(x, pos=None):
    return f"{x/1e9:.2f}bn"

def millions(x, pos=None):
    return f"{x/1e6:.1f}M"

# ---------- Load data ----------
so = load("sales_orders_header")
lines = load("sales_orders_lines")
products = load("products")
branches = load("branches")
customers = load("customers")
inv = load("inventory_master")
ledger = load("stock_ledger")
suppliers = load("suppliers")
po = load("purchase_orders_header")
rfm = pd.read_csv("../week08/customer_rfm.csv")   # made in Week 8

so["order_date"] = pd.to_datetime(so["order_date"])
ledger["movement_date"] = pd.to_datetime(ledger["movement_date"])
for c in ["order_date", "expected_delivery_date", "received_date"]:
    po[c] = pd.to_datetime(po[c])

delivered = so[so["order_status"] == "Delivered"].copy()
delivered["year"] = delivered["order_date"].dt.year
delivered["month"] = delivered["order_date"].dt.to_period("M").dt.to_timestamp()
sold_lines = lines[lines["so_id"].isin(delivered["so_id"])]

# =====================================================
# Dashboard 1: Sales
# =====================================================
fig, ax = plt.subplots(2, 2, figsize=(13, 8))
fig.suptitle("Sales Dashboard (delivered orders, before GST)", fontsize=14, fontweight="bold")

yearly = delivered.groupby("year")["total_order_value"].sum()
ax[0, 0].bar(yearly.index.astype(str), yearly.values, color=MAIN)
ax[0, 0].bar(yearly.index.astype(str)[-1], yearly.values[-1], color=HIGHLIGHT)
ax[0, 0].yaxis.set_major_formatter(billions)
ax[0, 0].set_title("Sales per year (2024 is the lowest)")

monthly = delivered.groupby("month")["total_order_value"].sum()
ax[0, 1].plot(monthly.index, monthly.values, color=MAIN, linewidth=1.5)
ax[0, 1].yaxis.set_major_formatter(billions2)
ax[0, 1].set_title("Monthly sales")

chan = delivered.groupby("sales_channel")["total_order_value"].sum().sort_values()
ax[1, 0].barh(chan.index, chan.values, color=MAIN)
ax[1, 0].xaxis.set_major_formatter(billions)
ax[1, 0].set_title("Sales by channel")

top = sold_lines.groupby("product_id")["line_total"].sum().sort_values().tail(10)
ax[1, 1].barh(top.index, top.values, color=MAIN)
ax[1, 1].xaxis.set_major_formatter(billions)
ax[1, 1].set_title("Top 10 products by sales")

plt.tight_layout()
plt.savefig("dashboard_sales.png", dpi=130)
plt.close()

# =====================================================
# Dashboard 2: Inventory and warehouse
# =====================================================
fig, ax = plt.subplots(2, 2, figsize=(13, 8))
fig.suptitle("Inventory Dashboard", fontsize=14, fontweight="bold")

inv = inv.merge(products[["product_id", "unit_cost"]], on="product_id", how="left")
inv["stock_value"] = inv["current_stock"] * inv["unit_cost"]
val = inv.groupby("branch_id")["stock_value"].sum().sort_values()
ax[0, 0].barh(val.index, val.values, color=MAIN)
ax[0, 0].xaxis.set_major_formatter(billions)
ax[0, 0].set_title("Stock value by branch (current stock x unit cost)")

flow = ledger[ledger["movement_type"].isin(["IN", "OUT"])].copy()
flow["year"] = flow["movement_date"].dt.year
fy = flow.pivot_table(index="year", columns="movement_type", values="quantity", aggfunc="sum")
x = range(len(fy))
ax[0, 1].bar([i - 0.2 for i in x], fy["IN"], width=0.4, color=MAIN, label="IN")
ax[0, 1].bar([i + 0.2 for i in x], fy["OUT"], width=0.4, color=HIGHLIGHT, label="OUT")
ax[0, 1].set_xticks(list(x))
ax[0, 1].set_xticklabels(fy.index.astype(str))
ax[0, 1].yaxis.set_major_formatter(millions)
ax[0, 1].set_ylim(0, fy.values.max() * 1.15)
ax[0, 1].legend(frameon=False, loc="upper left", ncol=2)
ax[0, 1].set_title("Stock IN vs OUT per year (2025 incomplete)")

bsum = inv.groupby("branch_id")[["current_stock", "max_stock"]].sum()
ratio = (bsum["current_stock"] / bsum["max_stock"]).sort_values()
ax[1, 0].barh(ratio.index, ratio.values, color=HIGHLIGHT)
ax[1, 0].set_title("Current stock as multiple of max stock (1 = at limit)")

top_stock = inv.groupby("product_id")["current_stock"].sum().sort_values().tail(10)
ax[1, 1].barh(top_stock.index, top_stock.values, color=MAIN)
ax[1, 1].xaxis.set_major_formatter(millions)
ax[1, 1].set_title("Top 10 products by units in stock")

plt.tight_layout()
plt.savefig("dashboard_inventory.png", dpi=130)
plt.close()

# =====================================================
# Dashboard 3: Suppliers
# =====================================================
rec = po[po["po_status"] == "Received"].copy()
rec["delay_days"] = (rec["received_date"] - rec["expected_delivery_date"]).dt.days
rec["on_time"] = rec["delay_days"] <= 0
rec["actual_lead"] = (rec["received_date"] - rec["order_date"]).dt.days

sp = rec.groupby("supplier_id").agg(spend=("total_cost", "sum"),
                                    on_time_pct=("on_time", lambda s: s.mean() * 100),
                                    actual_lead=("actual_lead", "mean")).reset_index()
canc = po.groupby("supplier_id")["po_status"].apply(lambda s: (s == "Cancelled").mean() * 100).rename("cancel_pct")
sp = sp.merge(canc, on="supplier_id").merge(suppliers[["supplier_id", "supplier_name", "lead_time_days"]], on="supplier_id")
sp["spend_share_pct"] = sp["spend"] / sp["spend"].sum() * 100
sp = sp.sort_values("spend_share_pct")

fig, ax = plt.subplots(2, 2, figsize=(13, 8))
fig.suptitle("Supplier Dashboard", fontsize=14, fontweight="bold")

ax[0, 0].barh(sp["supplier_name"], sp["spend_share_pct"], color=MAIN)
ax[0, 0].set_title("Spend share % (equal share = 12.5%)")
ax[0, 0].axvline(12.5, color=HIGHLIGHT, linestyle="--")

ax[0, 1].barh(sp["supplier_name"], sp["on_time_pct"], color=MAIN)
ax[0, 1].set_xlim(0, 100)
ax[0, 1].set_title("On-time delivery %")

ax[1, 0].barh(sp["supplier_name"], sp["cancel_pct"], color=HIGHLIGHT)
ax[1, 0].set_title("PO cancellation %")

y = range(len(sp))
ax[1, 1].barh([i + 0.2 for i in y], sp["lead_time_days"], height=0.4, color=MAIN, label="Stated lead time")
ax[1, 1].barh([i - 0.2 for i in y], sp["actual_lead"], height=0.4, color=HIGHLIGHT, label="Actual lead time")
ax[1, 1].set_yticks(list(y))
ax[1, 1].set_yticklabels(sp["supplier_name"])
ax[1, 1].set_xlim(0, max(sp["lead_time_days"].max(), sp["actual_lead"].max()) * 1.3)
ax[1, 1].legend(frameon=False, loc="lower right")
ax[1, 1].set_title("Lead time in days: stated vs actual")

plt.tight_layout()
plt.savefig("dashboard_suppliers.png", dpi=130)
plt.close()

# =====================================================
# Dashboard 4: Customers
# =====================================================
fig, ax = plt.subplots(2, 2, figsize=(13, 8))
fig.suptitle("Customer Dashboard", fontsize=14, fontweight="bold")

seg = rfm["segment"].value_counts().reindex(["Champion", "Loyal", "Others", "At Risk", "Lost"])
colors = [MAIN, MAIN, "#9AA5B1", HIGHLIGHT, HIGHLIGHT]
ax[0, 0].bar(seg.index, seg.values, color=colors)
ax[0, 0].set_title("Customers per RFM segment")

cust_sales = delivered.groupby("customer_id")["total_order_value"].sum().reset_index()
cust_sales = cust_sales.merge(customers[["customer_id", "customer_type", "region"]], on="customer_id")
bt = cust_sales.groupby("customer_type")["total_order_value"].sum().sort_values()
ax[0, 1].barh(bt.index, bt.values, color=MAIN)
ax[0, 1].xaxis.set_major_formatter(billions)
ax[0, 1].set_title("Sales by customer type")

br = cust_sales.groupby("region")["total_order_value"].sum().sort_values()
ax[1, 0].barh(br.index, br.values, color=MAIN)
ax[1, 0].xaxis.set_major_formatter(billions)
ax[1, 0].set_title("Sales by customer region")

s = cust_sales["total_order_value"].sort_values(ascending=False).reset_index(drop=True)
cum = s.cumsum() / s.sum() * 100
ax[1, 1].plot((s.index + 1) / len(s) * 100, cum, color=MAIN)
ax[1, 1].plot([0, 100], [0, 100], color="#9AA5B1", linestyle="--")
ax[1, 1].set_xlabel("% of customers (biggest first)")
ax[1, 1].set_ylabel("% of sales")
ax[1, 1].set_title("Sales concentration (dashed = perfectly equal)")

plt.tight_layout()
plt.savefig("dashboard_customers.png", dpi=130)
plt.close()

# =====================================================
# KPI framework table
# =====================================================
total_sales = delivered["total_order_value"].sum()
aov = delivered["total_order_value"].mean()
deliv_pct = (so["order_status"] == "Delivered").mean() * 100
canc_pct = (po["po_status"] == "Cancelled").mean() * 100
ontime = rec["on_time"].mean() * 100
lead_gap = (sp["actual_lead"] - sp["lead_time_days"]).mean()
shares = sp["spend_share_pct"] / 100
hhi = (shares ** 2).sum() * 10000
top20 = s.head(int(len(s) * 0.2)).sum() / s.sum() * 100
stock_mult = inv["current_stock"].sum() / inv["max_stock"].sum()
in_out = flow.loc[flow["movement_type"] == "IN", "quantity"].sum() / flow.loc[flow["movement_type"] == "OUT", "quantity"].sum()
at_risk_lost = rfm["segment"].isin(["At Risk", "Lost"]).mean() * 100

kpis = [
    ("Sales", "Total delivered sales", "Sum of total_order_value, Delivered orders", total_sales, "Main size of the business"),
    ("Sales", "Average order value", "Delivered sales / delivered orders", aov, "Shows typical order size"),
    ("Sales", "Order delivery rate %", "Delivered orders / all orders x 100", deliv_pct, "Low value means lost sales"),
    ("Inventory", "Stock vs max stock (times)", "Sum current_stock / sum max_stock", stock_mult, "Above 1 means overstock"),
    ("Inventory", "Stock IN / OUT ratio", "Ledger IN units / OUT units", in_out, "Far above 1 means stock keeps piling up"),
    ("Supplier", "On-time delivery %", "Received POs with delay <= 0 / received POs x 100", ontime, "Reliability of supply"),
    ("Supplier", "PO cancellation %", "Cancelled POs / all POs x 100", canc_pct, "Wasted ordering effort"),
    ("Supplier", "Actual minus stated lead time (days)", "Average over suppliers", lead_gap, "Tells if stated lead time can be trusted"),
    ("Supplier", "Spend concentration (HHI)", "Sum of squared spend shares x 10,000", hhi, "Higher means more dependence on few suppliers"),
    ("Customer", "Top 20% customers' share of sales %", "Sales of top 20% customers / total x 100", top20, "Shows dependence on big customers"),
    ("Customer", "At Risk + Lost customers %", "Customers in these RFM segments / all x 100", at_risk_lost, "Customers who may leave"),
]
kdf = pd.DataFrame(kpis, columns=["area", "kpi", "formula", "value", "why_it_matters"])
kdf["value"] = kdf["value"].round(2)
kdf.to_csv("kpi_framework.csv", index=False)
print(kdf[["area", "kpi", "value"]].to_string(index=False))
print("\nSaved: dashboard_sales.png, dashboard_inventory.png, dashboard_suppliers.png, dashboard_customers.png, kpi_framework.csv")
