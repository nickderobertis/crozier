

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .conditional_group import ConditionalGroup
from .throttle_limit import ThrottleLimit
from .throttle_policy import ThrottlePolicy


class AdvancedThrottlePolicy(ThrottlePolicy):
    conditional_groups: typing_extensions.Annotated[
        typing.Optional[typing.List[ConditionalGroup]],
        FieldMetadata(alias="conditionalGroups"),
        pydantic.Field(alias="conditionalGroups"),
    ] = None
    default_limit: typing_extensions.Annotated[
        ThrottleLimit, FieldMetadata(alias="defaultLimit"), pydantic.Field(alias="defaultLimit")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
