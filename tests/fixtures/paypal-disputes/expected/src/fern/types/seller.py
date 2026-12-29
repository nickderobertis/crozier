

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .email_address import EmailAddress


class Seller(UniversalBaseModel):
    """
    The details for the merchant who receives the funds and fulfills the order. For example, merchant ID, and contact email address.
    """

    email: typing.Optional[EmailAddress] = pydantic.Field(default=None)
    """
    The email address for the merchant's PayPal account.
    """

    merchant_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The PayPal account ID for the merchant.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the merchant.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
