

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AiWhitelistEnabledUpdate(UniversalBaseModel):
    enabled: typing.Optional[typing.Any] = pydantic.Field(default=None)
    """
    Legacy Boolean(enabled) truthiness is applied by the Rust route.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
