

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .media_status_sync import MediaStatusSync


class MediaStatus(UniversalBaseModel):
    configured: bool
    tmdb: bool
    motn: bool
    region: str
    language: str
    revision: int
    library_etag: typing_extensions.Annotated[
        int, FieldMetadata(alias="libraryEtag"), pydantic.Field(alias="libraryEtag")
    ]
    library_count: typing_extensions.Annotated[
        int, FieldMetadata(alias="libraryCount"), pydantic.Field(alias="libraryCount")
    ]
    server_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="serverId"), pydantic.Field(alias="serverId")
    ] = None
    server_name: typing_extensions.Annotated[str, FieldMetadata(alias="serverName"), pydantic.Field(alias="serverName")]
    sync: typing.Optional[MediaStatusSync] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
