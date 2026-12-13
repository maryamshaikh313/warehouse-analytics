# Week 9 Sprint Note

**Project:** Heavy Supplier, Inventory & Warehouse Analytics
**Participant:** Maryam Shaikh (solo)

## Sprint goal
Forecast product demand and estimate when to reorder.

## Completed
- Built monthly demand per product from delivered orders (`week09/demand_forecast.py`)
- Compared four simple forecasting methods with a backtest on 2024
- Forecast 2025 demand with the best method
- Calculated safety stock, reorder point and days of cover for 30 products
- Compared demand-based levels with the stated levels in the products table
- Wrote the forecasting and reorder summary

## Issues
- No seasonal pattern was found, so the forecast is a flat average
- Stock is far above any reorder point, so stockout risk is not measurable with current figures
- Stated reorder levels are much lower than demand-based levels
- Sales order quantities and stock ledger outgoing units differ by about 8.5%

## Next steps (Week 10)
- Build dashboards for sales, inventory, suppliers and customers
- Define a KPI framework
