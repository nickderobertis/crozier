

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .create_customer_virtual_account_funding_source_bank_account_type import (
    CreateCustomerVirtualAccountFundingSourceBankAccountType,
)
from .create_customer_virtual_account_funding_source_type import CreateCustomerVirtualAccountFundingSourceType


class CreateCustomerVirtualAccountFundingSource(UniversalBaseModel):
    """
    Schema for creating a Virtual Account Number (VAN) . VANs are unique account numbers for receiving external transactions into a Dwolla Balance.
    """

    name: str = pydantic.Field()
    """
    Arbitrary nickname for the funding source. Must be 50 characters or less.
    """

    type: CreateCustomerVirtualAccountFundingSourceType = pydantic.Field()
    """
    Type of funding source. Must be set to "virtual" for VAN creation.
    """

    bank_account_type: typing_extensions.Annotated[
        CreateCustomerVirtualAccountFundingSourceBankAccountType,
        FieldMetadata(alias="bankAccountType"),
        pydantic.Field(
            alias="bankAccountType", description='Type of bank account. Must be "checking" for Virtual Account Numbers.'
        ),
    ]
    """
    Type of bank account. Must be "checking" for Virtual Account Numbers.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
