from pathlib import Path
from uuid import uuid4
from datetime import datetime
import json


PROJECT_ROOT = Path("projects")


class ProjectService:

    @staticmethod
    def create_project():

        project_id = str(uuid4())

        project_path = PROJECT_ROOT / project_id

        (project_path / "audio").mkdir(parents=True)
        (project_path / "images").mkdir()
        (project_path / "output").mkdir()
        (project_path / "temp").mkdir()
        (project_path / "logs").mkdir()

        metadata = {
            "project_id": project_id,
            "created_at": datetime.now().isoformat(),
            "status": "created",
            "audio_files": 0,
            "image_files": 0,
            "video_created": False
        }

        with open(project_path / "project.json", "w") as f:
            json.dump(metadata, f, indent=4)

        return metadata
