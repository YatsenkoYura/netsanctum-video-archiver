from functools import lru_cache

from app.core.config import ModuleSettings


class VideoArchiverSettings(ModuleSettings):
    VIDEO_COMPRESSION_WORKDIR: str = ""


@lru_cache(maxsize=1)
def get_video_settings() -> VideoArchiverSettings:
    return VideoArchiverSettings()
