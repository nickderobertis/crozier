

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2
from ...core.serialization import FieldMetadata
from ...types.playlist import Playlist


class LibraryListPlaylistsResponsePlaylistsItem(Playlist):
    track_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="trackCount"), pydantic.Field(alias="trackCount")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
