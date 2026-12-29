

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .base_record import BaseRecord
from .cname_type import CnameType


class Cname(BaseRecord):
    type: CnameType
    data: str = pydantic.Field()
    """
    The target hostname
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
