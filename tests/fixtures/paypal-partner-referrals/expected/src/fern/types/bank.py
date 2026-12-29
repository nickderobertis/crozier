

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .bank_account_type import BankAccountType
from .bank_branch_location import BankBranchLocation
from .currency_code import CurrencyCode
from .identifier_list import IdentifierList
from .mandate import Mandate


class Bank(UniversalBaseModel):
    """
    The bank account information.
    """

    nick_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The user-provided short name for the user's bank account.
    """

    account_number: str = pydantic.Field()
    """
    The bank account number.
    """

    account_type: BankAccountType = pydantic.Field()
    """
    The type of bank account.
    """

    currency_code: typing.Optional[CurrencyCode] = pydantic.Field(default=None)
    """
    The primary currency code of the bank account.
    """

    identifiers: typing.Optional[IdentifierList] = None
    branch_location: typing.Optional[BankBranchLocation] = pydantic.Field(default=None)
    """
    The portable international postal address. Maps to [AddressValidationMetadata](https://github.com/googlei18n/libaddressinput/wiki/AddressValidationMetadata) and HTML 5.1 [Autofilling form controls: the autocomplete attribute](https://www.w3.org/TR/html51/sec-forms.html#autofilling-form-controls-the-autocomplete-attribute).
    """

    mandate: typing.Optional[Mandate] = pydantic.Field(default=None)
    """
    Mandate for this bank account.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
