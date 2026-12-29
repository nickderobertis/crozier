

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .local_time import LocalTime
from .zone_offset_transition_rule_day_of_week import ZoneOffsetTransitionRuleDayOfWeek
from .zone_offset_transition_rule_month import ZoneOffsetTransitionRuleMonth
from .zone_offset_transition_rule_time_definition import ZoneOffsetTransitionRuleTimeDefinition


class ZoneOffsetTransitionRule(UniversalBaseModel):
    """
    ~
    """

    day_of_month_indicator: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="dayOfMonthIndicator"),
        pydantic.Field(alias="dayOfMonthIndicator", description="~"),
    ] = None
    """
    ~
    """

    day_of_week: typing_extensions.Annotated[
        typing.Optional[ZoneOffsetTransitionRuleDayOfWeek],
        FieldMetadata(alias="dayOfWeek"),
        pydantic.Field(alias="dayOfWeek", description="~"),
    ] = None
    """
    ~
    """

    local_time: typing_extensions.Annotated[
        typing.Optional[LocalTime], FieldMetadata(alias="localTime"), pydantic.Field(alias="localTime")
    ] = None
    midnight_end_of_day: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="midnightEndOfDay"),
        pydantic.Field(alias="midnightEndOfDay", description="~"),
    ] = None
    """
    ~
    """

    month: typing.Optional[ZoneOffsetTransitionRuleMonth] = pydantic.Field(default=None)
    """
    ~
    """

    offset_after: typing_extensions.Annotated[
        typing.Optional["ZoneOffset"], FieldMetadata(alias="offsetAfter"), pydantic.Field(alias="offsetAfter")
    ] = None
    offset_before: typing_extensions.Annotated[
        typing.Optional["ZoneOffset"], FieldMetadata(alias="offsetBefore"), pydantic.Field(alias="offsetBefore")
    ] = None
    standard_offset: typing_extensions.Annotated[
        typing.Optional["ZoneOffset"], FieldMetadata(alias="standardOffset"), pydantic.Field(alias="standardOffset")
    ] = None
    time_definition: typing_extensions.Annotated[
        typing.Optional[ZoneOffsetTransitionRuleTimeDefinition],
        FieldMetadata(alias="timeDefinition"),
        pydantic.Field(alias="timeDefinition", description="~"),
    ] = None
    """
    ~
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .zone_offset import ZoneOffset
from .zone_offset_transition import ZoneOffsetTransition
from .zone_rules import ZoneRules

update_forward_refs(
    ZoneOffsetTransitionRule, ZoneOffset=ZoneOffset, ZoneOffsetTransition=ZoneOffsetTransition, ZoneRules=ZoneRules
)
