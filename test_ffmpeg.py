from pathlib import Path

from services.ffmpeg_service import FFmpegService


project = Path("projects/67da2212-76b5-490b-a3e2-ba25c6d36841")

image = project / "images" / "1.jpg"

audio = project / "audio" / "1.wav"

output = project / "output" / "clip001.mp4"

FFmpegService.create_clip(

    image,

    audio,

    output

)

print("SUCCESS")
