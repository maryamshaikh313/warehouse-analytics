# Week 10 Sprint Note

**Project:** Heavy Supplier, Inventory & Warehouse Analytics
**Participant:** Maryam Shaikh (solo)

## Sprint goal
Build dashboards for sales, inventory, suppliers and customers, and define a KPI framework.

## Completed
- Built four dashboards (4 charts each) with Python and matplotlib (`week10/dashboards.py`)
- Built the sales dashboard in Power BI Desktop (`week10/powerbi/`) with relationships and DAX measures; values match the Python version
- Created a KPI framework table with 11 KPIs, formulas and values (`week10/kpi_framework.csv`)
- Checked that the KPI values agree with the results of Weeks 3, 5, 6, 7 and 8
- Wrote the dashboard and KPI summary

## Issues
- Stock is 333 times the maximum stock and ledger IN is 18 times OUT, so the inventory dashboard reflects a data problem
- Central and North East regions have very low sales and the reason is not known
- No business targets are available, so the KPI framework shows values only
- Dashboards in Python are static pictures; only the sales dashboard was built in Power BI

## Next steps (Week 11)
- Detect anomalies in sales, stock and deliveries
- Write strategy recommendations
