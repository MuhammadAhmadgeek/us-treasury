from select import error
from starlette.responses import JSONResponse

from predict import predict_function,model
import uvicorn
from fastapi import FastAPI
from schema import PredictionResponse,InterestRateRequest

# 1. Initialize FastAPI app
app = FastAPI(title="Interest Rate Prediction API")
# 4. Root Endpoint
@app.get("/")
def root():
    return {"message": "Interest Rate Prediction API"}

# 6. Prediction Endpoint
@app.post("/predict", response_model=PredictionResponse)
def predict_(payload:InterestRateRequest):
      try:
         response = predict_function(payload)
         return response
      except error as e:
          JSONResponse(status_code=400,content={"Erorr"+e})
@app.get("/health")
def health_check():
    return {"status":"OK",
            "model_loaded":model is not None}
if __name__ == "__main__":
    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)
