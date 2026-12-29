

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .date_time import DateTime
from .dispute_source import DisputeSource
from .extensions_billing_dispute_properties import ExtensionsBillingDisputeProperties
from .extensions_merchandize_dispute_properties import ExtensionsMerchandizeDisputeProperties
from .merchant_contacted_mode import MerchantContactedMode
from .merchant_contacted_outcome import MerchantContactedOutcome


class Extensions(UniversalBaseModel):
    """
    The extended properties for the dispute. Includes additional information for a dispute category, such as billing disputes, the original transaction ID, and the correct amount.
    """

    merchant_contacted: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Indicates that the merchant was contacted.
    """

    merchant_contacted_outcome: typing.Optional[MerchantContactedOutcome] = None
    merchant_contacted_time: typing.Optional[DateTime] = pydantic.Field(default=None)
    """
    The date and time when merchant was contacted.
    """

    merchant_contacted_mode: typing.Optional[MerchantContactedMode] = pydantic.Field(default=None)
    """
    The method used to contact the merchant.
    """

    buyer_contacted_time: typing.Optional[DateTime] = pydantic.Field(default=None)
    """
    The date and time when the buyer contacted the partner to file a dispute, in [Internet date and time format](https://tools.ietf.org/html/rfc3339#section-5.6). For example, *`yyyy`*-*`MM`*-*`dd`*`T`*`HH`*:*`mm`*:*`ss`*.*`SSS`*`Z`.
    """

    buyer_contacted_channel: typing.Optional[str] = pydantic.Field(default=None)
    """
    The channel through which the buyer contacted the partner to file a dispute. Partners that allow buyers to create dispute from multiple channels can use this field to help identify which channel was used for each individual dispute.
    """

    billing_dispute_properties: typing.Optional[ExtensionsBillingDisputeProperties] = pydantic.Field(default=None)
    """
    The billing issue details.
    """

    merchandize_dispute_properties: typing.Optional[ExtensionsMerchandizeDisputeProperties] = pydantic.Field(
        default=None
    )
    """
    The customer-provided merchandise issue details for the dispute.
    """

    reported_source: typing.Optional[DisputeSource] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
