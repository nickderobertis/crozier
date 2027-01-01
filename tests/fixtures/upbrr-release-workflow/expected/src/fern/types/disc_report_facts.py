

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .playlist_info import PlaylistInfo


class DiscReportFacts(UniversalBaseModel):
    playlist: typing_extensions.Annotated[
        PlaylistInfo, FieldMetadata(alias="Playlist"), pydantic.Field(alias="Playlist")
    ]
    summary: typing_extensions.Annotated[str, FieldMetadata(alias="Summary"), pydantic.Field(alias="Summary")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
