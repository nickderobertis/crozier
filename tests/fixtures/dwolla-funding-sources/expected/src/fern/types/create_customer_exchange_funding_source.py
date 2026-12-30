

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .create_customer_exchange_funding_source_bank_account_type import (
    CreateCustomerExchangeFundingSourceBankAccountType,
)
from .create_customer_exchange_funding_source_links import CreateCustomerExchangeFundingSourceLinks


class CreateCustomerExchangeFundingSource(UniversalBaseModel):
    """
    Schema for creating a funding source using an exchange resource. This method is used when the bank account information is obtained via Instant Account Verification (IAV) through an exchange partner (like Plaid, MX, or Finicity).
    """

    links: typing_extensions.Annotated[
        CreateCustomerExchangeFundingSourceLinks, FieldMetadata(alias="_links"), pydantic.Field(alias="_links")
    ]
    bank_account_type: typing_extensions.Annotated[
        CreateCustomerExchangeFundingSourceBankAccountType,
        FieldMetadata(alias="bankAccountType"),
        pydantic.Field(alias="bankAccountType", description="Type of bank account"),
    ]
    """
    Type of bank account
    """

    name: str = pydantic.Field()
    """
    Arbitrary nickname for the funding source. Must be 50 characters or less.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
