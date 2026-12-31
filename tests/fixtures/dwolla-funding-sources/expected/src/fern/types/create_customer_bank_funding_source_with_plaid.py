

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .create_customer_bank_funding_source_with_plaid_bank_account_type import (
    CreateCustomerBankFundingSourceWithPlaidBankAccountType,
)
from .create_customer_bank_funding_source_with_plaid_channels_item import (
    CreateCustomerBankFundingSourceWithPlaidChannelsItem,
)
from .create_customer_bank_funding_source_with_plaid_links import CreateCustomerBankFundingSourceWithPlaidLinks


class CreateCustomerBankFundingSourceWithPlaid(UniversalBaseModel):
    """
    Schema for creating a bank funding source using a Plaid processor token.
    """

    plaid_token: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="plaidToken"),
        pydantic.Field(
            alias="plaidToken", description="A processor token obtained from Plaid for adding and verifying a bank"
        ),
    ]
    """
    A processor token obtained from Plaid for adding and verifying a bank
    """

    bank_account_type: typing_extensions.Annotated[
        CreateCustomerBankFundingSourceWithPlaidBankAccountType,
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

    channels: typing.Optional[typing.List[CreateCustomerBankFundingSourceWithPlaidChannelsItem]] = pydantic.Field(
        default=None
    )
    """
    An array containing a list of processing channels. ACH is the default processing channel for bank transfers.
    """

    links: typing_extensions.Annotated[
        typing.Optional[CreateCustomerBankFundingSourceWithPlaidLinks],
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
