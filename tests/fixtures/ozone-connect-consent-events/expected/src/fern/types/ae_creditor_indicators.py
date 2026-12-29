

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_account_type_code import AeAccountTypeCode
from .ae_additional_account_holder_identifiers import AeAdditionalAccountHolderIdentifiers
from .ae_creditor_indicators_merchant_details import AeCreditorIndicatorsMerchantDetails
from .ae_creditor_indicators_supplementary_data import AeCreditorIndicatorsSupplementaryData
from .ae_is_creditor_pre_populated import AeIsCreditorPrePopulated
from .ae_is_verifiedby_tpp import AeIsVerifiedbyTpp
from .ae_trading_name import AeTradingName


class AeCreditorIndicators(UniversalBaseModel):
    """
    Creditor Indicators
    """

    account_type: typing_extensions.Annotated[
        typing.Optional[AeAccountTypeCode], FieldMetadata(alias="AccountType"), pydantic.Field(alias="AccountType")
    ] = None
    is_creditor_pre_populated: typing_extensions.Annotated[
        typing.Optional[AeIsCreditorPrePopulated],
        FieldMetadata(alias="IsCreditorPrePopulated"),
        pydantic.Field(alias="IsCreditorPrePopulated"),
    ] = None
    trading_name: typing_extensions.Annotated[
        typing.Optional[AeTradingName], FieldMetadata(alias="TradingName"), pydantic.Field(alias="TradingName")
    ] = None
    is_verified_by_tpp: typing_extensions.Annotated[
        typing.Optional[AeIsVerifiedbyTpp],
        FieldMetadata(alias="IsVerifiedByTPP"),
        pydantic.Field(alias="IsVerifiedByTPP"),
    ] = None
    additional_account_holder_identifiers: typing_extensions.Annotated[
        typing.Optional[AeAdditionalAccountHolderIdentifiers],
        FieldMetadata(alias="AdditionalAccountHolderIdentifiers"),
        pydantic.Field(alias="AdditionalAccountHolderIdentifiers"),
    ] = None
    merchant_details: typing_extensions.Annotated[
        typing.Optional[AeCreditorIndicatorsMerchantDetails],
        FieldMetadata(alias="MerchantDetails"),
        pydantic.Field(
            alias="MerchantDetails",
            description="Details of the Merchant involved in the transaction.\nMerchant Details are specified only for those merchant categories that are generally expected to originate retail financial transactions",
        ),
    ] = None
    """
    Details of the Merchant involved in the transaction.
    Merchant Details are specified only for those merchant categories that are generally expected to originate retail financial transactions
    """

    is_creditor_confirmed: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="IsCreditorConfirmed"),
        pydantic.Field(
            alias="IsCreditorConfirmed",
            description="Creditor account details have been confirmed successfully using Confirmation of Payee",
        ),
    ] = None
    """
    Creditor account details have been confirmed successfully using Confirmation of Payee
    """

    supplementary_data: typing_extensions.Annotated[
        typing.Optional[AeCreditorIndicatorsSupplementaryData],
        FieldMetadata(alias="SupplementaryData"),
        pydantic.Field(
            alias="SupplementaryData",
            description="Additional information that cannot be captured in the structured fields and/or any other specific block",
        ),
    ] = None
    """
    Additional information that cannot be captured in the structured fields and/or any other specific block
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
