

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .peer import Peer
from .piece_progress import PieceProgress
from .torrent_status import TorrentStatus
from .tracker import Tracker


class Torrent(UniversalBaseModel):
    schema_: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="$schema"),
        pydantic.Field(alias="$schema", description="A URL to the JSON Schema for this object."),
    ] = None
    """
    A URL to the JSON Schema for this object.
    """

    amount_left: typing_extensions.Annotated[int, FieldMetadata(alias="amountLeft"), pydantic.Field(alias="amountLeft")]
    availability: float
    category: str
    comment: str
    created_at: typing_extensions.Annotated[int, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")]
    download_speed: typing_extensions.Annotated[
        float, FieldMetadata(alias="downloadSpeed"), pydantic.Field(alias="downloadSpeed")
    ]
    downloaded: int
    error: str
    eta: int
    files: typing.List["TorrentFileTreeNode"]
    infohash: str
    magnet: str
    name: str
    peer_count: typing_extensions.Annotated[int, FieldMetadata(alias="peerCount"), pydantic.Field(alias="peerCount")]
    peers: typing.List[Peer]
    piece_progress: typing_extensions.Annotated[
        typing.List[PieceProgress], FieldMetadata(alias="pieceProgress"), pydantic.Field(alias="pieceProgress")
    ]
    progress: float
    queue_number: typing_extensions.Annotated[
        int, FieldMetadata(alias="queueNumber"), pydantic.Field(alias="queueNumber")
    ]
    ratio: float
    save_path: typing_extensions.Annotated[str, FieldMetadata(alias="savePath"), pydantic.Field(alias="savePath")]
    seeds: int
    size_of_wanted: typing_extensions.Annotated[
        int, FieldMetadata(alias="sizeOfWanted"), pydantic.Field(alias="sizeOfWanted")
    ]
    started_at: typing_extensions.Annotated[int, FieldMetadata(alias="startedAt"), pydantic.Field(alias="startedAt")]
    status: TorrentStatus
    tags: typing.List[str]
    time_active: typing_extensions.Annotated[int, FieldMetadata(alias="timeActive"), pydantic.Field(alias="timeActive")]
    total_size: typing_extensions.Annotated[int, FieldMetadata(alias="totalSize"), pydantic.Field(alias="totalSize")]
    trackers: typing.List[Tracker]
    upload_speed: typing_extensions.Annotated[
        float, FieldMetadata(alias="uploadSpeed"), pydantic.Field(alias="uploadSpeed")
    ]
    uploaded: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .torrent_file_tree_node import TorrentFileTreeNode

update_forward_refs(Torrent, TorrentFileTreeNode=TorrentFileTreeNode)
