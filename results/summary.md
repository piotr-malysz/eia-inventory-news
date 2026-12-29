# Results

## Nowcast accuracy

| Stock | Expectation | weeks | from | RMSE | RMSE vs 5y | DM t | sign hit |
|---|---:|---:|---:|---:|---:|---:|---:|
| crude | zero | 1608 | 1995-11-10 | 4480 | 0.999 | 0.05 |  |
| crude | last | 1608 | 1995-11-10 | 5580 | 1.245 | -9.24 | 57.9% |
| crude | five_year | 1608 | 1995-11-10 | 4483 | 1.000 |  | 61.3% |
| crude | model | 1608 | 1995-11-10 | 4172 | 0.931 | 4.74 | 64.7% |
| gasoline | zero | 1391 | 2000-01-07 | 2856 | 1.172 | -5.75 |  |
| gasoline | last | 1391 | 2000-01-07 | 3019 | 1.239 | -8.32 | 63.4% |
| gasoline | five_year | 1391 | 2000-01-07 | 2437 | 1.000 |  | 66.4% |
| gasoline | model | 1391 | 2000-01-07 | 2327 | 0.955 | 3.43 | 67.8% |
| distillate | zero | 1608 | 1995-11-10 | 2489 | 1.169 | -5.92 |  |
| distillate | last | 1608 | 1995-11-10 | 2635 | 1.238 | -7.08 | 63.7% |
| distillate | five_year | 1608 | 1995-11-10 | 2128 | 1.000 |  | 67.8% |
| distillate | model | 1608 | 1995-11-10 | 2075 | 0.975 | 1.57 | 70.3% |
| cushing | zero | 647 | 2014-04-11 | 1407 | 0.929 | 2.80 |  |
| cushing | last | 647 | 2014-04-11 | 1334 | 0.882 | 2.16 | 65.5% |
| cushing | five_year | 647 | 2014-04-11 | 1513 | 1.000 |  | 53.5% |
| cushing | model | 647 | 2014-04-11 | 1197 | 0.791 | 4.62 | 65.5% |
| gas | zero | 453 | 2018-01-05 | 99 | 2.220 | -7.91 |  |
| gas | last | 453 | 2018-01-05 | 52 | 1.175 | -3.21 | 92.9% |
| gas | five_year | 453 | 2018-01-05 | 45 | 1.000 |  | 95.1% |
| gas | model | 453 | 2018-01-05 | 41 | 0.926 | 2.40 | 94.3% |

## Release-day reaction (% per 1 sd surprise)

