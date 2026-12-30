

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .grouping_rule import GroupingRule


class GroupingRulePreviewRequest(UniversalBaseModel):
    id: typing.Optional[str] = None
    count: typing.Optional[int] = None
    business_calendar: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="businessCalendar"), pydantic.Field(alias="businessCalendar")
    ] = None
    grouping_rule: typing_extensions.Annotated[
        GroupingRule, FieldMetadata(alias="groupingRule"), pydantic.Field(alias="groupingRule")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
