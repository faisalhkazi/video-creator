from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from app.routes import router
from app.routes import router
from app.settings import APP_NAME, VERSION
from app.routers.home import router as home_router
from app.routers.project import router as project_router
from app.routers.upload import router as upload_router
from app.routers.validate import router as validate_router
from app.routers.render import router as render_router
from app.routers.download import router as download_router


app = FastAPI(
    title=APP_NAME,
    version=VERSION
)

app.mount(
    "/static",
    StaticFiles(directory="static"),
    name="static"
)

app.include_router(router)

app.include_router(home_router)
app.include_router(project_router)
app.include_router(upload_router)
app.include_router(validate_router)
app.include_router(render_router)
app.include_router(download_router)
