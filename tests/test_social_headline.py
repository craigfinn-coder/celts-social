"""The card uses the WordPress "Facebook headline" box when it is filled."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

import poll  # noqa: E402

BASE = {"id": 1, "title": {"rendered": "MacDermid on VAR as St Mirren Denied Tannadice Penalty"}}


def test_uses_facebook_headline_when_set():
    post = dict(BASE, meta={"cah_fb_headline": "  Celtic Penalty Official Misses Another Monitor Moment "})
    assert poll.social_headline(post) == "Celtic Penalty Official Misses Another Monitor Moment"


def test_falls_back_to_title_when_blank():
    for meta in ({"cah_fb_headline": ""}, {"cah_fb_headline": "   "}, {}, [], None):
        post = dict(BASE, meta=meta)
        assert poll.social_headline(post) == BASE["title"]["rendered"]


def test_no_meta_key_at_all():
    assert poll.social_headline(dict(BASE)) == BASE["title"]["rendered"]
