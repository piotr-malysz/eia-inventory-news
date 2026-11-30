# Results

## Nowcast accuracy

| Stock | Expectation | weeks | from | RMSE | RMSE vs 5y | DM t | sign hit |
|---|---:|---:|---:|---:|---:|---:|---:|
| crude | zero | 1610 | 1995-11-10 | 4479 | 0.999 | 0.06 |  |
| crude | last | 1610 | 1995-11-10 | 5583 | 1.246 | -9.25 | 58.0% |
| crude | five_year | 1610 | 1995-11-10 | 4483 | 1.000 |  | 61.3% |
| crude | model | 1610 | 1995-11-10 | 4169 | 0.930 | 4.76 | 64.7% |
| gasoline | zero | 1393 | 2000-01-07 | 2855 | 1.172 | -5.75 |  |
| gasoline | last | 1393 | 2000-01-07 | 3020 | 1.239 | -8.34 | 63.5% |
| gasoline | five_year | 1393 | 2000-01-07 | 2437 | 1.000 |  | 66.4% |
| gasoline | model | 1393 | 2000-01-07 | 2326 | 0.955 | 3.47 | 67.8% |
| distillate | zero | 1610 | 1995-11-10 | 2488 | 1.169 | -5.91 |  |
| distillate | last | 1610 | 1995-11-10 | 2635 | 1.238 | -7.08 | 63.7% |
| distillate | five_year | 1610 | 1995-11-10 | 2129 | 1.000 |  | 67.8% |
| distillate | model | 1610 | 1995-11-10 | 2075 | 0.975 | 1.58 | 70.2% |
| cushing | zero | 649 | 2014-04-11 | 1407 | 0.930 | 2.80 |  |
| cushing | last | 649 | 2014-04-11 | 1332 | 0.880 | 2.19 | 65.6% |
| cushing | five_year | 649 | 2014-04-11 | 1513 | 1.000 |  | 53.5% |
| cushing | model | 649 | 2014-04-11 | 1196 | 0.790 | 4.64 | 65.6% |
| gas | zero | 454 | 2018-01-05 | 99 | 2.220 | -7.91 |  |
| gas | last | 454 | 2018-01-05 | 52 | 1.177 | -3.24 | 92.7% |
| gas | five_year | 454 | 2018-01-05 | 45 | 1.000 |  | 95.2% |
| gas | model | 454 | 2018-01-05 | 41 | 0.928 | 2.35 | 94.3% |

## Release-day reaction (% per 1 sd surprise)

