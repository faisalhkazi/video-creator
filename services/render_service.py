from pathlib import Path
import json

from services.ffmpeg_service import FFmpegService


class RenderService:

    @staticmethod
    def render(project_id):

        project = Path("projects") / project_id

        timeline_file = project / "timeline.json"

        output_dir = project / "output"

        with open(timeline_file) as fp:

            timeline = json.load(fp)

        clips = []

        for item in timeline:

            number = item["sequence"]

            image = project / "images" / item["image"]

            audio = project / "audio" / item["audio"]

            clip = output_dir / f"clip_{number:03d}.mp4"

            FFmpegService.create_clip(

                image,

                audio,

                clip

            )

            clips.append(clip)

        final_video = output_dir / "final_video.mp4"

        FFmpegService.merge_clips(

            clips,

            final_video

        )

        return {

            "success": True,

            "video": str(final_video)

        }
