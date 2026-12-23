# Week 11 Sprint Note

**Project:** Heavy Supplier, Inventory & Warehouse Analytics
**Participant:** Maryam Shaikh (solo)

## Sprint goal
Detect unusual values in sales, demand, deliveries and stock, and write strategy recommendations.

## Completed
- Built the anomaly detection script with the z-score method (`week11/anomaly_detection.py`)
- Checked monthly sales, order values, product demand, delivery delays and stock adjustments
- Saved 1,157 flagged rows in `week11/anomalies.csv`
- Wrote 8 strategy recommendations linked to evidence from earlier weeks
- Wrote the anomaly and recommendations summary

## Issues
- 931 deliveries were flagged as late, but the delay range is only -3 to 7 days, so the flag is statistical more than business-critical
- A flagged value is not necessarily an error; causes cannot be found from the data
- The stock recommendation depends on stock data that looks unrealistic

## Next steps (Week 12)
- Prepare the final presentation
- Clean up the repository and README as a portfolio
