

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .server_info import ServerInfo


class ServerStatus(UniversalBaseModel):
    server_info: typing_extensions.Annotated[
        typing.Optional[ServerInfo], FieldMetadata(alias="serverInfo"), pydantic.Field(alias="serverInfo")
    ] = None
    last_seen: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="lastSeen"), pydantic.Field(alias="lastSeen")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
