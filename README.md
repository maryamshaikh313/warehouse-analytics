# Heavy Supplier, Inventory & Warehouse Analytics

A 12-week analytics project (CadetX virtual work experience) on supplier, product, inventory, warehouse and customer data.

**Participant:** Maryam Shaikh (solo)

**Status:** All 12 weekly sprints completed.

## Goal
Use historical data to understand product movement, check inventory health, review warehouse and supplier performance, and support better decisions.

## Key findings
- Sales are flat at about 3.7bn to 3.9bn a year (22.96bn in total). 2024 is the lowest year, 3.8% below 2023.
- 10 of 30 products give 81.53% of sales, and two products give about 36%.
- Stock figures look unrealistic (333 times maximum stock, stock IN 18 times OUT), so they are treated as a data limitation.
- The 8 suppliers perform almost identically (HHI 1,250, on-time 84.90%, cancellation 9.88%).
- 23.6% of customers are At Risk or Lost; Central and North East regions have very low sales.
- Demand is flat, with a 2025 forecast of 205,824 units (3.0% above 2024). 1,157 unusual rows were flagged for checking.

## Dashboards

### Interactive Sales Dashboard (Power BI & DAX)
![Power BI Sales Dashboard](week10/powerbi/powerbi_sales_dashboard.png)

### Automated Executive Dashboards (Python & Matplotlib)

| Sales | Inventory |
| :---: | :---: |
| ![Sales Dashboard](week10/dashboard_sales.png) | ![Inventory Dashboard](week10/dashboard_inventory.png) |

| Suppliers | Customers |
| :---: | :---: |
| ![Supplier Dashboard](week10/dashboard_suppliers.png) | ![Customer Dashboard](week10/dashboard_customers.png) |

## Dataset
12 CSV files from the CadetX portal: branches, customers, inventory_master, invoices, payments, products, purchase_orders_header, purchase_orders_lines, sales_orders_header, sales_orders_lines, stock_ledger and suppliers.

The data files are not included in this repository.

## Folder structure
| Folder | Contents |
|---|---|
| `week01/` | Data profiling script and profiling summary |
| `week02/` | Data checks, ID validation, cleaning and data quality report |
| `week03/` | Data dictionary, first KPIs and KPI summary |
| `week04/` | Product performance, ABC classification and product summary |
| `week05/` | Inventory health, turnover, stock value and summary |
| `week06/` | Warehouse operations analysis and summary |
| `week07/` | Supplier analytics and summary |
| `week08/` | Customer analytics, RFM segments and summary |
| `week09/` | Demand forecast, reorder points and summary |
| `week10/` | Dashboards (PNG), Power BI sales dashboard, KPI framework and summary |
| `week11/` | Anomaly detection, flagged rows and strategy recommendations |
| `week12/` | Final presentation (PowerPoint and PDF) |
| `docs/` | Sprint notes |

## How to run
1. Install Python, pandas and matplotlib (`pip install pandas matplotlib`).
2. Place the 12 CSV files in a `data/` folder at the project root.
3. Run each script from inside its own folder, in this order:
   1. `week01/data_profiling.py`
   2. `week02/data_checks.py`
   3. `week02/id_checks.py`
   4. `week02/week1_cleaning.py` (creates `data_clean/`)
   5. `week03/data_dictionary.py` (creates `docs/data_dictionary.csv`; descriptions were added separately in `week03/data_dictionary_final.csv`)
   6. `week03/kpis.py`
   7. `week04/product_performance.py` (creates `week04/product_performance.csv`)
   8. `week05/inventory_health.py` (creates `week05/inventory_health.csv`)
   9. `week06/warehouse_analysis.py` (creates `week06/warehouse_performance.csv`)
   10. `week07/supplier_analysis.py` (creates `week07/supplier_performance.csv`)
   11. `week08/customer_analysis.py` (creates `week08/customer_rfm.csv`)
   12. `week09/demand_forecast.py` (creates `week09/forecast_2025.csv` and `week09/reorder_points.csv`)
   13. `week10/dashboards.py` (creates four dashboard PNG files and `week10/kpi_framework.csv`; needs `week08/customer_rfm.csv`)
   14. `week11/anomaly_detection.py` (creates `week11/anomalies.csv`)

## Phase 1 results (Weeks 1–3)
| KPI | Result |
|---|---|
| Total sales (delivered, excluding GST, 2019 to 2024) | 22,958,987,430 |
| Average order value | 1,273,165.17 |
| Sales orders delivered | 90.16% |
| Purchase order cancellation rate | 9.88% |
| On-time delivery rate | 84.90% |

