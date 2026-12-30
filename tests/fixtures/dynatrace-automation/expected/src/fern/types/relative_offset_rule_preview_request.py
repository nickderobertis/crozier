

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .relative_offset_rule import RelativeOffsetRule


class RelativeOffsetRulePreviewRequest(UniversalBaseModel):
    id: typing.Optional[str] = None
    count: typing.Optional[int] = None
    business_calendar: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="businessCalendar"), pydantic.Field(alias="businessCalendar")
    ] = None
    relative_offset_rule: typing_extensions.Annotated[
        RelativeOffsetRule, FieldMetadata(alias="relativeOffsetRule"), pydantic.Field(alias="relativeOffsetRule")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
