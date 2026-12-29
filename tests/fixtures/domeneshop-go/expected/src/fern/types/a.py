

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .a_type import AType
from .base_record import BaseRecord


class A(BaseRecord):
    type: AType
    data: str = pydantic.Field()
    """
    IPv4 address
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
