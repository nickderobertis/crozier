

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .payment_relationships_payer_links import PaymentRelationshipsPayerLinks


class PaymentRelationshipsPayer(UniversalBaseModel):
    """
    Payer
    """

    links: typing.Optional[PaymentRelationshipsPayerLinks] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
