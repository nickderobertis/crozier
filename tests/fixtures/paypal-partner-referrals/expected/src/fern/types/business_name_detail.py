

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .business_name import BusinessName
from .business_name_type import BusinessNameType


class BusinessNameDetail(BusinessName):
    type: BusinessNameType = pydantic.Field()
    """
    The type of business name. For example, trading name.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
