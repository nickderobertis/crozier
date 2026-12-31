

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CapabilityVersionPolicyDeprecationPolicy(UniversalBaseModel):
    warning_period_days: typing.Optional[int] = None
    auto_deprecate_after_days: typing.Optional[int] = None
    notify_channels: typing.Optional[typing.List[str]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
