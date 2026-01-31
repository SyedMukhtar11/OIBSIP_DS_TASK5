from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import joblib

app = FastAPI(title="Sales Predictor")

# Load model
model = joblib.load("model.pkl")

# Templates & static files
templates = Jinja2Templates(directory="templates")
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/predict", response_class=HTMLResponse)
def predict(
    request: Request,
    tv: float = Form(...),
    radio: float = Form(...),
    newspaper: float = Form(...)
):
    prediction = model.predict([[tv, radio, newspaper]])[0]
    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "prediction": round(float(prediction), 2),
            "tv": tv,
            "radio": radio,
            "newspaper": newspaper
        }
    )
