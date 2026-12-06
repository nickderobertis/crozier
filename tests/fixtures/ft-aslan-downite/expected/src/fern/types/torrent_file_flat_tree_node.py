

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .torrent_file_flat_tree_node_priority import TorrentFileFlatTreeNodePriority


class TorrentFileFlatTreeNode(UniversalBaseModel):
    name: str
    path: str
    priority: TorrentFileFlatTreeNodePriority

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
