

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .address_portable import AddressPortable
from .cancellation_details import CancellationDetails
from .extensions_merchandize_dispute_properties_issue_type import ExtensionsMerchandizeDisputePropertiesIssueType
from .product_details import ProductDetails
from .service_details import ServiceDetails


class ExtensionsMerchandizeDisputeProperties(UniversalBaseModel):
    """
    The customer-provided merchandise issue details for the dispute.
    """

    issue_type: typing.Optional[ExtensionsMerchandizeDisputePropertiesIssueType] = pydantic.Field(default=None)
    """
    The issue type.
    """

    product_details: typing.Optional[ProductDetails] = None
    service_details: typing.Optional[ServiceDetails] = None
    cancellation_details: typing.Optional[CancellationDetails] = None
    return_shipping_address: typing.Optional[AddressPortable] = pydantic.Field(default=None)
    """
    The return address for the item. Required when the customer must return an item to the merchant for the <a href="/docs/integration/direct/customer-disputes/integration-guide/#merchandise_or_service_not_as_described"><code>MERCHANDISE_OR_SERVICE_NOT_AS_DESCRIBED</code></a> dispute reason.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
