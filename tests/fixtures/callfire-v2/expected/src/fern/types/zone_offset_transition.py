

from __future__ import annotations

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .duration import Duration


class ZoneOffsetTransition(UniversalBaseModel):
    """
    ~
    """

    date_time_after: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="dateTimeAfter"),
        pydantic.Field(alias="dateTimeAfter", description="~"),
    ] = None
    """
    ~
    """

    date_time_before: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="dateTimeBefore"),
        pydantic.Field(alias="dateTimeBefore", description="~"),
    ] = None
    """
    ~
    """

    duration: typing.Optional[Duration] = None
    gap: typing.Optional[bool] = pydantic.Field(default=None)
    """
    ~
    """

    instant: typing.Optional[int] = pydantic.Field(default=None)
    """
    ~
    """

    offset_after: typing_extensions.Annotated[
        typing.Optional["ZoneOffset"], FieldMetadata(alias="offsetAfter"), pydantic.Field(alias="offsetAfter")
    ] = None
    offset_before: typing_extensions.Annotated[
        typing.Optional["ZoneOffset"], FieldMetadata(alias="offsetBefore"), pydantic.Field(alias="offsetBefore")
    ] = None
    overlap: typing.Optional[bool] = pydantic.Field(default=None)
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
from .zone_offset_transition_rule import ZoneOffsetTransitionRule
from .zone_rules import ZoneRules

update_forward_refs(
    ZoneOffsetTransition, ZoneOffset=ZoneOffset, ZoneOffsetTransitionRule=ZoneOffsetTransitionRule, ZoneRules=ZoneRules
)
