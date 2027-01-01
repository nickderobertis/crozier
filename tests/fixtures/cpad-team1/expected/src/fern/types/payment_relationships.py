

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .payment_relationships_order import PaymentRelationshipsOrder
from .payment_relationships_payer import PaymentRelationshipsPayer


class PaymentRelationships(UniversalBaseModel):
    """
    Related resources to this payment resource
    """

    payer: PaymentRelationshipsPayer = pydantic.Field()
    """
    Payer
    """

    order: PaymentRelationshipsOrder = pydantic.Field()
    """
    paid Order
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
