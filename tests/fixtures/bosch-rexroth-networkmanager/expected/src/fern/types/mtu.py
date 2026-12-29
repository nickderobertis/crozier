

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Mtu(UniversalBaseModel):
    """
    Mtu settings of devices
    """

    min: typing.Optional[int] = pydantic.Field(default=None)
    """
    Minimum mtu value
    """

    max: typing.Optional[int] = pydantic.Field(default=None)
    """
    Maximum mtu value
    """

    current: typing.Optional[int] = pydantic.Field(default=None)
    """
    Current mtu value
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
