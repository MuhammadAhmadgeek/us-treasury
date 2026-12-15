# US Treasury interest rate direction

A FastAPI service that predicts whether the average interest rate on US government debt will rise next month. It uses logistic regression on public data from the Treasury's Fiscal Data API.

## Results

The model was trained on past months and tested on later ones, over two periods.

| Test period | Months | ROC-AUC | Accuracy | Precision | Recall |
|---|---|---|---|---|---|
| Jan 2021 to Jun 2023 | 30 | 0.845 | 0.733 | 0.833 | 0.750 |
| Jul 2023 to May 2026 | 35 | 0.841 | 0.686 | 0.686 | 1.000 |
| Average | | 0.843 | 0.710 | 0.760 | 0.875 |

The ROC-AUC shows that the model ranks months well. The yes/no predictions are weaker. At the 0.15 threshold, the model predicted an increase for all 35 months of the second period, so its recall there is perfect and its accuracy only matches the share of months that rose. The threshold needs to be chosen on separate validation data.

With 65 test months in total, all of these figures carry wide uncertainty.

## Data and features

- 2,000 records covering 120 months, June 2016 to May 2026, collected with an async `httpx` scraper.
- 37 features per month: rates by security type, the gap between bond and bill rates, the gap between note and TIPS rates, 1- and 3-month changes, rolling averages and volatility, and lags of up to 3 months.
- Scaling is fitted on the training months only.

The model is logistic regression with an elastic-net penalty and balanced class weights.

## Run it

```
git clone https://github.com/MuhammadAhmadgeek/us-treasury.git
cd us-treasury
docker build -t treasury-predictor .
docker run -p 8000:8000 treasury-predictor
```

Open `http://localhost:8000/docs` to try the `/predict` endpoint.

This is a learning project, not financial advice.