| Stock | Future | Expectation | beta | t | R² | n |
|---|---:|---:|---:|---:|---:|---:|
| crude | WTI | zero | -0.29 | -2.98 | 1.0% | 920 |
| crude | WTI | last | -0.37 | -4.24 | 1.7% | 920 |
| crude | WTI | five_year | -0.35 | -3.49 | 1.5% | 920 |
| crude | WTI | model | -0.41 | -4.70 | 2.1% | 920 |
| crude | Brent | zero | -0.24 | -2.85 | 1.0% | 1000 |
| crude | Brent | last | -0.30 | -4.00 | 1.5% | 1000 |
| crude | Brent | five_year | -0.29 | -3.27 | 1.4% | 1000 |
| crude | Brent | model | -0.35 | -4.38 | 2.0% | 1000 |
| crude | RBOB | zero | -0.03 | -0.29 | 0.0% | 890 |
| crude | RBOB | last | -0.18 | -2.20 | 0.5% | 890 |
| crude | RBOB | five_year | -0.12 | -1.05 | 0.2% | 890 |
| crude | RBOB | model | -0.18 | -1.96 | 0.5% | 890 |
| crude | ULSD | zero | -0.19 | -2.36 | 0.6% | 972 |
| crude | ULSD | last | -0.18 | -2.38 | 0.5% | 972 |
| crude | ULSD | five_year | -0.22 | -2.32 | 0.8% | 972 |
| crude | ULSD | model | -0.23 | -2.80 | 0.9% | 972 |
| crude | Gasoil | zero | -0.33 | -4.50 | 2.3% | 990 |
| crude | Gasoil | last | -0.21 | -2.89 | 0.9% | 990 |
| crude | Gasoil | five_year | -0.42 | -5.61 | 3.6% | 990 |
| crude | Gasoil | model | -0.37 | -5.31 | 2.8% | 990 |
| crude | Henry Hub gas | zero | -0.17 | -1.74 | 0.3% | 1000 |
| crude | Henry Hub gas | last | -0.07 | -0.68 | 0.0% | 1000 |
| crude | Henry Hub gas | five_year | -0.15 | -1.48 | 0.2% | 1000 |
| crude | Henry Hub gas | model | -0.17 | -1.67 | 0.3% | 1000 |
| gasoline | WTI | zero | -0.09 | -0.86 | 0.1% | 920 |
| gasoline | WTI | last | -0.19 | -2.16 | 0.5% | 920 |
| gasoline | WTI | five_year | -0.17 | -1.59 | 0.4% | 920 |
| gasoline | WTI | model | -0.10 | -0.95 | 0.1% | 920 |
| gasoline | Brent | zero | -0.17 | -2.01 | 0.5% | 1000 |
| gasoline | Brent | last | -0.21 | -2.70 | 0.7% | 1000 |
| gasoline | Brent | five_year | -0.23 | -2.75 | 0.9% | 1000 |
| gasoline | Brent | model | -0.18 | -2.17 | 0.5% | 1000 |
| gasoline | RBOB | zero | -0.45 | -5.20 | 2.8% | 890 |
| gasoline | RBOB | last | -0.54 | -5.76 | 3.9% | 890 |
| gasoline | RBOB | five_year | -0.61 | -6.59 | 4.8% | 890 |
| gasoline | RBOB | model | -0.58 | -6.03 | 4.4% | 890 |
| gasoline | ULSD | zero | -0.19 | -2.44 | 0.6% | 972 |
| gasoline | ULSD | last | -0.15 | -2.09 | 0.4% | 972 |
| gasoline | ULSD | five_year | -0.24 | -2.70 | 0.9% | 972 |
| gasoline | ULSD | model | -0.19 | -2.44 | 0.6% | 972 |
| gasoline | Gasoil | zero | -0.18 | -2.48 | 0.7% | 990 |
| gasoline | Gasoil | last | -0.17 | -2.56 | 0.6% | 990 |
| gasoline | Gasoil | five_year | -0.20 | -2.57 | 0.8% | 990 |
| gasoline | Gasoil | model | -0.20 | -2.69 | 0.9% | 990 |
| gasoline | Henry Hub gas | zero | -0.04 | -0.34 | 0.0% | 1000 |
| gasoline | Henry Hub gas | last | 0.03 | 0.34 | 0.0% | 1000 |
| gasoline | Henry Hub gas | five_year | -0.16 | -1.58 | 0.3% | 1000 |
| gasoline | Henry Hub gas | model | -0.09 | -0.90 | 0.1% | 1000 |
| distillate | WTI | zero | -0.02 | -0.17 | 0.0% | 920 |
| distillate | WTI | last | -0.08 | -0.83 | 0.1% | 920 |
| distillate | WTI | five_year | -0.06 | -0.57 | 0.0% | 920 |
| distillate | WTI | model | -0.02 | -0.17 | 0.0% | 920 |
| distillate | Brent | zero | -0.10 | -1.13 | 0.2% | 1000 |
| distillate | Brent | last | -0.15 | -1.87 | 0.4% | 1000 |
| distillate | Brent | five_year | -0.14 | -1.60 | 0.3% | 1000 |
| distillate | Brent | model | -0.13 | -1.36 | 0.3% | 1000 |
| distillate | RBOB | zero | -0.09 | -0.75 | 0.1% | 890 |
| distillate | RBOB | last | -0.15 | -1.62 | 0.3% | 890 |
| distillate | RBOB | five_year | -0.04 | -0.32 | 0.0% | 890 |
| distillate | RBOB | model | -0.06 | -0.38 | 0.0% | 890 |
| distillate | ULSD | zero | -0.37 | -3.80 | 2.2% | 972 |
| distillate | ULSD | last | -0.38 | -4.33 | 2.3% | 972 |
| distillate | ULSD | five_year | -0.43 | -5.05 | 3.0% | 972 |
| distillate | ULSD | model | -0.45 | -4.84 | 3.3% | 972 |
| distillate | Gasoil | zero | -0.40 | -5.17 | 3.3% | 990 |
| distillate | Gasoil | last | -0.34 | -5.09 | 2.4% | 990 |
| distillate | Gasoil | five_year | -0.40 | -5.29 | 3.3% | 990 |
| distillate | Gasoil | model | -0.44 | -5.39 | 3.9% | 990 |
| distillate | Henry Hub gas | zero | -0.16 | -1.53 | 0.3% | 1000 |
| distillate | Henry Hub gas | last | -0.09 | -0.81 | 0.1% | 1000 |
| distillate | Henry Hub gas | five_year | -0.30 | -2.65 | 0.9% | 1000 |
| distillate | Henry Hub gas | model | -0.26 | -2.18 | 0.6% | 1000 |
| cushing | WTI | zero | 0.15 | 0.89 | 0.2% | 500 |
| cushing | WTI | last | -0.15 | -1.24 | 0.2% | 500 |
| cushing | WTI | five_year | 0.22 | 1.42 | 0.5% | 500 |
| cushing | WTI | model | -0.07 | -0.56 | 0.1% | 500 |
| cushing | Brent | zero | 0.11 | 0.79 | 0.2% | 544 |
| cushing | Brent | last | -0.05 | -0.43 | 0.0% | 544 |
| cushing | Brent | five_year | 0.17 | 1.30 | 0.4% | 544 |
| cushing | Brent | model | -0.01 | -0.05 | 0.0% | 544 |
| cushing | RBOB | zero | 0.39 | 2.14 | 1.8% | 526 |
| cushing | RBOB | last | -0.01 | -0.05 | 0.0% | 526 |
| cushing | RBOB | five_year | 0.42 | 2.41 | 2.0% | 526 |
| cushing | RBOB | model | 0.17 | 1.40 | 0.3% | 526 |
| cushing | ULSD | zero | 0.09 | 0.80 | 0.1% | 526 |
| cushing | ULSD | last | 0.04 | 0.39 | 0.0% | 526 |
| cushing | ULSD | five_year | 0.14 | 1.19 | 0.3% | 526 |
| cushing | ULSD | model | 0.07 | 0.69 | 0.1% | 526 |
| cushing | Gasoil | zero | -0.16 | -1.33 | 0.4% | 539 |
| cushing | Gasoil | last | 0.04 | 0.44 | 0.0% | 539 |
| cushing | Gasoil | five_year | -0.09 | -0.78 | 0.1% | 539 |
| cushing | Gasoil | model | -0.06 | -0.57 | 0.1% | 539 |
| cushing | Henry Hub gas | zero | -0.13 | -0.87 | 0.2% | 543 |
| cushing | Henry Hub gas | last | 0.05 | 0.31 | 0.0% | 543 |
| cushing | Henry Hub gas | five_year | -0.11 | -0.73 | 0.1% | 543 |
| cushing | Henry Hub gas | model | -0.07 | -0.41 | 0.0% | 543 |
| gas | Henry Hub gas | zero | -0.02 | -0.07 | 0.0% | 362 |
| gas | Henry Hub gas | last | -0.21 | -1.03 | 0.3% | 362 |
| gas | Henry Hub gas | five_year | -0.18 | -0.84 | 0.2% | 362 |
| gas | Henry Hub gas | model | -0.23 | -1.11 | 0.3% | 362 |
| gas | WTI | zero | -0.02 | -0.17 | 0.0% | 349 |
| gas | WTI | last | 0.04 | 0.28 | 0.0% | 349 |
| gas | WTI | five_year | -0.05 | -0.42 | 0.0% | 349 |
| gas | WTI | model | -0.01 | -0.08 | 0.0% | 349 |