| Stock | Future | Expectation | beta | t | R² | n |
|---|---:|---:|---:|---:|---:|---:|
| crude | WTI | zero | -0.27 | -2.45 | 0.9% | 989 |
| crude | WTI | last | -0.41 | -4.76 | 2.1% | 989 |
| crude | WTI | five_year | -0.34 | -3.18 | 1.4% | 989 |
| crude | WTI | model | -0.43 | -4.95 | 2.3% | 989 |
| crude | Brent | zero | -0.24 | -2.78 | 0.9% | 993 |
| crude | Brent | last | -0.30 | -4.02 | 1.5% | 993 |
| crude | Brent | five_year | -0.29 | -3.19 | 1.4% | 993 |
| crude | Brent | model | -0.35 | -4.30 | 2.0% | 993 |
| crude | RBOB | zero | -0.06 | -0.52 | 0.1% | 909 |
| crude | RBOB | last | -0.22 | -2.61 | 0.7% | 909 |
| crude | RBOB | five_year | -0.14 | -1.19 | 0.3% | 909 |
| crude | RBOB | model | -0.20 | -2.12 | 0.5% | 909 |
| crude | ULSD | zero | -0.20 | -2.56 | 0.7% | 993 |
| crude | ULSD | last | -0.21 | -2.75 | 0.7% | 993 |
| crude | ULSD | five_year | -0.23 | -2.43 | 0.9% | 993 |
| crude | ULSD | model | -0.25 | -2.96 | 1.0% | 993 |
| crude | Gasoil | zero | -0.33 | -4.41 | 2.2% | 983 |
| crude | Gasoil | last | -0.21 | -2.87 | 0.9% | 983 |
| crude | Gasoil | five_year | -0.42 | -5.57 | 3.6% | 983 |
| crude | Gasoil | model | -0.37 | -5.24 | 2.8% | 983 |
| crude | Henry Hub gas | zero | -0.17 | -1.72 | 0.3% | 993 |
| crude | Henry Hub gas | last | -0.06 | -0.59 | 0.0% | 993 |
| crude | Henry Hub gas | five_year | -0.14 | -1.42 | 0.2% | 993 |
| crude | Henry Hub gas | model | -0.17 | -1.63 | 0.3% | 993 |
| gasoline | WTI | zero | -0.13 | -1.21 | 0.2% | 989 |
| gasoline | WTI | last | -0.20 | -2.26 | 0.5% | 989 |
| gasoline | WTI | five_year | -0.19 | -1.83 | 0.4% | 989 |
| gasoline | WTI | model | -0.10 | -0.98 | 0.1% | 989 |
| gasoline | Brent | zero | -0.17 | -2.07 | 0.5% | 993 |
| gasoline | Brent | last | -0.21 | -2.75 | 0.8% | 993 |
| gasoline | Brent | five_year | -0.24 | -2.83 | 1.0% | 993 |
| gasoline | Brent | model | -0.19 | -2.28 | 0.6% | 993 |
| gasoline | RBOB | zero | -0.49 | -5.53 | 3.2% | 909 |
| gasoline | RBOB | last | -0.59 | -6.22 | 4.6% | 909 |
| gasoline | RBOB | five_year | -0.65 | -7.02 | 5.6% | 909 |
| gasoline | RBOB | model | -0.63 | -6.49 | 5.2% | 909 |
| gasoline | ULSD | zero | -0.21 | -2.65 | 0.7% | 993 |
| gasoline | ULSD | last | -0.19 | -2.57 | 0.6% | 993 |
| gasoline | ULSD | five_year | -0.26 | -2.91 | 1.1% | 993 |
| gasoline | ULSD | model | -0.22 | -2.72 | 0.8% | 993 |
| gasoline | Gasoil | zero | -0.19 | -2.58 | 0.7% | 983 |
| gasoline | Gasoil | last | -0.18 | -2.62 | 0.7% | 983 |
| gasoline | Gasoil | five_year | -0.21 | -2.67 | 0.9% | 983 |
| gasoline | Gasoil | model | -0.21 | -2.79 | 0.9% | 983 |
| gasoline | Henry Hub gas | zero | -0.03 | -0.31 | 0.0% | 993 |
| gasoline | Henry Hub gas | last | 0.03 | 0.25 | 0.0% | 993 |
| gasoline | Henry Hub gas | five_year | -0.16 | -1.55 | 0.2% | 993 |
| gasoline | Henry Hub gas | model | -0.09 | -0.91 | 0.1% | 993 |
| distillate | WTI | zero | 0.02 | 0.18 | 0.0% | 989 |
| distillate | WTI | last | -0.08 | -0.88 | 0.1% | 989 |
| distillate | WTI | five_year | 0.02 | 0.12 | 0.0% | 989 |
| distillate | WTI | model | 0.08 | 0.54 | 0.1% | 989 |
| distillate | Brent | zero | -0.10 | -1.15 | 0.2% | 993 |
| distillate | Brent | last | -0.15 | -1.87 | 0.4% | 993 |
| distillate | Brent | five_year | -0.14 | -1.57 | 0.3% | 993 |
| distillate | Brent | model | -0.13 | -1.35 | 0.3% | 993 |
| distillate | RBOB | zero | -0.09 | -0.74 | 0.1% | 909 |
| distillate | RBOB | last | -0.15 | -1.73 | 0.3% | 909 |
| distillate | RBOB | five_year | -0.05 | -0.37 | 0.0% | 909 |
| distillate | RBOB | model | -0.07 | -0.47 | 0.1% | 909 |
| distillate | ULSD | zero | -0.37 | -3.78 | 2.2% | 993 |
| distillate | ULSD | last | -0.38 | -4.43 | 2.3% | 993 |
| distillate | ULSD | five_year | -0.42 | -4.99 | 2.8% | 993 |
| distillate | ULSD | model | -0.45 | -4.85 | 3.2% | 993 |
| distillate | Gasoil | zero | -0.41 | -5.21 | 3.4% | 983 |
| distillate | Gasoil | last | -0.34 | -5.11 | 2.4% | 983 |
| distillate | Gasoil | five_year | -0.41 | -5.31 | 3.4% | 983 |
| distillate | Gasoil | model | -0.44 | -5.42 | 3.9% | 983 |
| distillate | Henry Hub gas | zero | -0.16 | -1.52 | 0.2% | 993 |
| distillate | Henry Hub gas | last | -0.09 | -0.85 | 0.1% | 993 |
| distillate | Henry Hub gas | five_year | -0.30 | -2.64 | 0.9% | 993 |
| distillate | Henry Hub gas | model | -0.26 | -2.18 | 0.6% | 993 |
| cushing | WTI | zero | 0.23 | 1.23 | 0.5% | 533 |
| cushing | WTI | last | -0.14 | -1.18 | 0.2% | 533 |
| cushing | WTI | five_year | 0.27 | 1.57 | 0.8% | 533 |
| cushing | WTI | model | -0.05 | -0.42 | 0.0% | 533 |
| cushing | Brent | zero | 0.12 | 0.87 | 0.2% | 539 |
| cushing | Brent | last | -0.04 | -0.37 | 0.0% | 539 |
| cushing | Brent | five_year | 0.18 | 1.38 | 0.5% | 539 |
| cushing | Brent | model | 0.00 | 0.04 | 0.0% | 539 |
| cushing | RBOB | zero | 0.34 | 1.84 | 1.4% | 536 |
| cushing | RBOB | last | -0.04 | -0.28 | 0.0% | 536 |
| cushing | RBOB | five_year | 0.38 | 2.18 | 1.6% | 536 |
| cushing | RBOB | model | 0.14 | 1.05 | 0.2% | 536 |
| cushing | ULSD | zero | 0.05 | 0.40 | 0.0% | 536 |
| cushing | ULSD | last | 0.03 | 0.24 | 0.0% | 536 |
| cushing | ULSD | five_year | 0.09 | 0.79 | 0.1% | 536 |
| cushing | ULSD | model | 0.04 | 0.42 | 0.0% | 536 |
| cushing | Gasoil | zero | -0.15 | -1.27 | 0.4% | 534 |
| cushing | Gasoil | last | 0.05 | 0.46 | 0.0% | 534 |
| cushing | Gasoil | five_year | -0.09 | -0.74 | 0.1% | 534 |
| cushing | Gasoil | model | -0.06 | -0.53 | 0.1% | 534 |
| cushing | Henry Hub gas | zero | -0.14 | -0.89 | 0.2% | 538 |
| cushing | Henry Hub gas | last | 0.06 | 0.36 | 0.0% | 538 |
| cushing | Henry Hub gas | five_year | -0.12 | -0.77 | 0.1% | 538 |
| cushing | Henry Hub gas | model | -0.06 | -0.39 | 0.0% | 538 |
| gas | Henry Hub gas | zero | -0.03 | -0.09 | 0.0% | 358 |
| gas | Henry Hub gas | last | -0.22 | -1.07 | 0.3% | 358 |
| gas | Henry Hub gas | five_year | -0.19 | -0.87 | 0.2% | 358 |
| gas | Henry Hub gas | model | -0.25 | -1.15 | 0.4% | 358 |
| gas | WTI | zero | -0.00 | -0.03 | 0.0% | 354 |
| gas | WTI | last | 0.07 | 0.44 | 0.0% | 354 |
| gas | WTI | five_year | -0.06 | -0.45 | 0.0% | 354 |
| gas | WTI | model | 0.01 | 0.09 | 0.0% | 354 |

