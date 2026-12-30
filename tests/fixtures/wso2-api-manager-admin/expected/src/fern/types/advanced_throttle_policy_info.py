

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .throttle_limit import ThrottleLimit
from .throttle_policy import ThrottlePolicy


class AdvancedThrottlePolicyInfo(ThrottlePolicy):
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
