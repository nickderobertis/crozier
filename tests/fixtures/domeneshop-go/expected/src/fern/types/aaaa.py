

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .aaaa_type import AaaaType
from .base_record import BaseRecord


class Aaaa(BaseRecord):
    type: AaaaType
    data: str = pydantic.Field()
    """
    IPv6 address
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
