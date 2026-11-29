from pathlib import Path
from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import uvicorn


BASE_DIR = Path(__file__).resolve().parent
LOGIN_DIR = BASE_DIR / "Scenes" / "LoginPage" / "Template"

app = FastAPI()
app.mount("/static", StaticFiles(directory=LOGIN_DIR), name="static")
templates = Jinja2Templates(directory=LOGIN_DIR)


@app.get("/", response_class=HTMLResponse)
def login_page(request: Request):
    return templates.TemplateResponse(request=request, name="LoginPage.html")


@app.post("/login")
def handle_login(email: str = Form(...), password: str = Form(...)):
    # Verify credentials against your DBManagement queries / password hash check
    return RedirectResponse(url="/", status_code=303)


@app.post("/signup")
def handle_signup(
    name: str = Form(...),
    email: str = Form(...),
    password: str = Form(...),
):
    # Insert user via your DBManagement helper and handle duplicate email errors
    return RedirectResponse(url="/", status_code=303)

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)