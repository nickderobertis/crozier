

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class LatencyAlertDetailsCooldownPeriod(UniversalBaseModel):
    label: str = pydantic.Field()
    """
    Human readable period label
    """

    value: float = pydantic.Field()
    """
    Period value in milliseconds
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
