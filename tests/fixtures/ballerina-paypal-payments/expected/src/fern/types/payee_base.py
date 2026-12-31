

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .account_id import AccountId
from .email import Email


class PayeeBase(UniversalBaseModel):
    """
    The details for the merchant who receives the funds and fulfills the order. The merchant is also known as the payee.
    """

    email_address: typing.Optional[Email] = None
    merchant_id: typing.Optional[AccountId] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
