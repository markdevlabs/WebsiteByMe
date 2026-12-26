from pathlib import Path
from random import randint
from fastapi import FastAPI, HTTPException, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI()

BASE_DIR = Path(__file__).resolve().parent
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")
templates = Jinja2Templates(directory=BASE_DIR / "templates")

class Values:
    @staticmethod
    def first_flower_price():
        result = randint(1, 100)
        return result

    @staticmethod
    def second_flower_price():
        result = randint(1, 100)
        return result
    @staticmethod
    def third_flower_price():
        result = randint(1, 100)
        return result

PAGES = {
    "home": {
        "title": "Home",
        "heading": "Send random number from backend",
        "buttons": [
            {"label": "Click on me second time", "endpoint": "/value1"},
            {"label": "Click on me", "endpoint": "/value2"},
            {"label": "Click it!!!", "endpoint": "/value3"},
        ],
   },
    "good-morning": {
        "title": "Good morning",
        "heading": "Good morning actions",
        "buttons": [
            {"label": "Get morning wish", "endpoint": "/hello", "class": "good_morning_btn"},
        ],

    },
}


def render_page(request: Request, page_key: str):
    page = PAGES.get(page_key)
    if not page:
        raise HTTPException(status_code=404, detail="Page not found")
    return templates.TemplateResponse(
        request=request,
        name="page.html",
        context={
            "active_page": page_key,
            "page": page,
            "all_pages": PAGES,
        },

    )

@app.get("/")
def index(request: Request):
    return render_page(request, "home")

@app.get("/value1")
def first_price():
    return Values.second_flower_price()

@app.get("/value2")
def second_price():
    return Values.first_flower_price()

@app.get("/value3")
def third_price():
    return Values.third_flower_price()

@app.get("/hello")
def simple_greet():
    return "Good morning sir!"

@app.get("/{page_name}")
def dynamic_page(request: Request, page_name: str):
    return render_page(request, page_name)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", reload=True)