from pathlib import Path
import json
import re

AUDIO_EXTENSIONS = {
    ".mp3",
    ".wav",
    ".aac",
    ".m4a",
    ".flac",
    ".ogg",
    ".opus",
    ".wma",
    ".aiff",
    ".amr"
}

IMAGE_EXTENSIONS = {
    ".jpg",
    ".jpeg",
    ".png",
    ".webp",
    ".bmp",
    ".tiff",
    ".gif"
}


class ValidationService:

    @staticmethod
    def extract_number(filename: str):

        match = re.match(r"^(\d+)", filename)

        if not match:
            return None

        return int(match.group(1))

    @staticmethod
    def validate(project_id):

        project = Path("projects") / project_id

        audio_dir = project / "audio"
        image_dir = project / "images"

        audio_numbers = {}
        image_numbers = {}

        # -----------------------------
        # Read audio
        # -----------------------------

        for file in audio_dir.iterdir():

            if file.suffix.lower() not in AUDIO_EXTENSIONS:
                continue

            number = ValidationService.extract_number(file.name)

            if number is not None:
                audio_numbers[number] = file.name

        # -----------------------------
        # Read images
        # -----------------------------

        for file in image_dir.iterdir():

            if file.suffix.lower() not in IMAGE_EXTENSIONS:
                continue

            number = ValidationService.extract_number(file.name)

            if number is not None:
                image_numbers[number] = file.name
        
        print("=" * 50)
        print("Audio Numbers :", audio_numbers)
        print("Image Numbers :", image_numbers)
        print("=" * 50)


        audio_set = set(audio_numbers.keys())
        image_set = set(image_numbers.keys())

        matched = sorted(audio_set & image_set)

        missing_audio = sorted(image_set - audio_set)

        missing_images = sorted(audio_set - image_set)

        timeline = []

        for number in matched:

            timeline.append({

                "sequence": number,
                "audio": audio_numbers[number],
                "image": image_numbers[number]

                })

        timeline_file = project / "timeline.json"

        with open(timeline_file, "w") as fp:

            json.dump(
                    timeline,
                    fp,
                    indent=4
                    )

        return {

                "success": len(missing_audio) == 0 and len(missing_images) == 0,

                "audio_files": len(audio_numbers),

                "image_files": len(image_numbers),

                "matched": len(matched),

                "missing_audio": missing_audio,

                "missing_images": missing_images

                }
