# US Treasury Interest Rate Direction Predictor

![Python](https://img.shields.io/badge/Python-3.11-blue?style=for-the-badge)
![FastAPI](https://img.shields.io/badge/FastAPI-REST-009688?style=for-the-badge)
![scikit-learn](https://img.shields.io/badge/scikit--learn-ML-F7931E?style=for-the-badge)
![ROC-AUC](https://img.shields.io/badge/ROC--AUC-0.843-brightgreen?style=for-the-badge)

## Project Overview
An end-to-end quantitative machine learning system that predicts the monthly direction of US Treasury interest rates—whether total government borrowing costs will rise or fall. The system consumes real Federal government data via the US Treasury Fiscal Data API and is deployed as a production-grade FastAPI REST service. The architecture mirrors predictive signals utilized by institutional fixed income desks and macro hedge funds.

## Model Performance (Walk-Forward Validated)
The Logistic Regression model was rigorously validated across **65 unseen months** covering two distinct market regimes (COVID recovery/Peak Rates and the Fed Rate Cut Cycle). The model was never tested on data it had seen during training.

| Metric | Score | Note |
| --- | --- | --- |
| **ROC-AUC** | `0.843` | Correctly discriminates rate-rising vs. rate-falling months 84.3% of the time. |
| **Recall** | `87.5%` | Caught nearly 9 out of 10 actual rate increases (100% recall during the Fed cut cycle). |
| **F1 Score** | `0.801` | Excellent balance of precision and recall for financial time-series. |
| **Precision** | `76.0%` | High confidence when a rising rate signal is generated. |
| **Accuracy** | `71.0%` | Overall direction accuracy across highly volatile macroeconomic regimes. |

> **Strategic Note**: The model utilizes a custom-tuned classification threshold of **0.15** (down from 0.50) to maximize recall. In financial signal applications, the opportunity cost of missing a rate move (false negative) outweighs acting on a false signal (false positive). 

## Data Pipeline & Feature Engineering
- **Data Source**: US Treasury Fiscal Data API.
- **Collection**: 2,000 monthly records (2016–2026) collected via an async Python scraper utilizing `httpx` and semaphore-controlled concurrency.
- **Features (35 Total)**:
  - **Yield Curve Spread**: Bonds minus T-Bills (primary recession/growth signal).
  - **Inflation Premium**: Notes minus TIPS (market-implied breakeven inflation).
  - **Rate Momentum**: 1-month and 3-month rate changes.
  - **Volatility**: 3-month rolling standard deviations.
  - **Lag & Temporal Features**: Moving averages and historic memory to remove noise and capture seasonal trends.

## Production Architecture
- **FastAPI Backend**: Dockerized REST API delivering sub-100ms inference on live requests.
- **Automated Trading Consultant**: A built-in layer that automatically translates raw model probabilities and risk flags into plain-English, actionable trading advice for end-users.
- **Dual-Market Support**: Architecture designed to simultaneously support US Treasury and Pakistan KIBOR predictive models.

## Key Technical Decisions
1. **Strict Temporal Integrity**: Utilized manual date-based walk-forward validation instead of random k-fold cross-validation to completely eliminate look-ahead bias and respect time causality.
2. **Leakage Prevention**: Enforced strict scaler discipline (`fit_transform` on train only, `transform` on test) and removed target variables from feature sets prior to engineering.
3. **Bias-Variance Optimization**: Logistic Regression with L2 regularization empirically outperformed complex ensemble methods (Random Forest, XGBoost) by preventing overfitting on a structured, low-sample macroeconomic dataset.

## Setup & Local Deployment
Ensure Docker is installed on your system.
```bash
# Clone the repository
git clone <your-repo-url>
cd backend

# Build the Docker image
docker build -t treasury-predictor .

# Run the container
docker run -d -p 8000:8000 treasury-predictor
```
The API will be available at `http://localhost:8000`. You can test the endpoints via the auto-generated Swagger UI at `http://localhost:8000/docs`.
