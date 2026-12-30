

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ClientEndpoint(UniversalBaseModel):
    callsign: typing.Optional[str] = None
    uid: typing.Optional[str] = None
    username: typing.Optional[str] = None
    last_event_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="lastEventTime"), pydantic.Field(alias="lastEventTime")
    ] = None
    last_status: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="lastStatus"), pydantic.Field(alias="lastStatus")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
