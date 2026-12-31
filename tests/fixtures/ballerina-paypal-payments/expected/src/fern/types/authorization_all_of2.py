

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .date_time import DateTime
from .link_description import LinkDescription
from .money import Money
from .network_transaction_reference import NetworkTransactionReference
from .seller_protection import SellerProtection


class AuthorizationAllOf2(UniversalBaseModel):
    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The PayPal-generated ID for the authorized payment.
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
    expiration_time: typing.Optional[DateTime] = None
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
