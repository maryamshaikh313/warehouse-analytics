# Week 7 Sprint Note

**Project:** Heavy Supplier, Inventory & Warehouse Analytics
**Participant:** Maryam Shaikh (solo)

## Sprint goal
Measure supplier contribution, delivery reliability and dependency risk.

## Completed
- Checked purchase order line totals against header totals (`week07/supplier_analysis.py`)
- Calculated spend share, cancellation rate and on-time delivery per supplier
- Compared stated and actual lead times
- Measured dependency risk with HHI and checked single-source products
- Compared reliability scores with delivery data
- Wrote the supplier analytics summary

## Issues
- Suppliers perform almost identically, so there is no clear best or worst supplier
- Reliability scores are not supported by delivery data
- Purchasing is far higher than sales

## Next steps (Week 8)
- Analyse customers: purchase behaviour and RFM segmentation
- Identify high-value and at-risk customers
