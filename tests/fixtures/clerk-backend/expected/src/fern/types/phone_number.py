

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .identification_link import IdentificationLink
from .phone_number_object import PhoneNumberObject
from .phone_number_verification import PhoneNumberVerification


class PhoneNumber(UniversalBaseModel):
    id: typing.Optional[str] = None
    object: PhoneNumberObject = pydantic.Field()
    """
    String representing the object's type. Objects of the same type share the same value.
    """

    phone_number: str
    reserved_for_second_factor: typing.Optional[bool] = None
    default_second_factor: typing.Optional[bool] = None
    reserved: bool
    verification: typing.Optional[PhoneNumberVerification] = None
    linked_to: typing.List[IdentificationLink]
    backup_codes: typing.Optional[typing.List[str]] = None
    created_at: int = pydantic.Field()
    """
    Unix timestamp of creation
    """

    updated_at: int = pydantic.Field()
    """
    Unix timestamp of creation
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
