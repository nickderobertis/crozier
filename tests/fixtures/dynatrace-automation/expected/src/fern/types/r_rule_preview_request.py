

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .r_rule import RRule


class RRulePreviewRequest(UniversalBaseModel):
    id: typing.Optional[str] = None
    count: typing.Optional[int] = None
    business_calendar: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="businessCalendar"), pydantic.Field(alias="businessCalendar")
    ] = None
    rrule: RRule

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
