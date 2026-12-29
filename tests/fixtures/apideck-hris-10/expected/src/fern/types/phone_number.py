

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .phone_number_type import PhoneNumberType


class PhoneNumber(UniversalBaseModel):
    area_code: typing.Optional[str] = pydantic.Field(default=None)
    """
    The area code of the phone number, e.g. 323
    """

    country_code: typing.Optional[str] = pydantic.Field(default=None)
    """
    The country code of the phone number, e.g. +1
    """

    extension: typing.Optional[str] = pydantic.Field(default=None)
    """
    The extension of the phone number
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique identifier of the phone number
    """

    number: str = pydantic.Field()
    """
    The phone number
    """

    type: typing.Optional[PhoneNumberType] = pydantic.Field(default=None)
    """
    The type of phone number
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
