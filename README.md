# Lumi sounds

The Android app reads [v1/catalog.json](v1/catalog.json) and downloads individual ZIP files on demand. The initial release contains 96 original synthesized 24-second mono Ogg Vorbis loops in eight packs. IDs 0 through 11 belong to the sounds bundled in the app.

## Adding a pack

1. Append a pack entry to the catalog. Preserve the existing entries, order, track IDs and archive bytes so saved mixes and offline downloads continue to work.
2. Set firstId to the next unused integer (108 for the first addition). Use a unique lowercase ZIP filename and put the archive beside the catalog. Store the numbered Ogg files at its root in track order, starting with 108.ogg for the first addition.
3. Set category, tracks, file, firstId, size in bytes and sha256 in lowercase hex. Increment the top-level version.
4. Run `python verify.py`. Commit the archive and catalog together. Push main, verify that the raw catalog and archive are available, then set the numeric version in Firestore to match.

This public repository contains audio assets and publishing tools only. Keep Firebase configuration, debug tokens and Android builds outside it.
