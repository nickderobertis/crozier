

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ConfigDream(UniversalBaseModel):
    auto: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Auto-trigger dream memory consolidation on new session start. Default: false.
    """

    interval_days: typing.Optional[int] = pydantic.Field(default=None)
    """
    Minimum days between automatic dream runs. Set to 0 to trigger on every new session. Default: 7.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
