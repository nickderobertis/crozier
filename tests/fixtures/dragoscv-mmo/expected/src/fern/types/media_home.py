

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .home_row import HomeRow


class MediaHome(UniversalBaseModel):
    region: str
    profile: str
    configured: bool = pydantic.Field()
    """
    TMDB key present; rows are empty when false.
    """

    revision: int
    library_etag: typing_extensions.Annotated[
        int, FieldMetadata(alias="libraryEtag"), pydantic.Field(alias="libraryEtag")
    ]
    server_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="serverId"),
        pydantic.Field(alias="serverId", description="Device id of this server (attribution in multi-server setups)."),
    ] = None
    """
    Device id of this server (attribution in multi-server setups).
    """

    server_name: typing_extensions.Annotated[str, FieldMetadata(alias="serverName"), pydantic.Field(alias="serverName")]
    rows: typing.List[HomeRow]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
