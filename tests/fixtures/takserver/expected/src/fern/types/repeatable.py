

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Repeatable(UniversalBaseModel):
    uid: typing.Optional[str] = None
    repeat_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="repeatType"), pydantic.Field(alias="repeatType")
    ] = None
    cot_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="cotType"), pydantic.Field(alias="cotType")
    ] = None
    date_time_activated: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="dateTimeActivated"),
        pydantic.Field(alias="dateTimeActivated"),
    ] = None
    xml: typing.Optional[str] = None
    callsign: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
