

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .business_sub_type import BusinessSubType
from .business_type import BusinessType


class BusinessTypeInfo(UniversalBaseModel):
    """
    The type and subtype of the business.
    """

    type: typing.Optional[BusinessType] = pydantic.Field(default=None)
    """
    Type of business entity like corporation, sole prop, governmental.
    """

    subtype: typing.Optional[BusinessSubType] = pydantic.Field(default=None)
    """
    The sub classification of the business type.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
