

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata


class ZoneOffset(UniversalBaseModel):
    """
    ~
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    ~
    """

    rules: typing.Optional["ZoneRules"] = None
    total_seconds: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="totalSeconds"), pydantic.Field(alias="totalSeconds", description="~")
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


from .zone_offset_transition import ZoneOffsetTransition
from .zone_offset_transition_rule import ZoneOffsetTransitionRule
from .zone_rules import ZoneRules

update_forward_refs(
    ZoneOffset,
    ZoneOffsetTransition=ZoneOffsetTransition,
    ZoneOffsetTransitionRule=ZoneOffsetTransitionRule,
    ZoneRules=ZoneRules,
)
