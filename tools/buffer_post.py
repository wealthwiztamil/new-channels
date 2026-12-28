"""Post a Reel to Instagram through Buffer (free plan; needs no Facebook Page).

Secret BUFFER_API_KEY: a personal key from https://publish.buffer.com/settings/api. It is only sent to
Buffer and never printed. The video goes straight to Buffer's upload service, so no public link is made.
"""
from __future__ import annotations

import base64
import os
import time
from pathlib import Path

import requests

API = "https://api.buffer.com"
UPLOAD = "https://uploads.buffer.com/uploads"


def ready() -> bool:
    return bool(os.environ.get("BUFFER_API_KEY", "").strip())


def _auth() -> dict:
    return {"Authorization": "Bearer " + os.environ["BUFFER_API_KEY"].strip()}


def gql(query: str, **variables) -> dict:
    r = requests.post(API, headers=_auth(), json={"query": query, "variables": variables}, timeout=60)
    try:
        d = r.json()
    except ValueError:
        raise RuntimeError(f"Buffer: HTTP {r.status_code} {r.text[:200]}")
    if d.get("errors"):
        raise RuntimeError("Buffer: " + "; ".join(str(e.get("message")) for e in d["errors"])[:400])
    if "data" not in d:
        raise RuntimeError(f"Buffer: HTTP {r.status_code} {str(d)[:200]}")
    return d["data"]


def channel(want: str) -> tuple[str, dict]:
    """(organization id, the Instagram channel with that name)."""
    want = want.lstrip("@").lower()
    for org in gql("{ account { organizations { id } } }")["account"]["organizations"]:
        for c in gql("query($o: OrganizationId!) { channels(input: {organizationId: $o}) { id name service } }", o=org["id"])["channels"]:
            if c["service"] == "instagram" and c["name"].lower() == want:
                return org["id"], c
    raise RuntimeError(f"Buffer-ல Instagram @{want} இல்ல")


def upload(org: str, video: Path) -> str:
    """Send the file to Buffer and wait until it is ready; returns the asset id."""
    def b64(x: str) -> str:
        return base64.b64encode(x.encode()).decode()
    size = video.stat().st_size
    if size > 99 * 1024 * 1024:
        raise RuntimeError(f"Buffer: video {size >> 20} MB, limit 100 MB")
    with open(video, "rb") as fh:
        r = requests.post(UPLOAD, data=fh, timeout=600, headers={
            **_auth(), "Tus-Resumable": "1.0.0", "Content-Type": "application/offset+octet-stream",
            "Upload-Length": str(size),
            "Upload-Metadata": f"filename {b64(video.name)},organizationId {b64(org)}"})
    if r.status_code not in (200, 201):
        raise RuntimeError(f"Buffer upload: HTTP {r.status_code} {r.text[:200]}")
    d = r.json()
    a = d.get("asset") or d.get("data") or d
    aid, status, wait = a["id"], a.get("status"), 5
    for _ in range(12):
        if status == "ready":
            return aid
        if status == "failed":
            break
        time.sleep(wait)
        wait = min(wait * 2, 60)
        edges = gql("query($i: AssetsInput!) { assets(input: $i) { edges { node { id status } } } }",
                    i={"organizationId": org, "ids": [aid]})["assets"]["edges"]
        status = next((e["node"]["status"] for e in edges if e["node"]["id"] == aid), status)
    raise RuntimeError(f"Buffer could not get the video ready ({status})")


def post_reel(want: str, video: Path, caption: str, when=None, cover: bool = True) -> str:   # cover: the picture at 0.2 s, where our cover card stands
    """Reel now, or at `when` (Buffer posts it at that minute). Returns Buffer's post id."""
    from datetime import timezone
    org, ch = channel(want)
    inp = {"channelId": ch["id"], "text": caption[:2200], "schedulingType": "automatic", "needsApproval": False,
           "mode": "customScheduled" if when else "shareNow",
           "assets": [{"video": {"id": upload(org, video), **({"metadata": {"thumbnailOffset": 200}} if cover else {})}}],
           # the voice is AI-made, so Instagram's AI label is switched on
           "metadata": {"instagram": {"type": "reel", "shouldShareToFeed": True, "isAiGenerated": True}}}
    if when:
        inp["dueAt"] = when.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z")
    d = gql("""mutation($i: CreatePostInput!) { createPost(input: $i) { __typename
      ... on PostActionSuccess { post { id } } ... on MutationError { message } } }""", i=inp)["createPost"]
    if not d.get("post"):
        raise RuntimeError(f"Buffer: {d.get('message', d)}")
    return d["post"]["id"]


def result(post_id: str, wait_s: int = 240) -> dict:
    """{"status", "link", "error"}; waits a little while Instagram is still taking the video."""
    end = time.time() + wait_s
    while True:
        p = gql("query($i: PostInput!) { post(input: $i) { status externalLink error { message } } }",
                i={"id": post_id})["post"]
        if p["status"] in ("sent", "error") or time.time() > end:
            return {"status": p["status"], "link": p.get("externalLink") or "",
                    "error": (p.get("error") or {}).get("message", "")}
        time.sleep(15)
