

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_transaction_indicators_merchant_risk_address_match_level import (
    AeTransactionIndicatorsMerchantRiskAddressMatchLevel,
)
from .ae_transaction_indicators_merchant_risk_delivery_timeframe import (
    AeTransactionIndicatorsMerchantRiskDeliveryTimeframe,
)
from .ae_transaction_indicators_merchant_risk_pre_order_purchase_indicator import (
    AeTransactionIndicatorsMerchantRiskPreOrderPurchaseIndicator,
)
from .ae_transaction_indicators_merchant_risk_reorder_items_indicator import (
    AeTransactionIndicatorsMerchantRiskReorderItemsIndicator,
)


class AeTransactionIndicatorsMerchantRisk(UniversalBaseModel):
    """
    Risk indicator details provided by the merchant
    """

    delivery_timeframe: typing_extensions.Annotated[
        typing.Optional[AeTransactionIndicatorsMerchantRiskDeliveryTimeframe],
        FieldMetadata(alias="DeliveryTimeframe"),
        pydantic.Field(alias="DeliveryTimeframe", description="Timeframe for the delivery of purchased items"),
    ] = None
    """
    Timeframe for the delivery of purchased items
    """

    reorder_items_indicator: typing_extensions.Annotated[
        typing.Optional[AeTransactionIndicatorsMerchantRiskReorderItemsIndicator],
        FieldMetadata(alias="ReorderItemsIndicator"),
        pydantic.Field(alias="ReorderItemsIndicator", description="Indicates if the transaction is a reorder"),
    ] = None
    """
    Indicates if the transaction is a reorder
    """

    pre_order_purchase_indicator: typing_extensions.Annotated[
        typing.Optional[AeTransactionIndicatorsMerchantRiskPreOrderPurchaseIndicator],
        FieldMetadata(alias="PreOrderPurchaseIndicator"),
        pydantic.Field(alias="PreOrderPurchaseIndicator", description="Indicates if this is a pre-ordered item"),
    ] = None
    """
    Indicates if this is a pre-ordered item
    """

    is_gift_card_purchase: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="IsGiftCardPurchase"),
        pydantic.Field(alias="IsGiftCardPurchase", description="Indicates if the transaction includes a gift card"),
    ] = None
    """
    Indicates if the transaction includes a gift card
    """

    is_delivery_address_matches_billing: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="IsDeliveryAddressMatchesBilling"),
        pydantic.Field(
            alias="IsDeliveryAddressMatchesBilling", description="Indicates if delivery address matches billing address"
        ),
    ] = None
    """
    Indicates if delivery address matches billing address
    """

    address_match_level: typing_extensions.Annotated[
        typing.Optional[AeTransactionIndicatorsMerchantRiskAddressMatchLevel],
        FieldMetadata(alias="AddressMatchLevel"),
        pydantic.Field(alias="AddressMatchLevel", description="Level of match between delivery and billing addresses"),
    ] = None
    """
    Level of match between delivery and billing addresses
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
