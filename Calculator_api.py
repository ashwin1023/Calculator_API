# calculator_api.py
from fastapi import FastAPI, Query
from pydantic import BaseModel

app = FastAPI(title="Calculator API")

# Request body model (for POST requests)
class CalcRequest(BaseModel):
    a: float
    b: float
    operation: str  # "add", "subtract", "multiply", "divide"

@app.get("/")
def home():
    return {"message": "Welcome to FastAPI Calculator!"}

# Simple GET calculator with query params
@app.get("/calculate")
def calculate(a: float = Query(...), b: float = Query(...), operation: str = Query(...)):
    if operation == "add":
        result = a + b
    elif operation == "subtract":
        result = a - b
    elif operation == "multiply":
        result = a * b
    elif operation == "divide":
        if b == 0:
            return {"error": "Division by zero is not allowed"}
        result = a / b
    else:
        return {"error": "Invalid operation"}
    return {"a": a, "b": b, "operation": operation, "result": result}

# POST calculator (accepts JSON body)
@app.post("/calculate")
def calculate_post(request: CalcRequest):
    a, b, op = request.a, request.b, request.operation
    if op == "add":
        result = a + b
    elif op == "subtract":
        result = a - b
    elif op == "multiply":
        result = a * b
    elif op == "divide":
        if b == 0:
            return {"error": "Division by zero is not allowed"}
        result = a / b
    else:
        return {"error": "Invalid operation"}
    return {"a": a, "b": b, "operation": op, "result": result}
