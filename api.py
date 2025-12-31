from fastapi import FastAPI
from pydantic import BaseModel
from predict import predict

app = FastAPI(title="Payer Plan Normalization API")

class Input(BaseModel):
    payer_name: str
    dirty_plan_name: str

@app.post("/normalize")
def normalize(data: Input):
    return {
        "input": data,
        "output": predict(data.payer_name, data.dirty_plan_name)
    }
