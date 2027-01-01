import unittest

from qbittorrentapi.torrents import TorrentsAddedMetadata

from utils.qbittorrent import torrent_add_succeeded


class TorrentAddResultTests(unittest.TestCase):
    def test_legacy_success_response(self):
        self.assertTrue(torrent_add_succeeded("Ok."))

    def test_legacy_failure_response(self):
        self.assertFalse(torrent_add_succeeded("Fails."))

    def test_metadata_response_is_success(self):
        result = TorrentsAddedMetadata({"hash": "torrent-hash"})
        self.assertTrue(torrent_add_succeeded(result))

    def test_unexpected_response_type_is_not_success(self):
        self.assertFalse(torrent_add_succeeded({"hash": "torrent-hash"}))


if __name__ == "__main__":
    unittest.main()
