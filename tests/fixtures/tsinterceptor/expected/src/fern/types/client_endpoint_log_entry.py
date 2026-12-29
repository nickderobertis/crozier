

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ClientEndpointLogEntry(UniversalBaseModel):
    timestamp: typing.Optional[dt.datetime] = None
    message: typing.Optional[str] = None
    type: typing.Optional[str] = None
    client_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="clientName"), pydantic.Field(alias="clientName")
    ] = None
    data: typing.Optional[typing.Dict[str, typing.Any]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