## joint_petroleum

| Future | Expectation | crude beta | t | gasoline beta | t | distillate beta | t | R² | n |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| WTI | five_year | -0.35 | -3.54 | -0.17 | -1.36 | -0.02 | -0.13 | 1.9% | 920 |
| Brent | five_year | -0.30 | -3.37 | -0.21 | -2.32 | -0.08 | -0.83 | 2.5% | 1000 |
| RBOB | five_year | -0.14 | -1.21 | -0.65 | -6.42 | 0.14 | 0.97 | 5.3% | 890 |
| ULSD | five_year | -0.22 | -2.42 | -0.13 | -1.27 | -0.39 | -3.99 | 4.0% | 972 |
| Gasoil | five_year | -0.42 | -5.92 | -0.10 | -1.24 | -0.38 | -4.65 | 7.2% | 990 |
| WTI | model | -0.41 | -4.68 | -0.09 | -0.78 | 0.00 | 0.02 | 2.2% | 920 |
| Brent | model | -0.35 | -4.40 | -0.15 | -1.71 | -0.08 | -0.86 | 2.7% | 1000 |
| RBOB | model | -0.18 | -1.96 | -0.61 | -6.18 | 0.11 | 0.69 | 5.1% | 890 |
| ULSD | model | -0.23 | -2.85 | -0.07 | -0.74 | -0.43 | -4.12 | 4.2% | 972 |
| Gasoil | model | -0.37 | -5.50 | -0.08 | -1.08 | -0.41 | -4.90 | 6.9% | 990 |

