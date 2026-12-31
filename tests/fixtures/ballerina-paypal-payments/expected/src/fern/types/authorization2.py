

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .authorization import Authorization
from .authorization2all_of2 import Authorization2AllOf2


class Authorization2(Authorization, Authorization2AllOf2):
    """
    The authorized payment transaction.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
