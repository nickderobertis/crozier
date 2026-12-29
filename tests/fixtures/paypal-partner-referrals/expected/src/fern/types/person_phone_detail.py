

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .phone import Phone
from .phone_type import PhoneType


class PersonPhoneDetail(Phone):
    type: PhoneType = pydantic.Field()
    """
    The type of phone number provided. For example, home, work, or mobile.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
