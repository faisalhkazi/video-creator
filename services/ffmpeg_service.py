from pathlib import Path
import subprocess
import json


class FFmpegService:

    @staticmethod
    def get_audio_duration(audio_path: Path) -> float:

        cmd = [
            "ffprobe",
            "-v", "error",
            "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1",
            str(audio_path)
        ]

        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            check=True
        )

        return float(result.stdout.strip())

    @staticmethod
    def create_clip(image_path: Path,
                    audio_path: Path,
                    output_path: Path):

        duration = FFmpegService.get_audio_duration(audio_path)

        output_path.parent.mkdir(parents=True, exist_ok=True)

        cmd = [

                "ffmpeg",

                "-y",

                "-loop", "1",

                "-framerate", "1",

                "-i", str(image_path),

                "-i", str(audio_path),

                "-t", str(duration),

                "-vf",
                "scale=1920:1080:force_original_aspect_ratio=decrease,"
                "pad=1920:1080:(ow-iw)/2:(oh-ih)/2,format=yuv420p",

                "-c:v", "libx264",

                "-preset", "veryfast",

                "-tune", "stillimage",

                "-c:a", "aac",

                "-b:a", "192k",

                "-movflags", "+faststart",

                str(output_path)

                ]


        print("\n==============================")
        print("Creating Clip")
        print("==============================")
        print("Image :", image_path)
        print("Audio :", audio_path)
        print("Output:", output_path)
        print("Duration:", duration)
        print()

        subprocess.run(cmd, check=True)

        return output_path



    @staticmethod
    def merge_clips(clips, output_video):

        output_video.parent.mkdir(parents=True, exist_ok=True)

        concat_file = output_video.parent / "clips.txt"

        with open(concat_file, "w") as fp:

            for clip in clips:

                fp.write(f"file '{clip.resolve()}'\n")

        cmd = [

            "ffmpeg",

            "-y",

            "-f", "concat",

            "-safe", "0",

            "-i", str(concat_file),

            "-c", "copy",

            str(output_video)

        ]

        print("\nMerging Clips...\n")

        subprocess.run(cmd, check=True)

        return output_video