## Phase 2 results (Weeks 4–6)
| Area | Result |
|---|---|
| Products (Week 4) | 10 of 30 products (class A) generate 81.53% of sales |
| Top products (Week 4) | Engine Block EB-600 and Transmission Assembly TA-800 generate about 36% of sales |
| Inventory records (Week 5) | Current stock matches the stock ledger in 166 of 180 records |
| Stock health (Week 5) | All 180 records are above maximum stock; mean 2024 unit turnover is 0.0104 |
| Warehouses (Week 6) | CHN001 handled the most units in 2024 |
| Workload (Week 6) | KOL001 has the highest throughput per employee and DEL001 the lowest |

Stock figures and branch table revenue do not agree well with other data, so related results should be treated with caution. Units sold are similar across products, so Fast/Medium/Slow labels are relative.

## Phase 3 results (Weeks 7–9)
| Area | Result |
|---|---|
| Suppliers (Week 7) | Spend is spread almost equally across 8 suppliers (HHI 1,250, the lowest possible), so there is no dependency risk |
| Delivery (Week 7) | On-time delivery is 84.20% to 85.33% for every supplier; reliability scores are not supported by delivery data |
| Customers (Week 8) | Sales are spread evenly (top 20% of customers give 26.63%); only 25 customers have had no order for over 180 days |
| Customer data (Week 8) | Customers table summary columns do not match order data, so RFM uses delivered sales orders |
| Forecast (Week 9) | Demand is flat across months (no seasonality); 2025 forecast is about 17,152 units per month, 3.0% above 2024 |
| Reorder (Week 9) | No product needs reordering; stock covers more than 30,000 days of demand, so stock figures are treated as a data limitation |

## Phase 4 results (Weeks 10–12)
| Area | Result |
|---|---|
| Dashboards (Week 10) | Four dashboards (sales, inventory, suppliers, customers) in Python in `week10/`; the sales dashboard is also built in Power BI (`week10/powerbi/`) |
| KPI framework (Week 10) | 11 KPIs in `week10/kpi_framework.csv`; values agree with earlier weeks |
| Sales (Week 10) | Sales are flat at about 3.7bn to 3.9bn a year; 2024 is the lowest; P015 and P014 lead product sales |
| Customers (Week 10) | 23.6% of customers are At Risk or Lost; Central and North East regions have very low sales |
| Anomalies (Week 11) | 1,157 unusual rows found with z-scores: 220 large or small orders, 931 deliveries 6 or 7 days late, 2 unusual months (July 2020 high, February 2019 low) and 4 high product-months |
| Recommendations (Week 11) | Check the stock data first, protect the top two products, win back At Risk and Lost customers, and set supplier delivery targets |

| Final presentation (Week 12) | 12 slides covering the whole project: `week12/week12_final_presentation.pptx` and `.pdf` |

## Data issues found
- 2,370 blank received dates, all on cancelled purchase orders
- Duplicate invoice and payment IDs (kept, with unique keys; affected invoice links flagged)
- Current stock above maximum stock in all 180 inventory rows
- Column descriptions are assumed because fields documentation was not in the download

## Documents
- [Phase 1 sprint note (Weeks 1–3)](docs/week01_sprint_note.md)
- [Week 4 sprint note](docs/week04_sprint_note.md)
- [Week 5 sprint note](docs/week05_sprint_note.md)
- [Week 6 sprint note](docs/week06_sprint_note.md)
- [Week 7 sprint note](docs/week07_sprint_note.md)
- [Week 8 sprint note](docs/week08_sprint_note.md)
- [Week 9 sprint note](docs/week09_sprint_note.md)
- [Week 10 sprint note](docs/week10_sprint_note.md)
- [Week 11 sprint note](docs/week11_sprint_note.md)
- [Week 12 sprint note](docs/week12_sprint_note.md)
- [Data quality report](week02/week01_data_quality_report.md)
- [KPI summary](week03/week01_kpi_summary.md)
- [Data dictionary](week03/data_dictionary_final.csv)
- [Product performance summary](week04/week04_product_summary.md)
- [Inventory health summary](week05/week05_inventory_summary.md)
- [Warehouse operations summary](week06/week06_warehouse_summary.md)
- [Supplier analytics summary](week07/week07_supplier_summary.md)
- [Customer analytics summary](week08/week08_customer_summary.md)
- [Forecasting and reorder summary](week09/week09_forecast_summary.md)
- [Dashboards and KPI summary](week10/week10_dashboard_summary.md)
- [Anomaly detection and recommendations](week11/week11_anomaly_summary.md)
- [Final presentation (PDF)](week12/week12_final_presentation.pdf)
- [Final presentation (PowerPoint)](week12/week12_final_presentation.pptx)
