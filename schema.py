from pydantic import BaseModel, Field


class InterestRateRequest(BaseModel):
    Domestic_Series: float = Field(..., alias="Domestic Series")
    Federal_Financing_Bank: float = Field(..., alias="Federal Financing Bank")
    Government_Account_Series: float = Field(..., alias="Government Account Series")
    Government_Account_Series_Inflation_Securities: float = Field(
        ..., alias="Government Account Series Inflation Securities"
    )
    State_and_Local_Government_Series: float = Field(
        ..., alias="State and Local Government Series"
    )
    Treasury_Bills: float = Field(..., alias="Treasury Bills")
    Treasury_Bonds: float = Field(..., alias="Treasury Bonds")
    Treasury_Floating_Rate_Notes_FRN: float = Field(
        ..., alias="Treasury Floating Rate Notes (FRN)"
    )
    Treasury_Inflation_Protected_Securities_TIPS: float = Field(
        ..., alias="Treasury Inflation-Protected Securities (TIPS)"
    )
    Treasury_Notes: float = Field(..., alias="Treasury Notes")
    United_States_Savings_Inflation_Securities: float = Field(
        ..., alias="United States Savings Inflation Securities"
    )
    United_States_Savings_Securities: float = Field(
        ..., alias="United States Savings Securities"
    )

    yield_curve_spread: float
    is_inverted: int = Field(..., ge=0, le=1)

    inflation_premium: float

    bills_1m_change: float
    bills_3m_change: float

    bonds_1m_change: float
    bonds_3m_change: float

    bills_volatility_3m: float
    bonds_volatility_3m: float

    bills_3m_avg: float
    bonds_6m_avg: float

    Treasury_Bills_lag1: float = Field(..., alias="Treasury Bills_lag1")
    Treasury_Bills_lag2: float = Field(..., alias="Treasury Bills_lag2")
    Treasury_Bills_lag3: float = Field(..., alias="Treasury Bills_lag3")

    Treasury_Notes_lag1: float = Field(..., alias="Treasury Notes_lag1")
    Treasury_Notes_lag2: float = Field(..., alias="Treasury Notes_lag2")
    Treasury_Notes_lag3: float = Field(..., alias="Treasury Notes_lag3")

    Treasury_Bonds_lag1: float = Field(..., alias="Treasury Bonds_lag1")
    Treasury_Bonds_lag2: float = Field(..., alias="Treasury Bonds_lag2")
    Treasury_Bonds_lag3: float = Field(..., alias="Treasury Bonds_lag3")

    Treasury_Inflation_Protected_Securities_TIPS_lag1: float = Field(
        ..., alias="Treasury Inflation-Protected Securities (TIPS)_lag1"
    )
    Treasury_Inflation_Protected_Securities_TIPS_lag2: float = Field(
        ..., alias="Treasury Inflation-Protected Securities (TIPS)_lag2"
    )
    Treasury_Inflation_Protected_Securities_TIPS_lag3: float = Field(
        ..., alias="Treasury Inflation-Protected Securities (TIPS)_lag3"
    )

    month: int = Field(..., ge=1, le=12)
    quarter: int = Field(..., ge=1, le=4)
class PredictionResponse(BaseModel):
    prediction: str
    prediction_class: int
    probability: float
    threshold: float