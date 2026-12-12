"""Refresh docs/stats.json with follower counts for Learn Italian with Ines.

Each platform is optional: if its secrets are missing or its API call fails,
the previous count in stats.json is kept. Standard library only.

Environment variables (set as GitHub Actions secrets):
  YT_API_KEY                         YouTube Data API v3 key
  META_ACCESS_TOKEN                  long-lived Page token (covers IG + FB)
  IG_USER_ID                         Instagram Business/Creator account id
  FB_PAGE_ID                         Facebook Page id
  TIKTOK_CLIENT_KEY, TIKTOK_CLIENT_SECRET, TIKTOK_REFRESH_TOKEN
                                     TikTok Display API (scope user.info.stats)
"""
import datetime
import json
import os
import pathlib
import sys
import urllib.parse
import urllib.request

STATS = pathlib.Path(__file__).resolve().parent.parent / "docs" / "stats.json"
YT_CHANNEL_ID = "UCnHI4eyPpqo3eeojy9TvOJQ"
GRAPH = "https://graph.facebook.com/v21.0"


def get_json(url, data=None, headers=None):
    req = urllib.request.Request(url, data=data, headers=headers or {})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.load(r)


def youtube(env):
    key = env.get("YT_API_KEY")
    if not key:
        return None
    q = urllib.parse.urlencode({"part": "statistics", "id": YT_CHANNEL_ID, "key": key})
    d = get_json(f"https://www.googleapis.com/youtube/v3/channels?{q}")
    return int(d["items"][0]["statistics"]["subscriberCount"])


def instagram(env):
    tok, uid = env.get("META_ACCESS_TOKEN"), env.get("IG_USER_ID")
    if not (tok and uid):
        return None
    q = urllib.parse.urlencode({"fields": "followers_count", "access_token": tok})
    return int(get_json(f"{GRAPH}/{uid}?{q}")["followers_count"])


def facebook(env):
    tok, pid = env.get("META_ACCESS_TOKEN"), env.get("FB_PAGE_ID")
    if not (tok and pid):
        return None
    q = urllib.parse.urlencode({"fields": "followers_count", "access_token": tok})
    return int(get_json(f"{GRAPH}/{pid}?{q}")["followers_count"])


def tiktok(env):
    ck, cs, rt = (env.get(k) for k in ("TIKTOK_CLIENT_KEY", "TIKTOK_CLIENT_SECRET", "TIKTOK_REFRESH_TOKEN"))
    if not (ck and cs and rt):
        return None
    body = urllib.parse.urlencode({
        "client_key": ck, "client_secret": cs,
        "grant_type": "refresh_token", "refresh_token": rt,
    }).encode()
    tok = get_json("https://open.tiktokapis.com/v2/oauth/token/", data=body,
                   headers={"Content-Type": "application/x-www-form-urlencoded"})["access_token"]
    d = get_json("https://open.tiktokapis.com/v2/user/info/?fields=follower_count",
                 headers={"Authorization": f"Bearer {tok}"})
    return int(d["data"]["user"]["follower_count"])


FETCHERS = {"youtube": youtube, "instagram": instagram, "tiktok": tiktok, "facebook": facebook}


def update(stats, env, today):
    """Apply fresh counts to stats in place; return names of platforms updated."""
    changed = []
    for name, fetch in FETCHERS.items():
        try:
            count = fetch(env)
        except Exception as e:  # keep the old value on any API failure
            print(f"{name}: failed ({e.__class__.__name__}: {e})", file=sys.stderr)
            continue
        if count is None:
            print(f"{name}: no credentials, keeping {stats['platforms'][name]['count']}")
            continue
        stats["platforms"][name] = {"count": count, "source": "api"}
        changed.append(name)
        print(f"{name}: {count}")
    if changed:
        stats["updated"] = today
        stats["source"] = "api"
    return changed


def main():
    stats = json.loads(STATS.read_text())
    update(stats, os.environ, datetime.date.today().isoformat())
    STATS.write_text(json.dumps(stats, indent=2) + "\n")


if __name__ == "__main__":
    main()
