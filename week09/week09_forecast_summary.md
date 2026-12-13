# Week 9: Forecasting and Reorder Summary

Covers 30 products using delivered sales orders. Units are quantities sold; the currency is not stated in the data.

## Demand by year (units)
| Year | Units |
|---|---|
| 2019 | 207,925 |
| 2020 | 212,007 |
| 2021 | 208,269 |
| 2022 | 202,242 |
| 2023 | 204,638 |
| 2024 | 199,858 |

Demand in 2024 was 2.3% lower than 2023 and 5.7% lower than 2020.

## Forecast backtest
Each method learned from 2019 to 2023 and predicted 2024, which was then compared with actual 2024 demand. Lower error is better.

| Method | Error per product and month | Error of monthly total |
|---|---|---|
| Average of all history | 13.36% | 5.32% |
| Average of last 12 months | 13.70% | 5.06% |
| Average of last 3 months | 14.89% | 5.00% |
| Same month last year | 17.53% | 7.09% |

The average of all history had the lowest product-level error, but the first three methods are close. Repeating the same month of the previous year was the worst, so no monthly seasonal pattern was found.

## Forecast for 2025
- 17,152 units per month for all products combined (flat, because no trend or seasonality was found)
- 205,824 units for the year, about 3.0% above 2024 actual demand (199,858)

## Safety stock and reorder point
Based on daily demand in 2024 at company level, with lead time from the products table.

- Safety stock = 1.65 x standard deviation of daily demand x square root of lead time (about 95% service level)
- Reorder point = average daily demand x lead time + safety stock
- Days of cover = current stock (all branches) / average daily demand

| Product | Average daily demand | Lead time (days) | Safety stock | Reorder point | Current stock | Days of cover |
|---|---|---|---|---|---|---|
| Hydraulic Pump HP-300 | 18.10 | 21 | 131.66 | 511.73 | 643,984 | 35,582 |
| Engine Oil Filter OF-90 | 19.45 | 7 | 81.41 | 217.57 | 655,012 | 33,675 |
| Air Filter AF-120 | 18.35 | 7 | 79.29 | 207.72 | 650,115 | 35,434 |
| Track Chain TC-45 | 18.25 | 30 | 163.73 | 711.27 | 638,882 | 35,005 |
| Fuel Injector FI-220 | 16.76 | 18 | 120.12 | 421.79 | 658,820 | 39,310 |
| Alternator ALT-500 | 19.53 | 20 | 138.12 | 528.77 | 647,154 | 33,132 |
| Hydraulic Hose HH-60 | 18.27 | 10 | 89.95 | 272.65 | 656,823 | 35,950 |
| Bucket Tooth BT-10 | 18.41 | 12 | 96.66 | 317.61 | 624,694 | 33,928 |
| Starter Motor SM-700 | 17.30 | 22 | 128.98 | 509.47 | 631,941 | 36,539 |
| Turbocharger TB-900 | 17.63 | 28 | 148.49 | 642.17 | 661,248 | 37,505 |
| Hydraulic Cylinder HC-200 | 18.92 | 24 | 134.40 | 588.50 | 650,389 | 34,374 |
| Brake Pad BP-40 | 17.25 | 10 | 79.81 | 252.30 | 663,107 | 38,444 |
| Seal Kit SK-15 | 18.31 | 9 | 83.82 | 248.62 | 634,580 | 34,655 |
| Transmission Assembly TA-800 | 18.55 | 35 | 179.46 | 828.58 | 661,663 | 35,676 |
| Engine Block EB-600 | 17.32 | 40 | 182.11 | 875.01 | 632,583 | 36,518 |
| Radiator RD-250 | 19.08 | 16 | 123.95 | 429.31 | 633,960 | 33,218 |
| Fan Belt FB-30 | 18.69 | 5 | 67.10 | 160.56 | 659,066 | 35,261 |
| Wheel Rim WR-24 | 17.40 | 20 | 135.53 | 483.56 | 650,455 | 37,379 |
| Swing Motor SWM-350 | 16.73 | 24 | 138.17 | 539.75 | 622,249 | 37,189 |
| Pivot Pin PP-12 | 17.74 | 8 | 81.20 | 223.14 | 625,266 | 35,240 |
| Boom Cylinder BC-400 | 18.70 | 26 | 149.48 | 635.66 | 630,617 | 33,724 |
| Control Valve CV-75 | 18.11 | 18 | 123.05 | 449.11 | 647,348 | 35,736 |
| Idler Wheel IW-55 | 17.62 | 20 | 127.07 | 479.42 | 661,520 | 37,549 |
| Track Roller TR-60 | 18.14 | 22 | 131.12 | 530.13 | 656,188 | 36,180 |
| Cabin Glass CG-20 | 17.41 | 14 | 102.80 | 346.50 | 651,781 | 37,443 |
| Grease Cartridge GC-5 | 17.71 | 4 | 59.11 | 129.94 | 631,316 | 35,652 |
| O-Ring Set OR-50 | 18.94 | 5 | 62.87 | 157.56 | 630,991 | 33,320 |
| Light Assembly LA-18 | 17.46 | 9 | 82.63 | 239.81 | 624,246 | 35,744 |
| Pressure Sensor PS-90 | 20.41 | 8 | 89.40 | 252.70 | 634,978 | 31,107 |
| Fuel Pump FP-350 | 19.51 | 18 | 120.21 | 471.40 | 632,290 | 32,407 |

## Computed and stated levels
| Product | Computed safety stock | Stated safety stock | Computed reorder point | Stated reorder level |
|---|---|---|---|---|
| Hydraulic Pump HP-300 | 131.66 | 10 | 511.73 | 15 |
| Engine Oil Filter OF-90 | 81.41 | 40 | 217.57 | 80 |
| Air Filter AF-120 | 79.29 | 30 | 207.72 | 60 |
| Track Chain TC-45 | 163.73 | 4 | 711.27 | 8 |
| Fuel Injector FI-220 | 120.12 | 15 | 421.79 | 30 |

## Findings
- No product needs reordering: all 30 have far more stock than their reorder point. The lowest cover is 31,107 days (Pressure Sensor PS-90) and the average is 35,429 days, so there is no stockout risk on current figures.
- Demand is flat across months and fell slightly in 2024. Daily demand is similar for all products (about 17 to 20 units).
- Reorder points range from about 130 to 875 units and depend mostly on lead time. Engine Block EB-600 has the longest lead time (40 days) and the highest reorder point.
- Stated safety stock and reorder levels in the products table are much lower than demand-based levels.
- Incoming units in 2024 (3.31 million in the stock ledger) were about 16.6 times units sold (199,858), consistent with the high stock found in Weeks 5 and 6.
- Sales order quantity in 2024 (199,858) is about 8.5% higher than outgoing units in the stock ledger (182,814). The cause is unknown.

## Limitations
- The backtest covers one year only and the methods are simple averages.
- Demand is calculated at company level, not per branch.
- Stock figures are unverified (see Week 5), so cover days are not realistic.
- The service level of 95% and the use of product lead times are assumptions.

## Recommendations
- Pause new purchase orders until stock quantities are verified.
- Use demand-based reorder points as a reference and review the stated levels in the products table.
- Plan with about 17,000 units per month, reviewing the forecast as new data arrives.