## joint_petroleum_cushing

| Future | crude beta | t | gasoline beta | t | distillate beta | t | cushing beta | t | R² | n |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| WTI | -0.31 | -3.09 | -0.05 | -0.28 | 0.05 | 0.25 | 0.01 | 0.04 | 1.4% | 500 |
| Brent | -0.30 | -3.12 | -0.12 | -0.94 | -0.03 | -0.26 | 0.06 | 0.58 | 2.0% | 544 |
| RBOB | -0.18 | -1.68 | -0.45 | -3.36 | 0.19 | 0.85 | 0.22 | 1.71 | 3.1% | 526 |
| ULSD | -0.19 | -1.80 | -0.06 | -0.49 | -0.39 | -2.67 | 0.09 | 0.92 | 3.5% | 526 |
| Gasoil | -0.32 | -3.75 | -0.14 | -1.22 | -0.39 | -3.41 | -0.00 | -0.04 | 6.4% | 539 |

## State dependence (returns in ex-ante sd)

| Stock | Future | beta | beta x gap | t | low stocks | t | normal | t | high stocks | t | n |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| crude | WTI | -0.19 | -0.09 | -2.51 | -0.09 | -1.62 | -0.27 | -4.10 | -0.23 | -3.56 | 920 |
| gasoline | RBOB | -0.30 | 0.00 | 0.09 | -0.26 | -4.01 | -0.38 | -5.92 | -0.28 | -4.64 | 880 |
| distillate | ULSD | -0.23 | 0.02 | 0.52 | -0.29 | -4.81 | -0.14 | -2.38 | -0.25 | -4.04 | 972 |
| cushing | WTI | -0.06 | 0.10 | 1.70 | -0.16 | -1.66 | -0.12 | -1.83 | 0.10 | 1.10 | 500 |
| gas | Henry Hub gas | -0.07 | 0.03 | 0.45 | -0.14 | -1.66 | -0.01 | -0.10 | -0.08 | -0.74 | 362 |

## Before and after the release

| Stock | Future | day -1 | t | day 0 | t | days +1..+5 | t |
|---|---:|---:|---:|---:|---:|---:|---:|
| crude | WTI | -0.09 | -1.12 | -0.41 | -4.70 | -0.36 | -1.15 |
| gasoline | RBOB | -0.04 | -0.48 | -0.58 | -6.03 | -0.16 | -0.91 |
| distillate | ULSD | -0.11 | -0.72 | -0.45 | -4.84 | -0.02 | -0.10 |
| cushing | WTI | -0.30 | -2.14 | -0.07 | -0.56 | -0.43 | -0.84 |
| gas | Henry Hub gas | -0.44 | -2.04 | -0.23 | -1.11 | 0.35 | 0.67 |

## Release days vs other days

