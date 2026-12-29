

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .account_holder_name import AccountHolderName
from .account_holder_short_name import AccountHolderShortName
from .account_identifiers import AccountIdentifiers
from .ae_branch_and_financial_institution_identification50 import AeBranchAndFinancialInstitutionIdentification50
from .ae_external_account_sub_type_code import AeExternalAccountSubTypeCode
from .ae_sharia_flag import AeShariaFlag
from .cbuae_account_account_type import CbuaeAccountAccountType
from .cbuae_account_status import CbuaeAccountStatus
from .customer_identifier import CustomerIdentifier
from .product_identifier import ProductIdentifier
from .t_currency import TCurrency


class CbuaeAccount(UniversalBaseModel):
    """
    The properties of an account
    """

    id: str = pydantic.Field()
    """
    Unique identifier for the account resource
    """

    product: typing.Optional[ProductIdentifier] = None
    multi_auth: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="multiAuth"),
        pydantic.Field(
            alias="multiAuth", description="Indicator that labels the account as requiring multiple authorizers"
        ),
    ] = None
    """
    Indicator that labels the account as requiring multiple authorizers
    """

    business_customer: typing_extensions.Annotated[
        typing.Optional[typing.List[CustomerIdentifier]],
        FieldMetadata(alias="businessCustomer"),
        pydantic.Field(
            alias="businessCustomer",
            description="Provides the customer identifiers for an account when the account is a business account",
        ),
    ] = None
    """
    Provides the customer identifiers for an account when the account is a business account
    """

    customers: typing.Optional[typing.List[CustomerIdentifier]] = pydantic.Field(default=None)
    """
    Provides the customer identifiers for an account when the account is a non-business account
    """

    account_holder_name: typing_extensions.Annotated[
        typing.Optional[AccountHolderName],
        FieldMetadata(alias="accountHolderName"),
        pydantic.Field(alias="accountHolderName"),
    ] = None
    account_holder_short_name: typing_extensions.Annotated[
        typing.Optional[AccountHolderShortName],
        FieldMetadata(alias="accountHolderShortName"),
        pydantic.Field(alias="accountHolderShortName"),
    ] = None
    status: typing.Optional[CbuaeAccountStatus] = pydantic.Field(default=None)
    """
    Specifies the status of account resource in code form.
    
    * Active: The account exist and is in an active state.
    
    * Inactive: The account is deemed not active by the LFI. Please refer to the
      [CBUAE Website](https://rulebook.centralbank.ae/en/rulebook/dormant-accounts-regulation)
      for qualification of Inactive status.
    
    * Dormant: Please refer to the [CBUAE Website](https://rulebook.centralbank.ae/en/rulebook/dormant-accounts-regulation)
      for the definition of Dormant status.
    
    * Unclaimed: Please refer to the [CBUAE Website](https://rulebook.centralbank.ae/en/rulebook/dormant-accounts-regulation)
      for the definition of Unclaimed status.
    
    * Deceased: The account holder has passed away.
    
    * Suspended: The account has been temporarily deactivated by the LFI for reasons such as
      suspicious activities or non-compliance with regulations. The account holder might
      be unable to access funds or perform transactions until the bank's requirements
      are met, and the suspension is lifted.
    
    * Closed: The account is closed
    """

    status_update_date_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="statusUpdateDateTime"),
        pydantic.Field(
            alias="statusUpdateDateTime", description="Date and time at which the resource status was updated."
        ),
    ] = None
    """
    Date and time at which the resource status was updated.
    """

    currency: typing.Optional[TCurrency] = None
    account_type: typing_extensions.Annotated[
        typing.Optional[CbuaeAccountAccountType],
        FieldMetadata(alias="accountType"),
        pydantic.Field(alias="accountType", description="Specifies the type of account (Retail, SME or Corporate)."),
    ] = None
    """
    Specifies the type of account (Retail, SME or Corporate).
    """

    account_sub_type: typing_extensions.Annotated[
        typing.Optional[AeExternalAccountSubTypeCode],
        FieldMetadata(alias="accountSubType"),
        pydantic.Field(alias="accountSubType"),
    ] = None
    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Specifies the description of the account sub-type.
    """

    nick_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="nickName"),
        pydantic.Field(
            alias="nickName",
            description="The nickname of the account, assigned by User 1 to provide an additional and easier means of identification of the account at the financial instituation",
        ),
    ] = None
    """
    The nickname of the account, assigned by User 1 to provide an additional and easier means of identification of the account at the financial instituation
    """

    opening_date: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="openingDate"),
        pydantic.Field(
            alias="openingDate",
            description="Date on which the account and its related basic services by financial institution started to be operational for User 1",
        ),
    ] = None
    """
    Date on which the account and its related basic services by financial institution started to be operational for User 1
    """

    maturity_date: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="maturityDate"),
        pydantic.Field(
            alias="maturityDate",
            description="\n* Fixed Term Savings Account\n  MaturityDate is the date on which the savings mature and the balance can be withdrawn by the User without penalty",
        ),
    ] = None
    """
    
    * Fixed Term Savings Account
      MaturityDate is the date on which the savings mature and the balance can be withdrawn by the User without penalty
    """

    account_numbers: typing_extensions.Annotated[
        typing.Optional[typing.List[AccountIdentifiers]],
        FieldMetadata(alias="accountNumbers"),
        pydantic.Field(
            alias="accountNumbers",
            description="Provides the account numbers that identity the account. This is separate to the `accountId`, which uniquely identifies the account resource.",
        ),
    ] = None
    """
    Provides the account numbers that identity the account. This is separate to the `accountId`, which uniquely identifies the account resource.
    """

    servicer: typing.Optional[AeBranchAndFinancialInstitutionIdentification50] = None
    is_sharia_compliant: typing_extensions.Annotated[
        typing.Optional[AeShariaFlag],
        FieldMetadata(alias="isShariaCompliant"),
        pydantic.Field(alias="isShariaCompliant"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
