

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .payment_relationships_order_links import PaymentRelationshipsOrderLinks


class PaymentRelationshipsOrder(UniversalBaseModel):
    """
    paid Order
    """

    links: typing.Optional[PaymentRelationshipsOrderLinks] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
