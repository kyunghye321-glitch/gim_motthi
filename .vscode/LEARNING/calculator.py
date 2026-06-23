from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
import os
from pathlib import Path

app = FastAPI()

# Mount static files
static_dir = Path(__file__).parent / "static"
if static_dir.exists():
    app.mount("/static", StaticFiles(directory=str(static_dir)), name="static")

# Serve index.html at root
@app.get("/")
async def root():
    index_path = Path(__file__).parent / "static" / "index.html"
    if index_path.exists():
        return FileResponse(index_path, media_type="text/html")
    return {"message": "Calculator API"}

# Pydantic model for calculation requests
class CalculationRequest(BaseModel):
    expression: str

# Calculation endpoint
@app.post("/api/calc")
async def calculate(request: CalculationRequest):
    try:
        # Safely evaluate the mathematical expression
        # Using a restricted set of operations for security
        allowed_names = {
            "abs": abs,
            "round": round,
            "min": min,
            "max": max,
            "pow": pow,
        }
        result = eval(request.expression, {"__builtins__": {}}, allowed_names)
        return {
            "expression": request.expression,
            "result": result,
            "success": True
        }
    except ZeroDivisionError:
        raise HTTPException(status_code=400, detail="Division by zero")
    except SyntaxError:
        raise HTTPException(status_code=400, detail="Invalid expression syntax")
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Calculation error: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
