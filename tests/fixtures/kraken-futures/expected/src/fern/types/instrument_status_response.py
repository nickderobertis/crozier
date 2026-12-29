

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .instrument_status_items import InstrumentStatusItems


class InstrumentStatusResponse(UniversalBaseModel):
    server_time: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="serverTime"), pydantic.Field(alias="serverTime")
    ] = None
    result: typing.Optional[str] = None
    instrument_status: typing_extensions.Annotated[
        typing.Optional[typing.List[InstrumentStatusItems]],
        FieldMetadata(alias="instrumentStatus"),
        pydantic.Field(alias="instrumentStatus"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