## joint_petroleum

| Future | Expectation | crude beta | t | gasoline beta | t | distillate beta | t | R² | n |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| WTI | five_year | -0.34 | -3.23 | -0.21 | -1.78 | 0.08 | 0.53 | 2.0% | 989 |
| Brent | five_year | -0.29 | -3.29 | -0.22 | -2.40 | -0.07 | -0.78 | 2.4% | 993 |
| RBOB | five_year | -0.14 | -1.29 | -0.70 | -6.85 | 0.15 | 1.00 | 6.1% | 909 |
| ULSD | five_year | -0.23 | -2.52 | -0.15 | -1.51 | -0.38 | -3.87 | 4.0% | 993 |
| Gasoil | five_year | -0.42 | -5.89 | -0.11 | -1.31 | -0.38 | -4.65 | 7.2% | 983 |
| WTI | model | -0.43 | -4.93 | -0.12 | -1.09 | 0.11 | 0.71 | 2.6% | 989 |
| Brent | model | -0.34 | -4.31 | -0.16 | -1.79 | -0.08 | -0.83 | 2.6% | 993 |
| RBOB | model | -0.19 | -2.05 | -0.66 | -6.61 | 0.11 | 0.68 | 5.9% | 909 |
| ULSD | model | -0.25 | -2.99 | -0.10 | -1.05 | -0.42 | -4.04 | 4.3% | 993 |
| Gasoil | model | -0.37 | -5.41 | -0.09 | -1.15 | -0.42 | -4.89 | 6.9% | 983 |

