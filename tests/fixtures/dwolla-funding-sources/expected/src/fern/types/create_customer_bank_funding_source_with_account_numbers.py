

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .create_customer_bank_funding_source_with_account_numbers_bank_account_type import (
    CreateCustomerBankFundingSourceWithAccountNumbersBankAccountType,
)
from .create_customer_bank_funding_source_with_account_numbers_channels_item import (
    CreateCustomerBankFundingSourceWithAccountNumbersChannelsItem,
)
from .create_customer_bank_funding_source_with_account_numbers_links import (
    CreateCustomerBankFundingSourceWithAccountNumbersLinks,
)


class CreateCustomerBankFundingSourceWithAccountNumbers(UniversalBaseModel):
    """
    Schema for creating a basic bank funding source using routing and account numbers. This is the traditional method of adding a bank account.
    """

    routing_number: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="routingNumber"),
        pydantic.Field(
            alias="routingNumber",
            description="A bank routing number that identifies a bank or credit union in the U.S.",
        ),
    ]
    """
    A bank routing number that identifies a bank or credit union in the U.S.
    """

    account_number: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="accountNumber"),
        pydantic.Field(alias="accountNumber", description="The bank account number"),
    ]
    """
    The bank account number
    """

    bank_account_type: typing_extensions.Annotated[
        CreateCustomerBankFundingSourceWithAccountNumbersBankAccountType,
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

    verified: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Use when creating an unverified bank account.
    """

    channels: typing.Optional[typing.List[CreateCustomerBankFundingSourceWithAccountNumbersChannelsItem]] = (
        pydantic.Field(default=None)
    )
    """
    An array containing a list of processing channels. ACH is the default processing channel for bank transfers.
    """

    links: typing_extensions.Annotated[
        typing.Optional[CreateCustomerBankFundingSourceWithAccountNumbersLinks],
        FieldMetadata(alias="_links"),
        pydantic.Field(alias="_links"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
