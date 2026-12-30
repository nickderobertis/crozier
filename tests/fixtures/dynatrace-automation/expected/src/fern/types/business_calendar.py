

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .holidays import Holidays
from .modification_info import ModificationInfo
from .weekdays import Weekdays


class BusinessCalendar(UniversalBaseModel):
    id: typing.Optional[str] = None
    title: str
    version: typing.Optional[int] = None
    weekstart: typing.Optional[int] = None
    weekdays: typing.Optional[Weekdays] = None
    holidays: typing.Optional[Holidays] = None
    valid_from: typing_extensions.Annotated[
        typing.Optional[dt.date], FieldMetadata(alias="validFrom"), pydantic.Field(alias="validFrom")
    ] = None
    valid_to: typing_extensions.Annotated[
        typing.Optional[dt.date], FieldMetadata(alias="validTo"), pydantic.Field(alias="validTo")
    ] = None
    description: typing.Optional[str] = None
    modification_info: typing_extensions.Annotated[
        typing.Optional[ModificationInfo],
        FieldMetadata(alias="modificationInfo"),
        pydantic.Field(alias="modificationInfo"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
