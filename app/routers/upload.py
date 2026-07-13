from pathlib import Path

from fastapi import APIRouter
from fastapi import UploadFile
from fastapi import File

from services.upload_service import UploadService

router = APIRouter(prefix="/api/upload", tags=["Upload"])


@router.post("/audio/{project_id}")
async def upload_audio(
    project_id: str,
    files: list[UploadFile] = File(...)
):

    destination = Path("projects") / project_id / "audio"

    uploaded = UploadService.save_files(files, destination)

    return {
        "uploaded": uploaded,
        "count": len(uploaded)
    }


@router.post("/images/{project_id}")
async def upload_images(
    project_id: str,
    files: list[UploadFile] = File(...)
):

    destination = Path("projects") / project_id / "images"

    uploaded = UploadService.save_files(files, destination)

    return {
        "uploaded": uploaded,
        "count": len(uploaded)
    }
