

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .fixed_offset_rule import FixedOffsetRule


class FixedOffsetRulePreviewRequest(UniversalBaseModel):
    id: typing.Optional[str] = None
    count: typing.Optional[int] = None
    business_calendar: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="businessCalendar"), pydantic.Field(alias="businessCalendar")
    ] = None
    fixed_offset_rule: typing_extensions.Annotated[
        FixedOffsetRule, FieldMetadata(alias="fixedOffsetRule"), pydantic.Field(alias="fixedOffsetRule")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
