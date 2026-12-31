

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .link_description import LinkDescription
from .merchant_payable_breakdown import MerchantPayableBreakdown
from .money import Money
from .payee_base import PayeeBase


class RefundAllOf2(UniversalBaseModel):
    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The PayPal-generated ID for the refund.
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

    acquirer_reference_number: typing.Optional[str] = pydantic.Field(default=None)
    """
    Reference ID issued for the card transaction. This ID can be used to track the transaction across processors, card brands and issuing banks.
    """

    note_to_payer: typing.Optional[str] = pydantic.Field(default=None)
    """
    The reason for the refund. Appears in both the payer's transaction history and the emails that the payer receives.
    """

    seller_payable_breakdown: typing.Optional[MerchantPayableBreakdown] = None
    payer: typing.Optional[PayeeBase] = None
    links: typing.Optional[typing.List[LinkDescription]] = pydantic.Field(default=None)
    """
    An array of related [HATEOAS links](/docs/api/reference/api-responses/#hateoas-links).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
