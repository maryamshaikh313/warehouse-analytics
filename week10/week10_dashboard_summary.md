# Week 10: Dashboards and KPI Framework Summary

Four dashboards and one KPI table built with Python (`week10/dashboards.py`). Sales figures use delivered orders before GST; the currency is not stated in the data. Chart values below are read from the dashboards and are approximate where marked "about".

## 1. Sales dashboard
![Sales dashboard](dashboard_sales.png)

- Yearly sales are almost flat: 3.87bn (2019), 3.92bn (2020), 3.85bn (2021), 3.82bn (2022), 3.83bn (2023) and 3.68bn (2024). 2024 is the lowest year.
- Monthly sales go up and down with no clear trend or season.
- The four channels are close: Field Sales is highest (about 5.8bn) and Online lowest (about 5.6bn).
- Sales depend on a few products: P015 (about 4.9bn) and P014 (about 3.4bn) are far ahead of the rest. P021, P019 and P004 follow. This matches the Week 4 ABC result.

## 2. Inventory dashboard
![Inventory dashboard](dashboard_inventory.png)

- Stock value is similar in all 6 branches, about 45bn to 48bn each (CHN001, PUN001 and DEL001 highest, KOL001 lowest).
- Stock is far above maximum stock everywhere: from about 288 times (KOL001) to about 380 times (PUN001).
- Stock IN is about 3.3M to 3.4M units every year, while OUT is only about 0.2M. The 2025 bars are small because the year is incomplete.
- The top 10 products by units in stock all hold about the same amount (about 0.65M to 0.66M), so stock does not follow demand.

## 3. Supplier dashboard
![Supplier dashboard](dashboard_suppliers.png)

- Spend is split almost equally: 12.09% (Guangzhou Local Vendor) to 12.90% (Tianjin OEM). The dashed line shows an equal share of 12.5%.
- On-time delivery is about 84% to 85% for every supplier.
- PO cancellation is about 9.4% to 10.3% for every supplier.
- Actual lead time is only about half a day longer than the stated lead time for every supplier, so stated lead times can be trusted.

## 4. Customer dashboard
![Customer dashboard](dashboard_customers.png)

- RFM segments: Champion 100, Loyal 99, Others 183, At Risk 75, Lost 43.
- Sales by customer type: Government is highest (about 5.0bn), Retail lowest (about 4.1bn).
- Sales by customer region: South (about 7.3bn) and West (about 6.7bn) are far ahead. East and North are about 4bn each. Central and North East are only about 0.5bn each.
- Sales are spread evenly across customers. The sales concentration line is close to the equal line, and the top 20% of customers give 26.63% of sales.

## Power BI sales dashboard
The sales dashboard was also built in Power BI Desktop (`week10/powerbi/warehouse_dashboard.pbix`). It uses the cleaned CSV files, relationships between tables, and DAX measures (Total Sales, Delivered Orders, Average Order Value, Delivery Rate %, Product Sales).

![Power BI sales dashboard](powerbi/powerbi_sales_dashboard.png)

The Power BI figures match the Python dashboard and Week 3: total sales about 23bn, 18,033 delivered orders, average order value about 1.27M and delivery rate 90.17% (18,033 / 20,000 = 90.165%, which Python rounds to 90.16). The inventory, supplier and customer dashboards are in Python only.

## KPI framework
Saved in `kpi_framework.csv` (area, KPI, formula, value, why it matters).

| Area | KPI | Value | Better when |
|---|---|---|---|
| Sales | Total delivered sales | 22,958,987,430 | higher |
| Sales | Average order value | 1,273,165.17 | higher |
| Sales | Order delivery rate % | 90.16 | higher |
| Inventory | Stock vs max stock (times) | 333.33 | close to 1 |
| Inventory | Stock IN / OUT ratio | 18.13 | close to 1 |
| Supplier | On-time delivery % | 84.90 | higher |
| Supplier | PO cancellation % | 9.88 | lower |
| Supplier | Actual minus stated lead time (days) | 0.51 | lower |
| Supplier | Spend concentration (HHI) | 1,250.46 | depends on strategy (lower means less dependence) |
| Customer | Top 20% customers' share of sales % | 26.63 | lower means less dependence on big customers |
| Customer | At Risk + Lost customers % | 23.60 | lower |

The values agree with the earlier weeks (Weeks 3, 5, 6, 7 and 8), which is a useful consistency check. No targets are set because the data and the brief give no business targets.

## Findings
- Business size is stable but slowly falling: 2024 sales are 3.8% lower than 2023 and 6.1% lower than 2020.
- The biggest sales risk is product concentration (P015 and P014), not suppliers or customers.
- Suppliers, channels and customers are all very evenly spread, with very little difference between them.
- About 1 in 4 customers (23.6%) are At Risk or Lost.

## Limitations
- Stock and ledger numbers are not realistic (333 times max stock, IN 18 times OUT), so the inventory dashboard shows a data problem more than a real business situation.
- Central and North East regions have very low sales. This analysis does not show whether they have few customers or low sales per customer.
- Branch table revenue was not used because it does not agree with sales orders (Week 6).
- The dashboards are static pictures, not interactive.

## Recommendations
- Check the stock data with the data owner before using any inventory decision.
- Watch the 2024 sales drop and check which products and months caused it.
- Run a win-back follow-up for the 75 At Risk customers.
- Check why Central and North East sales are low (customer count or order size).
- Add business targets for each KPI so the framework can show on track or off track.
