---
name: tierlist-video-maker
description: >
  Turn a TierVibe tier list into a narrated video. Fetches tier list data and card images
  from a TierVibe URL, renders a high-resolution board image, uses AI vision to identify
  each card, generates narration script (user-reviewable), produces TTS audio with
  subtitles, and composes a video with scrolling tier-list background where each card is
  shown enlarged while being narrated. Use when the user wants to make/create a video from
  a TierVibe tier list, turn a tier list into a video, or narrate/explain a tier list
  ranking. Triggers: "tier list video", "tiervibe video", "tier list 做成视频",
  "排行榜视频", "tier list 讲解视频".
---

# TierList Video Maker

Turn any published TierVibe tier list into a narrated video with scrolling background.

## Workflow (follow in order)

### Step 1 — Fetch tier list data

```bash
python <skill_dir>/scripts/fetch_tierlist.py "<URL_OR_ID>" -o <work_dir>
```

Downloads all card images + background, writes `manifest.json`.
Verify: `total_cards > 0` and images exist in `<work_dir>/images/`.

### Step 2 — Render high-resolution board

```bash
python <skill_dir>/scripts/render_board.py <work_dir> --width 1920
```

Renders the full tier list board from downloaded card images at 1920px wide.
Output: `<work_dir>/board.png`. This is the video background.
If the board is taller than the video height, the video auto-scrolls top-to-bottom.

### Step 3 — Identify cards with AI vision

The API returns image URLs but NO text labels. Use vision to identify each card:

1. Read `manifest.json` for card image files.
2. View each card image, identify what it depicts (movie, character, product, etc.).
3. Record the label for each card.

### Step 4 — Generate narration script

Create `<work_dir>/narration_script.json`:

```json
{
  "title": "中国动画电影龙虎榜",
  "language": "zh",
  "intro": "大家好，今天来看看中国动画电影的排名...",
  "segments": [
    {
      "index": 0,
      "tier": "夯",
      "label": "哪吒之魔童降世",
      "narration": "第一名，哪吒之魔童降世。这部电影..."
    }
  ],
  "outro": "以上就是今天的排名，你觉得合理吗？"
}
```

Rules:
- Match the language of the tier list title (Chinese title → Chinese narration).
- Each segment: 1-3 sentences, concise and engaging.
- Group by tier: introduce each tier before its cards.
- `index` must match card index in `manifest.json`.

### Step 5 — User review

Present the narration script in readable format, ask user to confirm or modify.
Revise until approved. Write final version to `narration_script.json`.

### Step 6 — Generate TTS audio

```bash
python <skill_dir>/scripts/tts_narration.py generate <work_dir>/narration_script.json -o <work_dir> [-v VOICE]
```

Voice selection by language:
- Chinese: `zh-CN-YunxiNeural` (male, default) or `zh-CN-XiaoxiaoNeural` (female)
- English: `en-US-GuyNeural` (male) or `en-US-JennyNeural` (female)
- Japanese: `ja-JP-NanamiNeural` or `ja-JP-KeitaNeural`
- List all: `python <skill_dir>/scripts/tts_narration.py voices -l <lang_prefix>`

### Step 7 — Compose video

```bash
python <skill_dir>/scripts/generate_video.py <work_dir> -o <output.mp4> [--resolution 1920x1080]
```

Options:
- `--resolution 1920x1080` (landscape) or `1080x1920` (vertical/shorts)
- `--intro-duration 3.0` seconds for intro/outro

Features:
- Scrolling background: if board is taller than frame, scrolls top→bottom over total duration
- Card overlay: each card zoomed to center with tier badge and label
- Subtitles: auto-generates `subtitles.srt` alongside the video
- Cross-platform: works on Windows, macOS, and Linux

### Step 8 — Deliver

Provide the output video + subtitles file to the user.

## Dependencies

- Python 3.10+ (cross-platform)
- `Pillow`, `requests` (usually pre-installed)
- `edge-tts` (auto-installed; uses Microsoft online TTS, works on all platforms)
- `moviepy>=2.0` (auto-installed; bundles ffmpeg via imageio-ffmpeg)

All scripts use cross-platform font detection:
- Windows: Microsoft YaHei (msyh.ttc)
- macOS: PingFang SC
- Linux: Noto Sans CJK

## Multi-language support

The skill supports any language for narration and subtitles:
1. Set `"language"` field in narration_script.json
2. Choose appropriate TTS voice for the language
3. Subtitles are generated in the same language as narration
4. Card labels and tier names are preserved as-is from the tier list

## Troubleshooting

- **No card images**: Check URL is a published (not draft) post.
- **TTS fails**: Ensure network access; edge-tts uses Microsoft's online service.
- **Video encoding fails**: moviepy bundles ffmpeg; if issues, install ffmpeg separately.
- **Font missing**: Scripts fall back to default font; install Noto Sans CJK on Linux.
- **Card identification unclear**: Ask the user for help identifying specific cards.
