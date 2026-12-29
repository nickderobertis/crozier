

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .base_record import BaseRecord
from .mx_type import MxType


class Mx(BaseRecord):
    type: MxType
    data: str = pydantic.Field()
    """
    The target MX host.
    """

    priority: int = pydantic.Field()
    """
    MX record priority, also known as preference. Lower values are usually preferred first, but this is not guaranteed
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
