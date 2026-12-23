# Week 11: Anomaly Detection and Strategy Recommendations

Anomalies were found with the z-score method: z = (value - average) / standard deviation. A value is flagged when it is more than the threshold number of standard deviations from the average. The threshold is 3 for most checks and 2 for monthly sales (only 72 months). All flagged rows are saved in `anomalies.csv`. A flag means "worth checking", not "error".

## Results
| Check | Rows checked | Anomalies | % flagged |
|---|---|---|---|
| Monthly sales (\|z\| > 2) | 72 | 2 | 2.78 |
| Order value (\|z\| > 3) | 18,033 | 220 | 1.22 |
| Product demand per month (\|z\| > 3) | 2,160 | 4 | 0.19 |
| Delivery delay (z > 3) | 21,630 | 931 | 4.30 |
| Stock adjustment quantity (\|z\| > 3) | 2,454 | 0 | 0.00 |

Total flagged rows: 1,157. The stock ledger has no negative running balance.

## Findings
**Monthly sales.** July 2020 was high at 407.5M (average 318.9M, z = 3.38, about 28% above average). February 2019 was low at 258.2M (z = -2.31, about 19% below average).

**Order value.** Orders above about 4.5M are flagged. The largest is SO-246196 (18 Feb 2020) at 8,169,760, which is 6.4 times the average order value of 1,273,165. The next four are SO-624611, SO-929145, SO-786016 and SO-667806, each between 7.1M and 7.8M.

**Product demand.** Four product-months are unusually high: P003 (Aug 2020, 926 units against an average of 579), P013 (Aug 2020, 893 against 555), P010 (Sep 2023, 884 against 587) and P020 (Nov 2020, 849 against 568). Two of the four fall in August 2020.

**Delivery delay.** Delay ranges from -3 to 7 days with an average of 0.51 days and a standard deviation of 1.72. Deliveries 6 or 7 days late are flagged (931 purchase orders). The share flagged is higher than the usual 0.3% because delays are spread over a short range. A delay of 7 days is statistically unusual here but small for the business.

**Stock adjustments.** No unusual adjustment quantities and no negative balances.

## Strategy recommendations
| Priority | Recommendation | Evidence |
|---|---|---|
| 1 | Check the stock and ledger data with the data owner before any inventory decision. If the figures are real, pause new purchase orders and review buying volume | Stock is 333 times maximum stock; ledger IN is 18 times OUT; all 180 records are overstocked (Weeks 5, 6, 10) |
| 2 | Protect supply of the two top products, Engine Block EB-600 and Transmission Assembly TA-800, and watch their demand every month | They give about 36% of sales (Weeks 4, 10) |
| 3 | Find out why 2024 sales were lower: by product, month and customer group | 2024 is 3.8% below 2023 and 6.1% below 2020 (Weeks 3, 10) |
| 4 | Contact the 75 At Risk and 43 Lost customers with a win-back offer | 23.6% of customers are At Risk or Lost (Weeks 8, 10) |
| 5 | Find out why Central and North East regions have very low sales (about 0.5bn each, against 7bn for South) | Week 10 customer dashboard |
| 6 | Set delivery targets with all 8 suppliers. Late delivery (about 15%) and cancellation (about 10%) are similar everywhere, so no supplier stands out | On-time 84.90%, cancellation 9.88% (Weeks 3, 7) |
| 7 | Use the stated lead time when planning, because actual lead time is only about 0.5 day longer. Do not use the reliability score, which is not supported by delivery data | Week 7 |
| 8 | Review flagged orders above about 4.5M and flagged delays each month, and add business targets to the KPI framework | Weeks 10, 11 |

## Limitations
- The z-score method works best when data is roughly bell-shaped. Delays have a short range, so more rows are flagged than usual.
- Thresholds (3 and 2) are a choice. A lower threshold flags more rows and a higher one flags fewer.
- The data does not say why an order or month was unusual, so causes need to be checked in the business.
- Recommendation 1 depends on stock data that looks unrealistic. The other recommendations are based on data that agreed across several weeks.
