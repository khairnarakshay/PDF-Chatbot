from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles

# 1. Import your routers
from app.routes.upload_routes import router as upload_router
from app.routes.chat_routes import router as chat_router

app = FastAPI()
# 2. Include the routers
app.include_router(upload_router)
app.include_router(chat_router)

templates = Jinja2Templates(
    directory="app/templates"
)

app.mount(
    "/static",
    StaticFiles(directory="app/static"),
    name="static"
)

@app.get("/")
async def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html"
    )
