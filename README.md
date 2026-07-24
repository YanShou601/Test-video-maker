# TierList Video Maker

A Codex skill that turns any [TierVibe](https://tiervibe.com) tier list into a narrated video.

## Features

- **Fetch**: Downloads tier list data + card images from TierVibe API
- **Render**: Generates a high-resolution board image from card images
- **AI Vision**: Identifies each card (movie, character, product, etc.)
- **Narration**: Generates engaging script, user-reviewable before production
- **TTS**: Text-to-speech via edge-tts (multi-language, cross-platform)
- **Video**: Scrolling tier-list background + card zoom overlay + subtitles (SRT)

## Quick Start

1. Install as a Codex skill (copy to `~/.codex/skills/tierlist-video-maker/`)
2. Say: *"帮我把这个 TierVibe 做成视频: https://tiervibe.com/t/xxxxx"*
3. Review the generated narration script
4. Get your video!

## Scripts

| Script | Purpose |
|---|---|
| `scripts/fetch_tierlist.py` | Fetch tier list data + download images |
| `scripts/render_board.py` | Render high-res board image |
| `scripts/tts_narration.py` | Generate TTS audio from script |
| `scripts/generate_video.py` | Compose video with scrolling background |

## Dependencies

- Python 3.10+
- `Pillow`, `requests`
- `edge-tts` (auto-installed)
- `moviepy>=2.0` (auto-installed, bundles ffmpeg)

## Cross-Platform

Works on Windows, macOS, and Linux. Fonts auto-detected per platform.

## Multi-Language

Supports any language for narration and subtitles. TTS voices available for Chinese, English, Japanese, and more.

## License

MIT
