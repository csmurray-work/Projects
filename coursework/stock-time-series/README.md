# Stock market time series

[**Open the visual analysis**](story.ipynb) · The prior close beat three moving averages on all four indices.

My original notebook used CNN’s Fear & Greed Index. I explored sentiment ratings and used lagged index values and rolling statistics in a random forest regression. The historical CNN response and fitted model are absent from this repository.

## Separate benchmark using European stock indices

I wanted to see whether smoothing recent observations improved a one-step forecast. I used four historical index series from [EuStockMarkets](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/EuStockMarkets.html) and compared each trailing mean with a simple forecast that repeats the previous close.

## What I measured

Each series has 1,860 observations. I reserved the first 20 to initialize every method, so the same 1,840 targets contribute to each mean absolute error. I used only information available before each target and left the source values unchanged.

| Index | Previous close | 3 observations | 5 observations | 20 observations |
|---|---:|---:|---:|---:|
| DAX | 20.344 | 25.896 | 31.168 | 60.431 |
| SMI | 24.675 | 32.767 | 40.305 | 77.102 |
| CAC | 18.726 | 24.810 | 29.881 | 54.005 |
| FTSE | 21.710 | 29.001 | 35.222 | 62.855 |

The previous close had the lowest error in all four rows. Errors are in index points, so I compare methods within each row. The benchmark addresses prediction error over this period. It says nothing about transaction costs or investment returns.

## Repeat the comparison

I used the [Rdatasets mirror](https://vincentarelbundock.github.io/Rdatasets/) and Python 3.10+. The [benchmark](benchmark.py) checks the file hash and row order before scoring.

```sh
cd coursework/stock-time-series
curl -fL https://raw.githubusercontent.com/vincentarelbundock/Rdatasets/master/csv/datasets/EuStockMarkets.csv -o indices.csv
python benchmark.py indices.csv
python -m pip install pytest
pytest -q tests
```

The benchmark uses only the historical series. It verifies the file digest, observation order and common evaluation window before reporting the errors.
