



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        Download,
        DownloadActionReqBody,
        DownloadActionResBody,
        DownloadMeta,
        DownloadPart,
        DownloadReqBodyContentLayout,
        DownloadStatus,
        DownloadTorrentRequestContentLayout,
        DownloadsTotalSpeedData,
        ErrorDetail,
        ErrorModel,
        FileSystemNode,
        FileSystemNodeType,
        GetFileSystemNodesResBody,
        GetTorrentsResBody,
        NullTime,
        Peer,
        PieceProgress,
        Torrent,
        TorrentActionReqBody,
        TorrentActionResBody,
        TorrentFileFlatTreeNode,
        TorrentFileFlatTreeNodePriority,
        TorrentFileTreeNode,
        TorrentFileTreeNodePriority,
        TorrentMeta,
        TorrentStatus,
        TorrentsTotalSpeedData,
        Tracker,
    )
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .client import AsyncFernApi, FernApi
    from .environment import FernApiEnvironment
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "AsyncFernApi": ".client",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "Download": ".types",
    "DownloadActionReqBody": ".types",
    "DownloadActionResBody": ".types",
    "DownloadMeta": ".types",
    "DownloadPart": ".types",
    "DownloadReqBodyContentLayout": ".types",
    "DownloadStatus": ".types",
    "DownloadTorrentRequestContentLayout": ".types",
    "DownloadsTotalSpeedData": ".types",
    "ErrorDetail": ".types",
    "ErrorModel": ".types",
    "FernApi": ".client",
    "FernApiEnvironment": ".environment",
    "FileSystemNode": ".types",
    "FileSystemNodeType": ".types",
    "GetFileSystemNodesResBody": ".types",
    "GetTorrentsResBody": ".types",
    "NullTime": ".types",
    "Peer": ".types",
    "PieceProgress": ".types",
    "Torrent": ".types",
    "TorrentActionReqBody": ".types",
    "TorrentActionResBody": ".types",
    "TorrentFileFlatTreeNode": ".types",
    "TorrentFileFlatTreeNodePriority": ".types",
    "TorrentFileTreeNode": ".types",
    "TorrentFileTreeNodePriority": ".types",
    "TorrentMeta": ".types",
    "TorrentStatus": ".types",
    "TorrentsTotalSpeedData": ".types",
    "Tracker": ".types",
    "__version__": ".version",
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
    "AsyncFernApi",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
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
    "FernApi",
    "FernApiEnvironment",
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
    "__version__",
]
