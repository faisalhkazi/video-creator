from fastapi import APIRouter
from services.render_service import RenderService

router = APIRouter(prefix="/api/render", tags=["Render"])


@router.post("/{project_id}")
async def render_video(project_id: str):

    result = RenderService.render(project_id)

    return result
