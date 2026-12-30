

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .fixed_offset_rule import FixedOffsetRule
from .grouping_rule import GroupingRule
from .r_rule import RRule
from .relative_offset_rule import RelativeOffsetRule


class RulePreviewRequest_Rrule(UniversalBaseModel):
    rule_type: typing_extensions.Annotated[
        typing.Literal["rrule"], FieldMetadata(alias="ruleType"), pydantic.Field(alias="ruleType")
    ] = "rrule"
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


class RulePreviewRequest_Grouping(UniversalBaseModel):
    rule_type: typing_extensions.Annotated[
        typing.Literal["grouping"], FieldMetadata(alias="ruleType"), pydantic.Field(alias="ruleType")
    ] = "grouping"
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


class RulePreviewRequest_FixedOffset(UniversalBaseModel):
    rule_type: typing_extensions.Annotated[
        typing.Literal["fixed_offset"], FieldMetadata(alias="ruleType"), pydantic.Field(alias="ruleType")
    ] = "fixed_offset"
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


class RulePreviewRequest_RelativeOffset(UniversalBaseModel):
    rule_type: typing_extensions.Annotated[
        typing.Literal["relative_offset"], FieldMetadata(alias="ruleType"), pydantic.Field(alias="ruleType")
    ] = "relative_offset"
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


RulePreviewRequest = typing_extensions.Annotated[
    typing.Union[
        RulePreviewRequest_Rrule,
        RulePreviewRequest_Grouping,
        RulePreviewRequest_FixedOffset,
        RulePreviewRequest_RelativeOffset,
    ],
    pydantic.Field(discriminator="rule_type"),
]
