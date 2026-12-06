



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .download import Download
    from .download_action_req_body import DownloadActionReqBody
    from .download_action_res_body import DownloadActionResBody
    from .download_meta import DownloadMeta
    from .download_part import DownloadPart
    from .download_req_body_content_layout import DownloadReqBodyContentLayout
    from .download_status import DownloadStatus
    from .download_torrent_request_content_layout import DownloadTorrentRequestContentLayout
    from .downloads_total_speed_data import DownloadsTotalSpeedData
    from .error_detail import ErrorDetail
    from .error_model import ErrorModel
    from .file_system_node import FileSystemNode
    from .file_system_node_type import FileSystemNodeType
    from .get_file_system_nodes_res_body import GetFileSystemNodesResBody
    from .get_torrents_res_body import GetTorrentsResBody
    from .null_time import NullTime
    from .peer import Peer
    from .piece_progress import PieceProgress
    from .torrent import Torrent
    from .torrent_action_req_body import TorrentActionReqBody
    from .torrent_action_res_body import TorrentActionResBody
    from .torrent_file_flat_tree_node import TorrentFileFlatTreeNode
    from .torrent_file_flat_tree_node_priority import TorrentFileFlatTreeNodePriority
    from .torrent_file_tree_node import TorrentFileTreeNode
    from .torrent_file_tree_node_priority import TorrentFileTreeNodePriority
    from .torrent_meta import TorrentMeta
    from .torrent_status import TorrentStatus
    from .torrents_total_speed_data import TorrentsTotalSpeedData
    from .tracker import Tracker
_dynamic_imports: typing.Dict[str, str] = {
    "Download": ".download",
    "DownloadActionReqBody": ".download_action_req_body",
    "DownloadActionResBody": ".download_action_res_body",
    "DownloadMeta": ".download_meta",
    "DownloadPart": ".download_part",
    "DownloadReqBodyContentLayout": ".download_req_body_content_layout",
    "DownloadStatus": ".download_status",
    "DownloadTorrentRequestContentLayout": ".download_torrent_request_content_layout",
    "DownloadsTotalSpeedData": ".downloads_total_speed_data",
    "ErrorDetail": ".error_detail",
    "ErrorModel": ".error_model",
    "FileSystemNode": ".file_system_node",
    "FileSystemNodeType": ".file_system_node_type",
    "GetFileSystemNodesResBody": ".get_file_system_nodes_res_body",
    "GetTorrentsResBody": ".get_torrents_res_body",
    "NullTime": ".null_time",
    "Peer": ".peer",
    "PieceProgress": ".piece_progress",
    "Torrent": ".torrent",
    "TorrentActionReqBody": ".torrent_action_req_body",
    "TorrentActionResBody": ".torrent_action_res_body",
    "TorrentFileFlatTreeNode": ".torrent_file_flat_tree_node",
    "TorrentFileFlatTreeNodePriority": ".torrent_file_flat_tree_node_priority",
    "TorrentFileTreeNode": ".torrent_file_tree_node",
    "TorrentFileTreeNodePriority": ".torrent_file_tree_node_priority",
    "TorrentMeta": ".torrent_meta",
    "TorrentStatus": ".torrent_status",
    "TorrentsTotalSpeedData": ".torrents_total_speed_data",
    "Tracker": ".tracker",
}


def __getattr__(attr_name: str) -> typing.Any:
    module_name = _dynamic_imports.get(attr_name)
    if module_name is None:
        raise AttributeError(f"No {attr_name} found in _dynamic_imports for module name -> {__name__}")
    try:
        module = import_module(module_name, __package__)
        if module_name == f".{attr_name}":
            return module
        else:
            return getattr(module, attr_name)
    except ImportError as e:
        raise ImportError(f"Failed to import {attr_name} from {module_name}: {e}") from e
    except AttributeError as e:
        raise AttributeError(f"Failed to get {attr_name} from {module_name}: {e}") from e


def __dir__():
    lazy_attrs = list(_dynamic_imports.keys())
    return sorted(lazy_attrs)


__all__ = [
    "Download",
    "DownloadActionReqBody",
    "DownloadActionResBody",
    "DownloadMeta",
    "DownloadPart",
    "DownloadReqBodyContentLayout",
    "DownloadStatus",
    "DownloadTorrentRequestContentLayout",
    "DownloadsTotalSpeedData",
    "ErrorDetail",
    "ErrorModel",
    "FileSystemNode",
    "FileSystemNodeType",
    "GetFileSystemNodesResBody",
    "GetTorrentsResBody",
    "NullTime",
    "Peer",
    "PieceProgress",
    "Torrent",
    "TorrentActionReqBody",
    "TorrentActionResBody",
    "TorrentFileFlatTreeNode",
    "TorrentFileFlatTreeNodePriority",
    "TorrentFileTreeNode",
    "TorrentFileTreeNodePriority",
    "TorrentMeta",
    "TorrentStatus",
    "TorrentsTotalSpeedData",
    "Tracker",
]
