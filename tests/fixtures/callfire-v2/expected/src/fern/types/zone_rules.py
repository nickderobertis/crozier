

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata


class ZoneRules(UniversalBaseModel):
    """
    ~
    """

    fixed_offset: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="fixedOffset"), pydantic.Field(alias="fixedOffset", description="~")
    ] = None
    """
    ~
    """

    transition_rules: typing_extensions.Annotated[
        typing.Optional[typing.List["ZoneOffsetTransitionRule"]],
        FieldMetadata(alias="transitionRules"),
        pydantic.Field(alias="transitionRules", description="~"),
    ] = None
    """
    ~
    """

    transitions: typing.Optional[typing.List["ZoneOffsetTransition"]] = pydantic.Field(default=None)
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
from .zone_offset_transition_rule import ZoneOffsetTransitionRule

update_forward_refs(
    ZoneRules,
    ZoneOffset=ZoneOffset,
    ZoneOffsetTransition=ZoneOffsetTransition,
    ZoneOffsetTransitionRule=ZoneOffsetTransitionRule,
)
