from qbittorrentapi.torrents import TorrentsAddedMetadata


def torrent_add_succeeded(result: object) -> bool:
    if isinstance(result, str):
        return "OK" in result.upper()
    return isinstance(result, TorrentsAddedMetadata)
