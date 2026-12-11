# Video Archive for NetSanctum

Downloads videos and playlists for offline viewing.

A module for [NetSanctum](https://github.com/YatsenkoYura/NetSanctum). Add it to
`.env` and rebuild the image:

```
NETSANCTUM_EXTERNAL_MODULES=https://github.com/YatsenkoYura/netsanctum-video-archiver.git
```

Several modules are separated by commas. Append `#<tag or commit>` to pin a
version; without it, `docker compose build --no-cache` picks up new commits.
The repository root is the module folder `app/modules/video_archiver`.

## Checks

Enable them once after cloning: `pre-commit install`.
