# Week 8: Customer Analytics Summary

Covers 500 customers using delivered sales orders (18,033 orders). Order values exclude GST and the currency is not stated in the data. RFM is calculated at a snapshot date of 1 January 2025, one day after the last delivered order.

## RFM values
| Measure | Minimum | Median | Maximum |
|---|---|---|---|
| Recency (days since last order) | 1 | 47 | 359 |
| Frequency (delivered orders) | 21 | 36 | 56 |
| Monetary (delivered sales) | 17.7 million | 45.3 million | 85.0 million |

Mean recency is 61.9 days, mean frequency 36.1 orders and mean monetary value 45.9 million.

## Segments
R, F and M are scored 1 to 3 (3 is best) by splitting customers into three equal groups, so segments are relative.

| Segment | Rule | Customers | Sales (billion) | Sales share |
|---|---|---|---|---|
| Others | Everything else | 183 | 7.13 | 31.06% |
| Champion | R = 3, F 2 or 3, M 2 or 3 | 100 | 5.33 | 23.21% |
| Loyal | F 2 or 3, M 2 or 3 | 99 | 5.09 | 22.15% |
| At Risk | R = 1, F 2 or 3, M 2 or 3 | 75 | 3.92 | 17.08% |
| Lost | R = 1, F = 1, M = 1 | 43 | 1.49 | 6.50% |

Segment sales add up to 22,958,987,430, the total delivered sales.

## Customers with no recent order
| No order for more than | Customers |
|---|---|
| 90 days | 115 |
| 120 days | 67 |
| 180 days | 25 |

The average gap between orders is about 61 days (six years of data divided by 36 orders), so the At Risk segment includes customers who have been silent for only about 72 days.

## Sales by customer type
| Customer type | Customers | Orders | Sales (billion) | Share | Average order value |
|---|---|---|---|---|---|
| Government | 114 | 4,075 | 5.05 | 21.99% | 1,239,103 |
| Corporate | 104 | 3,672 | 4.72 | 20.55% | 1,284,685 |
| Dealer | 99 | 3,633 | 4.68 | 20.40% | 1,289,041 |
| Fleet Owner | 95 | 3,457 | 4.41 | 19.22% | 1,276,224 |
| Retail | 88 | 3,196 | 4.10 | 17.85% | 1,282,004 |

## Sales by channel
| Channel | Share |
|---|---|
| Field Sales | 25.38% |
| Counter Sale | 25.18% |
| Dealer Network | 25.02% |
| Online | 24.43% |

## Concentration
- The top 10 customers account for 3.23% of sales.
- The top 20% of customers (100 customers) account for 26.63% of sales.

## Top 10 At Risk customers by sales
| Customer | Type | Days since last order | Orders | Sales |
|---|---|---|---|---|
| C0288 | Dealer | 75 | 55 | 76,291,160 |
| C0110 | Dealer | 194 | 42 | 71,230,450 |
| C0083 | Dealer | 89 | 45 | 70,378,740 |
| C0254 | Dealer | 98 | 48 | 70,227,620 |
| C0207 | Corporate | 80 | 45 | 68,312,200 |
| C0440 | Retail | 72 | 44 | 64,680,520 |
| C0221 | Dealer | 118 | 44 | 64,336,800 |
| C0076 | Government | 87 | 45 | 62,759,940 |
| C0197 | Government | 75 | 47 | 60,798,070 |
| C0103 | Dealer | 125 | 40 | 59,164,240 |

## Data check
| Check | Result |
|---|---|
| total_purchase_value equals delivered sales | 0% of customers |
| last_purchase_date equals last delivered order | 0.2% of customers |
| Median of total_purchase_value divided by delivered sales | 0.052 |

## Findings
- Sales are spread evenly across customers, customer types and channels. No customer or group is a major dependency.
- Most customers ordered recently. Only 25 customers (5%) have had no order for more than 180 days, and these are the clearest retention concern.
- The customers table columns total_purchase_value and last_purchase_date do not agree with order data, so RFM was calculated from delivered sales orders.
- Differences between segments, types and channels are small, so they should not be over-interpreted.

## Limitations
- RFM scores are relative (three equal groups), so segment names describe position within this customer base.
- Orders are counted by delivery status only; returns and payments are not considered.

## Recommendations
- Contact the 25 customers with no order for more than 180 days, starting with the highest-value ones.
- Review the At Risk dealers, who make up most of the top 10 At Risk customers.
- Correct or stop using the customers table summary columns.
