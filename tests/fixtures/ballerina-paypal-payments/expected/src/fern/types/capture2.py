

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .capture import Capture
from .capture2all_of2 import Capture2AllOf2


class Capture2(Capture, Capture2AllOf2):
    """
    A captured payment.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
