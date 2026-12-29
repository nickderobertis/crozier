

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_transaction_indicators_channel import AeTransactionIndicatorsChannel
from .ae_transaction_indicators_channel_type import AeTransactionIndicatorsChannelType
from .ae_transaction_indicators_merchant_risk import AeTransactionIndicatorsMerchantRisk
from .ae_transaction_indicators_payment_process import AeTransactionIndicatorsPaymentProcess
from .ae_transaction_indicators_sub_channel_type import AeTransactionIndicatorsSubChannelType
from .ae_transaction_indicators_supplementary_data import AeTransactionIndicatorsSupplementaryData


class AeTransactionIndicators(UniversalBaseModel):
    """
    Transaction Indicators
    """

    is_customer_present: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="IsCustomerPresent"),
        pydantic.Field(
            alias="IsCustomerPresent",
            description="This field differentiates between automatic and manual payment initiation.",
        ),
    ] = None
    """
    This field differentiates between automatic and manual payment initiation.
    """

    is_contract_present: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="IsContractPresent"),
        pydantic.Field(
            alias="IsContractPresent",
            description="Indicates if the Creditor has a contractual relationship with the TPP.",
        ),
    ] = None
    """
    Indicates if the Creditor has a contractual relationship with the TPP.
    """

    channel: typing_extensions.Annotated[
        typing.Optional[AeTransactionIndicatorsChannel],
        FieldMetadata(alias="Channel"),
        pydantic.Field(alias="Channel", description="Where the payment has been initiated from."),
    ] = None
    """
    Where the payment has been initiated from.
    """

    channel_type: typing_extensions.Annotated[
        typing.Optional[AeTransactionIndicatorsChannelType],
        FieldMetadata(alias="ChannelType"),
        pydantic.Field(alias="ChannelType", description="The channel through which the transaction is being conducted"),
    ] = None
    """
    The channel through which the transaction is being conducted
    """

    sub_channel_type: typing_extensions.Annotated[
        typing.Optional[AeTransactionIndicatorsSubChannelType],
        FieldMetadata(alias="SubChannelType"),
        pydantic.Field(alias="SubChannelType", description="More specific classification of the transaction channel"),
    ] = None
    """
    More specific classification of the transaction channel
    """

    payment_process: typing_extensions.Annotated[
        typing.Optional[AeTransactionIndicatorsPaymentProcess],
        FieldMetadata(alias="PaymentProcess"),
        pydantic.Field(
            alias="PaymentProcess", description="Metrics related to the payment process duration and attempts"
        ),
    ] = None
    """
    Metrics related to the payment process duration and attempts
    """

    merchant_risk: typing_extensions.Annotated[
        typing.Optional[AeTransactionIndicatorsMerchantRisk],
        FieldMetadata(alias="MerchantRisk"),
        pydantic.Field(alias="MerchantRisk", description="Risk indicator details provided by the merchant"),
    ] = None
    """
    Risk indicator details provided by the merchant
    """

    supplementary_data: typing_extensions.Annotated[
        typing.Optional[AeTransactionIndicatorsSupplementaryData],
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
