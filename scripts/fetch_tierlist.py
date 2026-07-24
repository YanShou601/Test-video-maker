#!/usr/bin/env python3
"""Fetch a TierVibe tier list: download card images + background, output manifest JSON."""

import argparse, json, os, re, sys, urllib.request, urllib.error

API_BASE = "https://tiervibe.com/api/posts"
OG_URL   = "https://tiervibe.com/og/{pid}.jpg"

def extract_public_id(url_or_id: str) -> str:
    m = re.search(r"tiervibe\.com/t/([A-Za-z0-9]+)", url_or_id)
    if m:
        return m.group(1)
    if re.fullmatch(r"[A-Za-z0-9]{6,20}", url_or_id.strip()):
        return url_or_id.strip()
    raise ValueError(f"Cannot extract public ID from: {url_or_id}")

def download(url: str, dest: str) -> bool:
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "TierListVideoMaker/1.0"})
        with urllib.request.urlopen(req, timeout=30) as resp, open(dest, "wb") as f:
            f.write(resp.read())
        return True
    except Exception as e:
        print(f"  [WARN] download failed: {url} -> {e}", file=sys.stderr)
        return False

def fetch_tierlist(url_or_id: str, out_dir: str) -> dict:
    public_id = extract_public_id(url_or_id)
    os.makedirs(out_dir, exist_ok=True)
    img_dir = os.path.join(out_dir, "images")
    os.makedirs(img_dir, exist_ok=True)

    # 1. Fetch API data
    api_url = f"{API_BASE}/{public_id}"
    print(f"Fetching tier list data: {api_url}")
    req = urllib.request.Request(api_url, headers={"User-Agent": "TierListVideoMaker/1.0"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.loads(resp.read().decode("utf-8"))

    title = data.get("title", "Untitled")
    tier_count = data.get("tierCount", 0)
    bg_brightness = data.get("bgBrightness", 0)
    print(f"Title: {title}  |  Tiers: {tier_count}  |  Brightness: {bg_brightness}")

    # 2. Download background image (OG image)
    bg_url = data.get("fullImageUrl") or OG_URL.format(pid=public_id)
    bg_ext = ".jpg" if ".jpg" in bg_url else ".webp" if ".webp" in bg_url else ".png"
    bg_path = os.path.join(out_dir, f"background{bg_ext}")
    print(f"Downloading background: {bg_url}")
    download(bg_url, bg_path)

    # Also try thumb as higher-res fallback
    thumb_url = data.get("thumbUrl", "")
    if thumb_url:
        thumb_path = os.path.join(out_dir, "background_thumb.webp")
        download(thumb_url, thumb_path)

    # 3. Parse tiers and download card images
    tiers = []
    card_index = 0
    for i in range(1, 16):
        tier_name = data.get(f"T{i}name", "")
        tier_color = data.get(f"T{i}color", "#333333")
        tier_images = data.get(f"T{i}images") or []
        if not tier_name or tier_name.startswith("T") and tier_name[1:].isdigit() and not tier_images:
            continue  # skip empty default tiers

        cards = []
        if isinstance(tier_images, dict):
            tier_images = [tier_images]
        for img_obj in tier_images:
            img_url = img_obj.get("imageUrl", "")
            if not img_url:
                continue
            ext = ".webp" if ".webp" in img_url else ".png" if ".png" in img_url else ".jpg"
            filename = f"card_{card_index:03d}{ext}"
            filepath = os.path.join(img_dir, filename)
            print(f"  [{tier_name}] Downloading card {card_index}: {img_url}")
            ok = download(img_url, filepath)
            cards.append({
                "index": card_index,
                "image_file": filename if ok else None,
                "image_url": img_url,
                "card_id": img_obj.get("id", ""),
                "label": "",  # to be filled by AI vision
            })
            card_index += 1

        if cards:
            tiers.append({
                "tier_index": i,
                "name": tier_name,
                "color": tier_color,
                "cards": cards,
            })

    manifest = {
        "public_id": public_id,
        "title": title,
        "tier_count": len(tiers),
        "total_cards": card_index,
        "bg_brightness": bg_brightness,
        "background_file": os.path.basename(bg_path),
        "background_url": bg_url,
        "tiers": tiers,
        "source_url": f"https://tiervibe.com/t/{public_id}",
    }

    manifest_path = os.path.join(out_dir, "manifest.json")
    with open(manifest_path, "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)
    print(f"\nManifest saved: {manifest_path}")
    print(f"Total cards downloaded: {card_index}")
    return manifest

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Fetch TierVibe tier list data and images")
    parser.add_argument("url", help="TierVibe URL or public ID")
    parser.add_argument("-o", "--output", default="tierlist_work", help="Output directory")
    args = parser.parse_args()
    fetch_tierlist(args.url, args.output)