## joint_petroleum_cushing

| Future | crude beta | t | gasoline beta | t | distillate beta | t | cushing beta | t | R² | n |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| WTI | -0.33 | -3.15 | -0.06 | -0.39 | 0.22 | 1.04 | 0.03 | 0.24 | 2.0% | 533 |
| Brent | -0.29 | -3.04 | -0.13 | -1.03 | -0.03 | -0.23 | 0.07 | 0.65 | 2.0% | 539 |
| RBOB | -0.20 | -1.86 | -0.51 | -3.72 | 0.21 | 0.95 | 0.21 | 1.55 | 3.8% | 536 |
| ULSD | -0.21 | -1.99 | -0.12 | -0.90 | -0.37 | -2.52 | 0.08 | 0.73 | 3.6% | 536 |
| Gasoil | -0.31 | -3.64 | -0.15 | -1.29 | -0.39 | -3.40 | -0.00 | -0.01 | 6.4% | 534 |

## State dependence (returns in ex-ante sd)

| Stock | Future | beta | beta x gap | t | low stocks | t | normal | t | high stocks | t | n |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| crude | WTI | -0.21 | -0.08 | -2.56 | -0.09 | -1.57 | -0.32 | -4.95 | -0.24 | -4.07 | 989 |
| gasoline | RBOB | -0.31 | 0.01 | 0.25 | -0.27 | -4.27 | -0.39 | -6.61 | -0.28 | -4.72 | 899 |
| distillate | ULSD | -0.23 | 0.02 | 0.55 | -0.29 | -4.87 | -0.14 | -2.45 | -0.25 | -4.07 | 993 |
| cushing | WTI | -0.04 | 0.10 | 1.78 | -0.14 | -1.53 | -0.11 | -1.68 | 0.10 | 1.17 | 533 |
| gas | Henry Hub gas | -0.07 | 0.02 | 0.39 | -0.14 | -1.66 | -0.01 | -0.10 | -0.09 | -0.82 | 358 |

## Before and after the release

| Stock | Future | day -1 | t | day 0 | t | days +1..+5 | t |
|---|---:|---:|---:|---:|---:|---:|---:|
| crude | WTI | -0.21 | -1.82 | -0.43 | -4.95 | -0.24 | -1.06 |
| gasoline | RBOB | -0.08 | -0.92 | -0.63 | -6.49 | -0.11 | -0.55 |
| distillate | ULSD | -0.09 | -0.62 | -0.45 | -4.85 | -0.06 | -0.30 |
| cushing | WTI | -0.31 | -2.08 | -0.05 | -0.42 | -0.24 | -0.53 |
| gas | Henry Hub gas | -0.51 | -2.38 | -0.25 | -1.15 | 0.30 | 0.57 |

