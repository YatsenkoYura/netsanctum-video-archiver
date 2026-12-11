import asyncio
import unittest
from types import SimpleNamespace
from unittest.mock import AsyncMock, patch

from app.contracts.video_archive_v1 import ArchiveVideoRequest
from app.core.module_types import IntegrationContext, IntegrationRejectedError
from app.modules.video_archiver.integrations import archive_source_video
from app.modules.video_archiver.tasks import download_video_task


class ArchiveIntegrationTests(unittest.TestCase):
    """``media.video.archive.v1``, the integration other modules archive a video through."""

    def test_archive_integration_dispatches_the_download_task(self):
        registry = SimpleNamespace(
            resolve_entity=AsyncMock(
                return_value={
                    "title": "Example",
                    "source_url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
                }
            )
        )
        context = IntegrationContext(session=None, user=None, registry=registry)
        dispatched = SimpleNamespace(id="task-1")

        with patch(
            "app.modules.video_archiver.integrations.dispatch_tracked_async",
            AsyncMock(return_value=dispatched),
        ) as dispatch:
            result = asyncio.run(
                archive_source_video(
                    ArchiveVideoRequest(entity_type="youtube_video", entity_id="dQw4w9WgXcQ"),
                    context,
                )
            )

        self.assertEqual("task-1", result.task_id)
        self.assertEqual("youtube", result.platform)
        self.assertIs(download_video_task, dispatch.call_args.args[0])
        self.assertEqual("video_dl", dispatch.call_args.args[2])

    def test_archive_integration_rejects_playlist_fanout(self):
        registry = SimpleNamespace(
            resolve_entity=AsyncMock(
                return_value={
                    "title": "Playlist",
                    "source_url": "https://www.youtube.com/playlist?list=PL123456",
                }
            )
        )
        context = IntegrationContext(session=None, user=None, registry=registry)
        with self.assertRaises(IntegrationRejectedError):
            asyncio.run(
                archive_source_video(
                    ArchiveVideoRequest(entity_type="youtube_playlist", entity_id="PL123456"),
                    context,
                )
            )


if __name__ == "__main__":
    unittest.main()
