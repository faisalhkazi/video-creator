from fastapi import APIRouter
from services.validation_service import ValidationService

router = APIRouter(
    prefix="/api/project",
    tags=["Validation"]
)


@router.post("/validate/{project_id}")
async def validate(project_id: str):

    return ValidationService.validate(project_id)