## Release days vs other days

| Future | Report | Period | release days | mean % (release) | mean % (other) | t (diff) | share of variance | variance ratio |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Henry Hub gas | gas | 2002-2019 | 761 | -0.405 | -0.010 | -3.06 | 24.7% | 1.29 |
| Henry Hub gas | gas | 2020-2026 | 276 | -0.288 | 0.029 | -1.13 | 22.2% | 1.13 |
| Henry Hub gas | gas | all | 1037 | -0.374 | 0.001 | -3.14 | 23.6% | 1.22 |
| WTI | gas | 2002-2019 | 758 | 0.069 | -0.024 | 1.08 | 20.3% | 1.01 |
| WTI | gas | 2020-2026 | 274 | 0.334 | -0.002 | 1.30 | 19.3% | 0.93 |
| WTI | gas | all | 1032 | 0.140 | -0.019 | 1.69 | 19.8% | 0.98 |
| WTI | petroleum | 2004-2019 | 711 | 0.031 | -0.043 | 0.77 | 25.0% | 1.31 |
| WTI | petroleum | 2020-2026 | 281 | 0.141 | 0.038 | 0.40 | 18.7% | 0.92 |
| WTI | petroleum | all | 992 | 0.062 | -0.020 | 0.81 | 21.8% | 1.10 |
| Brent | petroleum | 2004-2019 | 709 | 0.097 | -0.021 | 1.32 | 24.3% | 1.27 |
| Brent | petroleum | 2020-2026 | 287 | 0.038 | 0.056 | -0.10 | 19.8% | 0.99 |
| Brent | petroleum | all | 996 | 0.080 | 0.001 | 0.95 | 22.3% | 1.14 |
| RBOB | petroleum | 2004-2019 | 627 | 0.098 | 0.018 | 0.78 | 25.5% | 1.35 |
| RBOB | petroleum | 2020-2026 | 285 | 0.221 | 0.072 | 0.68 | 23.5% | 1.20 |
| RBOB | petroleum | all | 912 | 0.136 | 0.034 | 1.04 | 24.6% | 1.28 |
| ULSD | petroleum | 2004-2019 | 710 | 0.143 | -0.032 | 2.12 | 24.0% | 1.24 |
| ULSD | petroleum | 2020-2026 | 286 | 0.123 | 0.095 | 0.14 | 26.4% | 1.40 |
| ULSD | petroleum | all | 996 | 0.137 | 0.004 | 1.61 | 25.1% | 1.31 |
| Gasoil | petroleum | 2004-2019 | 700 | 0.079 | -0.003 | 1.08 | 19.4% | 0.95 |
| Gasoil | petroleum | 2020-2026 | 286 | 0.116 | 0.117 | -0.01 | 19.7% | 0.98 |
| Gasoil | petroleum | all | 986 | 0.090 | 0.032 | 0.73 | 19.5% | 0.97 |
| Henry Hub gas | petroleum | 2004-2019 | 708 | -0.004 | -0.132 | 1.12 | 17.9% | 0.86 |
| Henry Hub gas | petroleum | 2020-2026 | 288 | 0.028 | -0.032 | 0.21 | 18.4% | 0.89 |
| Henry Hub gas | petroleum | all | 996 | 0.005 | -0.103 | 0.94 | 18.1% | 0.87 |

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
| 2002-2019 | short on release days only | 0 | 13.7% | 21.7% | 0.70 | 2.94 |
| 2002-2019 | buy and hold | 0 | -23.8% | 49.2% | -0.31 | -1.29 |
| 2020-2026 | short on release days only | 0 | 2.2% | 31.2% | 0.25 | 0.63 |
| 2020-2026 | buy and hold | 0 | -13.8% | 71.5% | 0.14 | 0.36 |
| all | short on release days only | 0 | 10.5% | 24.6% | 0.54 | 2.63 |
| all | buy and hold | 0 | -21.2% | 56.1% | -0.15 | -0.73 |
| 2002-2019 | short on release days only | 2 | 11.8% | 21.7% | 0.62 | 2.61 |
| 2002-2019 | buy and hold | 2 | -23.8% | 49.2% | -0.31 | -1.29 |
| 2020-2026 | short on release days only | 2 | 0.4% | 31.2% | 0.19 | 0.49 |
| 2020-2026 | buy and hold | 2 | -13.8% | 71.5% | 0.14 | 0.36 |
| all | short on release days only | 2 | 8.6% | 24.6% | 0.47 | 2.29 |
| all | buy and hold | 2 | -21.2% | 56.1% | -0.15 | -0.73 |
| 2002-2019 | short on release days only | 5 | 8.9% | 21.6% | 0.50 | 2.11 |
| 2002-2019 | buy and hold | 5 | -23.8% | 49.2% | -0.31 | -1.29 |
| 2020-2026 | short on release days only | 5 | -2.1% | 31.1% | 0.11 | 0.28 |
| 2020-2026 | buy and hold | 5 | -13.8% | 71.5% | 0.14 | 0.36 |
| all | short on release days only | 5 | 5.8% | 24.6% | 0.36 | 1.77 |
| all | buy and hold | 5 | -21.2% | 56.1% | -0.15 | -0.73 |

