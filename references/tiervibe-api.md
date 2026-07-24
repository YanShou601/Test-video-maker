# TierVibe API Reference

## Fetch tier list data

```
GET https://tiervibe.com/api/posts/{publicId}
```

Returns JSON with the full tier list structure.

### Response fields

| Field | Type | Description |
|---|---|---|
| `postId` | int | Internal post ID |
| `publicId` | string | Public URL identifier (e.g. `mGw0NA5Gy0`) |
| `title` | string | Tier list title |
| `tierCount` | int | Number of active tiers (1-15) |
| `bgBrightness` | int | Board background brightness 0-100 |
| `fullImageUrl` | string/null | Full-resolution board image (often null) |
| `thumbUrl` | string | Thumbnail of the board |
| `blurhash` | string | BlurHash for placeholder |
| `status` | string | `published` or `draft` |
| `T{n}name` | string | Tier n label (n=1..15) |
| `T{n}color` | string | Tier n title-bar hex color |
| `T{n}images` | array | Cards in tier n: `[{id, imageUrl}]` |
| `T{n}size` | string | Tier n font size |
| `C{n}images` | array | Candidate pool cards (n=1..3) |

### Card image object

```json
{
  "id": "8962089c-...",
  "imageUrl": "https://cdn.tiervibe.com/cardimage/2026/07/23/occ2ab5pfbk3.webp"
}
```

**Note:** The API does NOT return card text labels. Card names are embedded in the
images themselves. Use AI vision to identify each card.

## Image URLs

| Type | Pattern | Notes |
|---|---|---|
| Card image | `https://cdn.tiervibe.com/cardimage/{date}/{hash}.webp` | Individual card |
| OG image | `https://tiervibe.com/og/{publicId}.jpg` | Board preview (~60KB) |
| Thumbnail | `https://cdn.tiervibe.com/fullImage/{date}/{hash}_thumb.webp` | Small thumb |
| Full image | `fullImageUrl` field | Often null; user-generated |

## URL format

Tier list pages: `https://tiervibe.com/t/{publicId}`

The `publicId` is a 10-char alphanumeric string.
