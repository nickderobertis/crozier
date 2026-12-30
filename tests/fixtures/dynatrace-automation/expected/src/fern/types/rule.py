

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .fixed_offset_rule import FixedOffsetRule
from .grouping_rule import GroupingRule
from .modification_info import ModificationInfo
from .r_rule import RRule
from .relative_offset_rule import RelativeOffsetRule
from .rule_rule_type import RuleRuleType


class Rule(UniversalBaseModel):
    id: typing.Optional[str] = None
    version: typing.Optional[int] = None
    title: str
    rule_type: typing_extensions.Annotated[
        RuleRuleType,
        FieldMetadata(alias="ruleType"),
        pydantic.Field(
            alias="ruleType",
            description="* `rrule` - rrule\n* `grouping` - grouping\n* `fixed_offset` - fixed_offset\n* `relative_offset` - relative_offset",
        ),
    ]
    """
    * `rrule` - rrule
    * `grouping` - grouping
    * `fixed_offset` - fixed_offset
    * `relative_offset` - relative_offset
    """

    rrule: typing.Optional[RRule] = None
    grouping_rule: typing_extensions.Annotated[
        typing.Optional[GroupingRule], FieldMetadata(alias="groupingRule"), pydantic.Field(alias="groupingRule")
    ] = None
    fixed_offset_rule: typing_extensions.Annotated[
        typing.Optional[FixedOffsetRule],
        FieldMetadata(alias="fixedOffsetRule"),
        pydantic.Field(alias="fixedOffsetRule"),
    ] = None
    relative_offset_rule: typing_extensions.Annotated[
        typing.Optional[RelativeOffsetRule],
        FieldMetadata(alias="relativeOffsetRule"),
        pydantic.Field(alias="relativeOffsetRule"),
    ] = None
    business_calendar: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="businessCalendar"), pydantic.Field(alias="businessCalendar")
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
