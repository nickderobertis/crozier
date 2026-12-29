

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_creditor_indicators import AeCreditorIndicators
from .ae_debtor_indicators import AeDebtorIndicators
from .ae_risk_destination_delivery_address import AeRiskDestinationDeliveryAddress
from .ae_transaction_indicators import AeTransactionIndicators


class AeRisk(UniversalBaseModel):
    """
    The Risk section is sent by the TPP to the LFI. It is used to specify additional details for risk/fraud scoring regarding Payments.
    """

    debtor_indicators: typing_extensions.Annotated[
        typing.Optional[AeDebtorIndicators],
        FieldMetadata(alias="DebtorIndicators"),
        pydantic.Field(alias="DebtorIndicators"),
    ] = None
    destination_delivery_address: typing_extensions.Annotated[
        typing.Optional[AeRiskDestinationDeliveryAddress],
        FieldMetadata(alias="DestinationDeliveryAddress"),
        pydantic.Field(alias="DestinationDeliveryAddress", description="Destination Delivery Address"),
    ] = None
    """
    Destination Delivery Address
    """

    transaction_indicators: typing_extensions.Annotated[
        typing.Optional[AeTransactionIndicators],
        FieldMetadata(alias="TransactionIndicators"),
        pydantic.Field(alias="TransactionIndicators"),
    ] = None
    creditor_indicators: typing_extensions.Annotated[
        typing.Optional[AeCreditorIndicators],
        FieldMetadata(alias="CreditorIndicators"),
        pydantic.Field(alias="CreditorIndicators"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
