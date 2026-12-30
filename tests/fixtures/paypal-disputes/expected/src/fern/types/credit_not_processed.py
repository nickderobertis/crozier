

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .agreed_refund_details import AgreedRefundDetails
from .cancellation_details import CancellationDetails
from .credit_not_processed_issue_type import CreditNotProcessedIssueType
from .money import Money
from .product_details import ProductDetails
from .service_details import ServiceDetails


class CreditNotProcessed(UniversalBaseModel):
    """
    The credit not processed details.
    """

    issue_type: typing.Optional[CreditNotProcessedIssueType] = pydantic.Field(default=None)
    """
    The issue type.
    """

    expected_refund: typing.Optional[Money] = None
    cancellation_details: typing.Optional[CancellationDetails] = None
    product_details: typing.Optional[ProductDetails] = None
    service_details: typing.Optional[ServiceDetails] = None
    agreed_refund_details: typing.Optional[AgreedRefundDetails] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
