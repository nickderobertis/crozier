

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .email_address_object import EmailAddressObject
from .email_address_verification import EmailAddressVerification
from .identification_link import IdentificationLink


class EmailAddress(UniversalBaseModel):
    id: typing.Optional[str] = None
    object: EmailAddressObject = pydantic.Field()
    """
    String representing the object's type. Objects of the same type share the same value.
    """

    email_address: str
    reserved: bool
    verification: typing.Optional[EmailAddressVerification] = None
    linked_to: typing.List[IdentificationLink]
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
