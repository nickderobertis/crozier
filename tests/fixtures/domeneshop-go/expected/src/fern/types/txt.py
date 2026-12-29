

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .base_record import BaseRecord
from .txt_type import TxtType


class Txt(BaseRecord):
    type: TxtType
    data: str = pydantic.Field()
    """
    Freeform text field.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
