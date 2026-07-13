from fastapi import APIRouter
from services.project_service import ProjectService

router = APIRouter(prefix="/api/project", tags=["Project"])


@router.post("/new")
async def new_project():
    return ProjectService.create_project()