| Future | Report | Period | release days | mean % (release) | mean % (other) | t (diff) | share of variance | variance ratio |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Henry Hub gas | gas | 2002-2019 | 762 | -0.402 | -0.011 | -3.03 | 24.7% | 1.29 |
| Henry Hub gas | gas | 2020-2026 | 279 | -0.300 | 0.029 | -1.19 | 21.9% | 1.11 |
| Henry Hub gas | gas | all | 1041 | -0.375 | 0.000 | -3.16 | 23.5% | 1.21 |
| WTI | gas | 2002-2019 | 737 | 0.078 | -0.014 | 1.03 | 20.5% | 1.00 |
| WTI | gas | 2020-2026 | 272 | 0.355 | -0.045 | 1.47 | 19.7% | 0.95 |
| WTI | gas | all | 1009 | 0.152 | -0.022 | 1.77 | 20.1% | 0.98 |
| WTI | petroleum | 2004-2019 | 653 | 0.059 | -0.031 | 0.87 | 24.4% | 1.33 |
| WTI | petroleum | 2020-2026 | 268 | 0.021 | 0.027 | -0.02 | 17.1% | 0.84 |
| WTI | petroleum | all | 921 | 0.048 | -0.014 | 0.62 | 20.6% | 1.07 |
| Brent | petroleum | 2004-2019 | 712 | 0.096 | -0.019 | 1.29 | 24.2% | 1.26 |
| Brent | petroleum | 2020-2026 | 289 | 0.028 | 0.054 | -0.15 | 19.8% | 0.98 |
| Brent | petroleum | all | 1001 | 0.076 | 0.002 | 0.90 | 22.3% | 1.14 |
| RBOB | petroleum | 2004-2019 | 611 | 0.122 | 0.034 | 0.86 | 26.2% | 1.38 |
| RBOB | petroleum | 2020-2026 | 280 | 0.263 | 0.054 | 0.95 | 23.3% | 1.18 |
| RBOB | petroleum | all | 891 | 0.167 | 0.040 | 1.28 | 24.8% | 1.28 |
| ULSD | petroleum | 2004-2019 | 692 | 0.145 | -0.022 | 2.01 | 24.9% | 1.28 |
| ULSD | petroleum | 2020-2026 | 281 | 0.135 | 0.085 | 0.25 | 26.4% | 1.38 |
| ULSD | petroleum | all | 973 | 0.142 | 0.009 | 1.61 | 25.6% | 1.32 |
| Gasoil | petroleum | 2004-2019 | 703 | 0.079 | -0.002 | 1.07 | 19.2% | 0.94 |
| Gasoil | petroleum | 2020-2026 | 288 | 0.112 | 0.112 | -0.00 | 19.7% | 0.98 |
| Gasoil | petroleum | all | 991 | 0.089 | 0.031 | 0.73 | 19.5% | 0.96 |
| Henry Hub gas | petroleum | 2004-2019 | 711 | -0.004 | -0.135 | 1.14 | 17.8% | 0.85 |
| Henry Hub gas | petroleum | 2020-2026 | 290 | 0.011 | -0.032 | 0.15 | 18.4% | 0.88 |
| Henry Hub gas | petroleum | all | 1001 | 0.000 | -0.105 | 0.91 | 18.1% | 0.87 |

## Natural gas by weekday

| Period | Day | mean % | t | n |
|---|---:|---:|---:|---:|
| 2002-2019 | Mon | -0.145 | -1.10 | 830 |
| 2002-2019 | Tue | 0.052 | 0.56 | 909 |
| 2002-2019 | Wed | 0.026 | 0.28 | 908 |
| 2002-2019 | Thu | -0.415 | -3.73 | 893 |
| 2002-2019 | Fri | -0.065 | -0.75 | 875 |
| 2020-2026 | Mon | 0.284 | 0.90 | 305 |
| 2020-2026 | Tue | -0.093 | -0.41 | 337 |
| 2020-2026 | Wed | 0.082 | 0.35 | 335 |
| 2020-2026 | Thu | -0.338 | -1.36 | 329 |
| 2020-2026 | Fri | -0.208 | -1.09 | 326 |

## Release-day strategy, natural gas

