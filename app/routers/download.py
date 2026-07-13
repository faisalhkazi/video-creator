from pathlib import Path

from fastapi import APIRouter
from fastapi.responses import FileResponse

router = APIRouter(prefix="/download", tags=["Download"])


@router.get("/{project_id}")
async def download(project_id: str):

    video = (
        Path("projects")
        / project_id
        / "output"
        / "final_video.mp4"
    )

    if not video.exists():

        return {

            "success": False,

            "message": "Video not found"

        }

    return FileResponse(

        path=video,

        filename="FinalVideo.mp4",

        media_type="video/mp4"

    )
