# Week 7: Supplier Analytics Summary

Covers 8 suppliers and 24,000 purchase orders. Spend uses received purchase orders only (cost excluding GST); cancelled orders are excluded. The currency is not stated in the data.

## Spend and share
| Supplier | Name | Orders | Received | Spend (billion) | Share % |
|---|---|---|---|---|---|
| SUP0005 | Tianjin OEM Supplies | 3,044 | 2,754 | 40.26 | 12.90 |
| SUP0001 | Shenzhen OEM Supplies | 2,944 | 2,653 | 39.44 | 12.64 |
| SUP0008 | Hangzhou OEM Supplies | 3,010 | 2,722 | 39.25 | 12.58 |
| SUP0003 | Shanghai Distributor Supplies | 3,033 | 2,723 | 39.19 | 12.56 |
| SUP0006 | Qingdao Distributor Supplies | 3,038 | 2,752 | 39.11 | 12.53 |
| SUP0007 | Suzhou Local Vendor Supplies | 3,028 | 2,727 | 39.05 | 12.51 |
| SUP0004 | Ningbo Distributor Supplies | 2,966 | 2,664 | 38.03 | 12.19 |
| SUP0002 | Guangzhou Local Vendor Supplies | 2,937 | 2,635 | 37.72 | 12.09 |

Total spend is about 312 billion.

## Delivery performance
| Supplier | On time % | Average days after expected date | Average days late (late orders) | Cancelled % |
|---|---|---|---|---|
| SUP0005 | 85.33 | 0.49 | 3.86 | 9.53 |
| SUP0001 | 84.92 | 0.50 | 3.95 | 9.88 |
| SUP0008 | 84.20 | 0.55 | 3.94 | 9.57 |
| SUP0003 | 85.02 | 0.53 | 4.19 | 10.22 |
| SUP0006 | 85.21 | 0.50 | 4.02 | 9.41 |
| SUP0007 | 84.67 | 0.53 | 4.01 | 9.94 |
| SUP0004 | 84.83 | 0.50 | 3.90 | 10.18 |
| SUP0002 | 84.97 | 0.52 | 4.02 | 10.28 |

Average days after expected date counts early deliveries as negative.

## Stated and actual lead time
| Supplier | Stated lead time (days) | Actual lead time (days) | Reliability score |
|---|---|---|---|
| SUP0005 | 28 | 28.49 | 3 |
| SUP0001 | 19 | 19.50 | 5 |
| SUP0008 | 26 | 26.55 | 4 |
| SUP0003 | 16 | 16.53 | 4 |
| SUP0006 | 10 | 10.50 | 3 |
| SUP0007 | 12 | 12.53 | 5 |
| SUP0004 | 18 | 18.50 | 3 |
| SUP0002 | 10 | 10.52 | 5 |

## Dependency risk
| Measure | Result |
|---|---|
| Largest supplier share | 12.90% |
| Top 2 suppliers share | 25.54% |
| HHI | 1,250 (the lowest possible with 8 suppliers) |
| Suppliers per product | All 30 products bought from all 8 suppliers |

## Findings
- Spend is spread almost equally across the 8 suppliers, so there is no supplier dependency risk and no single-source product.
- Delivery performance is very similar across suppliers: on-time delivery ranges from 84.20% to 85.33% and cancellations from 9.41% to 10.28%.
- Actual lead time is about 0.5 days longer than the stated lead time for every supplier.
- The reliability score in the suppliers table is not supported by delivery data (correlation with on-time % is -0.36 across only 8 suppliers). For example, SUP0005 has a score of 3 but the highest on-time %.
- Purchase spend is about 13 to 14 times delivered sales, which is consistent with the high stock levels found in Weeks 5 and 6.
- Purchase order line totals match header totals for all orders.

## Limitations
- Differences between suppliers are small, so rankings should not be over-interpreted.
- The correlation uses only 8 suppliers.
- On-time delivery is measured against the expected delivery date in each order.

## Recommendations
- Review how reliability scores are assigned, since delivery data does not support them.
- Plan purchasing against demand, because buying far exceeds sales.
