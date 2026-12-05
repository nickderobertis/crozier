

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata


class TorrentMeta(UniversalBaseModel):
    schema_: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="$schema"),
        pydantic.Field(alias="$schema", description="A URL to the JSON Schema for this object."),
    ] = None
    """
    A URL to the JSON Schema for this object.
    """

    files: typing.List["TorrentFileTreeNode"]
    infohash: str
    magnet: str
    name: str
    total_size: typing_extensions.Annotated[int, FieldMetadata(alias="totalSize"), pydantic.Field(alias="totalSize")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .torrent_file_tree_node import TorrentFileTreeNode

update_forward_refs(TorrentMeta, TorrentFileTreeNode=TorrentFileTreeNode)
