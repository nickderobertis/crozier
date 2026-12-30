

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .media_kind import MediaKind


class LibraryIndexRow(UniversalBaseModel):
    server_file_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="serverFileId"),
        pydantic.Field(alias="serverFileId", description="Same id as /video/direct/{fileId}."),
    ]
    """
    Same id as /video/direct/{fileId}.
    """

    kind: MediaKind
    tmdb_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="tmdbId"),
        pydantic.Field(alias="tmdbId", description="Null when the title could not be matched (or no TMDB key)."),
    ] = None
    """
    Null when the title could not be matched (or no TMDB key).
    """

    season: typing.Optional[int] = None
    episode: typing.Optional[int] = None
    path: str
    size: int
    mtime: int
    updated_at: typing_extensions.Annotated[int, FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt")]
    rev: typing.Optional[int] = pydantic.Field(default=None)
    """
    Library etag at which this row was last written.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