| Period | Strategy | cost bp/side | ann. return | ann. vol | Sharpe | t |
|---|---:|---:|---:|---:|---:|---:|
| 2002-2019 | short on release days only | 0 | 13.6% | 21.7% | 0.70 | 2.92 |
| 2002-2019 | buy and hold | 0 | -23.8% | 49.2% | -0.31 | -1.29 |
| 2020-2026 | short on release days only | 0 | 2.8% | 31.2% | 0.27 | 0.68 |
| 2020-2026 | buy and hold | 0 | -13.8% | 71.5% | 0.14 | 0.36 |
| all | short on release days only | 0 | 10.6% | 24.6% | 0.54 | 2.65 |
| all | buy and hold | 0 | -21.2% | 56.1% | -0.15 | -0.73 |
| 2002-2019 | short on release days only | 2 | 11.7% | 21.7% | 0.62 | 2.59 |
| 2002-2019 | buy and hold | 2 | -23.8% | 49.2% | -0.31 | -1.29 |
| 2020-2026 | short on release days only | 2 | 1.0% | 31.2% | 0.21 | 0.54 |
| 2020-2026 | buy and hold | 2 | -13.8% | 71.5% | 0.14 | 0.36 |
| all | short on release days only | 2 | 8.7% | 24.6% | 0.47 | 2.30 |
| all | buy and hold | 2 | -21.2% | 56.1% | -0.15 | -0.73 |
| 2002-2019 | short on release days only | 5 | 8.8% | 21.6% | 0.50 | 2.08 |
| 2002-2019 | buy and hold | 5 | -23.8% | 49.2% | -0.31 | -1.29 |
| 2020-2026 | short on release days only | 5 | -1.5% | 31.2% | 0.13 | 0.33 |
| 2020-2026 | buy and hold | 5 | -13.8% | 71.5% | 0.14 | 0.36 |
| all | short on release days only | 5 | 5.9% | 24.6% | 0.36 | 1.79 |
| all | buy and hold | 5 | -21.2% | 56.1% | -0.15 | -0.73 |

## Do relative inventories predict returns?

| Stock | Future | horizon (days) | slope (full) | t | OOS from | R² OOS | CW t | CW p | SR timing | SR long |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| crude | WTI | 5 | 0.002 | 0.15 | 1995-08-02 | -0.3% | -1.24 | 0.893 | -0.07 | 0.34 |
| gasoline | RBOB | 5 | 0.060 | 1.62 | 2011-01-12 | 0.1% | 1.03 | 0.152 | 0.07 | 0.62 |
| distillate | ULSD | 5 | 0.001 | 0.13 | 1993-08-18 | -0.2% | -0.83 | 0.796 | 0.52 | 0.61 |
| cushing | WTI - Brent | 5 | 0.006 | 2.40 | 2014-12-03 | 0.4% | 1.70 | 0.044 | 0.34 | -0.19 |
| gas | Henry Hub gas | 5 | -0.006 | -0.31 | 2018-01-25 | -0.3% | -1.83 | 0.967 | -0.44 | 0.21 |
| crude | WTI | 20 | -0.010 | -0.20 | 1995-08-02 | -1.2% | -1.31 | 0.905 | -0.13 | 0.36 |
| gasoline | RBOB | 20 | 0.353 | 2.53 | 2011-01-12 | 0.7% | 1.78 | 0.037 | 0.27 | 0.62 |
| distillate | ULSD | 20 | 0.003 | 0.10 | 1993-08-18 | -0.8% | -0.39 | 0.650 | 0.49 | 0.62 |
| cushing | WTI - Brent | 20 | 0.011 | 1.39 | 2014-12-03 | -0.1% | 0.60 | 0.276 | 0.20 | -0.18 |
| gas | Henry Hub gas | 20 | -0.039 | -0.57 | 2018-01-25 | -1.1% | -1.65 | 0.951 | -0.33 | 0.23 |
| crude | WTI | 60 | -0.055 | -0.48 | 1995-08-02 | -1.7% | 0.46 | 0.321 | 0.00 | 0.36 |
| gasoline | RBOB | 60 | 0.394 | 1.25 | 2011-01-12 | -2.0% | 0.16 | 0.435 | 0.50 | 0.61 |
| distillate | ULSD | 60 | -0.056 | -0.69 | 1993-08-18 | -1.7% | 0.39 | 0.349 | 0.33 | 0.62 |
| cushing | WTI - Brent | 60 | 0.012 | 0.72 | 2014-12-03 | -1.1% | -0.53 | 0.703 | 0.19 | -0.19 |
| gas | Henry Hub gas | 60 | -0.008 | -0.05 | 2018-01-25 | -3.4% | -2.01 | 0.978 | -0.34 | 0.22 |
