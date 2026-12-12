import unittest
from unittest import mock

import update_stats as u


def base():
    return {"updated": "2026-01-01", "source": "manual",
            "platforms": {k: {"count": 1, "source": "manual"} for k in u.FETCHERS}}


class UpdateTest(unittest.TestCase):
    def test_no_credentials_keeps_everything(self):
        s = base()
        self.assertEqual(u.update(s, {}, "2026-12-12"), [])
        self.assertEqual(s, base())

    def test_success_updates_count_and_date(self):
        s = base()
        with mock.patch.dict(u.FETCHERS, {"youtube": lambda env: 250000}):
            self.assertEqual(u.update(s, {}, "2026-12-12"), ["youtube"])
        self.assertEqual(s["platforms"]["youtube"], {"count": 250000, "source": "api"})
        self.assertEqual(s["updated"], "2026-12-12")
        self.assertEqual(s["platforms"]["tiktok"]["count"], 1)

    def test_api_failure_keeps_old_value(self):
        def boom(env):
            raise ValueError("bad token")
        s = base()
        with mock.patch.dict(u.FETCHERS, {"instagram": boom}):
            self.assertEqual(u.update(s, {}, "2026-12-12"), [])
        self.assertEqual(s["platforms"]["instagram"]["count"], 1)
        self.assertEqual(s["updated"], "2026-01-01")


if __name__ == "__main__":
    unittest.main()
