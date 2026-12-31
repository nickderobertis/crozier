

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .disbursement_mode import DisbursementMode
from .link_description import LinkDescription
from .money import Money
from .network_transaction_reference import NetworkTransactionReference
from .processor_response import ProcessorResponse
from .seller_protection import SellerProtection
from .seller_receivable_breakdown import SellerReceivableBreakdown


class CaptureAllOf2(UniversalBaseModel):
    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The PayPal-generated ID for the captured payment.
    """

    amount: typing.Optional[Money] = None
    invoice_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The API caller-provided external invoice number for this order. Appears in both the payer's transaction history and the emails that the payer receives.
    """

    custom_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The API caller-provided external ID. Used to reconcile API caller-initiated transactions with PayPal transactions. Appears in transaction and settlement reports.
    """

    network_transaction_reference: typing.Optional[NetworkTransactionReference] = None
    seller_protection: typing.Optional[SellerProtection] = None
    final_capture: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Indicates whether you can make additional captures against the authorized payment. Set to `true` if you do not intend to capture additional payments against the authorization. Set to `false` if you intend to capture additional payments against the authorization.
    """

    seller_receivable_breakdown: typing.Optional[SellerReceivableBreakdown] = None
    disbursement_mode: typing.Optional[DisbursementMode] = None
    links: typing.Optional[typing.List[LinkDescription]] = pydantic.Field(default=None)
    """
    An array of related [HATEOAS links](/docs/api/reference/api-responses/#hateoas-links).
    """

    processor_response: typing.Optional[ProcessorResponse] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
