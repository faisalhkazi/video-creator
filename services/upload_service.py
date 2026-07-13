from pathlib import Path
import shutil


class UploadService:

    @staticmethod
    def save_files(files, destination):

        destination.mkdir(parents=True, exist_ok=True)

        uploaded = []

        for file in files:

            # Keep only the filename
            filename = Path(file.filename).name

            file_path = destination / filename

            with open(file_path, "wb") as buffer:
                shutil.copyfileobj(file.file, buffer)

            uploaded.append(filename)

        return uploaded