## Do relative inventories predict returns?

| Stock | Future | horizon (days) | slope (full) | t | OOS from | R² OOS | CW t | CW p | SR timing | SR long | t (timing - long) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| crude | WTI | 5 | -0.003 | -0.27 | 1994-03-09 | -0.5% | -2.01 | 0.978 | -0.07 | 0.34 | -2.20 |
| gasoline | RBOB | 5 | 0.085 | 2.27 | 2010-11-17 | 0.1% | 1.45 | 0.073 | 0.74 | 0.54 | 0.48 |
| distillate | ULSD | 5 | 0.005 | 0.50 | 1993-03-03 | -0.2% | -0.82 | 0.793 | 0.40 | 0.43 | -0.36 |
| cushing | WTI - Brent | 5 | 0.001 | 0.55 | 2014-05-21 | -0.3% | -1.08 | 0.859 | -0.05 | -0.02 | -0.05 |
| gas | Henry Hub gas | 5 | -0.007 | -0.38 | 2018-01-25 | -0.2% | -1.65 | 0.951 | -0.22 | 0.08 | -0.43 |
| crude | WTI | 20 | -0.020 | -0.44 | 1994-03-09 | -1.4% | -1.93 | 0.973 | -0.08 | 0.35 | -2.13 |
| gasoline | RBOB | 20 | 0.380 | 2.67 | 2010-11-17 | -0.5% | 1.86 | 0.031 | 0.80 | 0.55 | 0.60 |
| distillate | ULSD | 20 | 0.012 | 0.38 | 1993-03-03 | -0.6% | -0.42 | 0.662 | 0.38 | 0.44 | -0.61 |
| cushing | WTI - Brent | 20 | 0.002 | 0.31 | 2014-05-21 | -0.9% | -2.14 | 0.984 | -0.01 | -0.02 | 0.02 |
| gas | Henry Hub gas | 20 | -0.040 | -0.58 | 2018-01-25 | -1.1% | -1.65 | 0.950 | -0.14 | 0.09 | -0.33 |
| crude | WTI | 60 | -0.083 | -0.72 | 1994-03-09 | -2.5% | -1.33 | 0.908 | -0.22 | 0.35 | -2.53 |
| gasoline | RBOB | 60 | 0.548 | 1.48 | 2010-11-17 | -4.9% | 0.30 | 0.383 | 0.66 | 0.54 | 0.29 |
| distillate | ULSD | 60 | -0.027 | -0.32 | 1993-03-03 | -1.5% | 0.07 | 0.470 | 0.33 | 0.44 | -0.93 |
| cushing | WTI - Brent | 60 | -0.012 | -0.80 | 2014-05-21 | -3.5% | -1.54 | 0.938 | 0.04 | -0.02 | 0.09 |
| gas | Henry Hub gas | 60 | -0.011 | -0.06 | 2018-01-25 | -3.4% | -2.05 | 0.980 | -0.17 | 0.07 | -0.35 |
