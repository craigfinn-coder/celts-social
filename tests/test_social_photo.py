"""The card uses the WordPress "Social card photo" when one is picked."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

import poll  # noqa: E402

FEATURED = "https://celtsarehere.com/player.jpg"
PICKED = "https://celtsarehere.com/huddle.jpg"
BASE = {"id": 1, "title": {"rendered": "T"}, "jetpack_featured_media_url": FEATURED}


class _R:
    def __init__(self, url):
        self.content = url.encode()


def test_uses_picked_photo(monkeypatch):
    monkeypatch.setattr(poll, "_get", lambda u, **k: _R(u))
    assert poll.card_photo(dict(BASE, cah_social_image_url=PICKED)) == (PICKED, PICKED.encode())


def test_empty_box_uses_featured(monkeypatch):
    monkeypatch.setattr(poll, "_get", lambda u, **k: _R(u))
    for v in ("", None, False, 0, [], "not a link"):
        assert poll.card_photo(dict(BASE, cah_social_image_url=v))[0] == FEATURED
    assert poll.card_photo(dict(BASE))[0] == FEATURED


def test_broken_picked_photo_falls_back(monkeypatch):
    def get(u, **k):
        if u == PICKED:
            raise RuntimeError("404")
        return _R(u)
    monkeypatch.setattr(poll, "_get", get)
    assert poll.card_photo(dict(BASE, cah_social_image_url=PICKED))[0] == FEATURED


def test_no_photo_at_all(monkeypatch):
    monkeypatch.setattr(poll, "featured_image_url", lambda p: None)
    assert poll.card_photo({"id": 1}) is None
