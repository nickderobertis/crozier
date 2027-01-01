

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .publication_currency import PublicationCurrency
from .publication_settlement import PublicationSettlement


class PublicationRevisionPrice(UniversalBaseModel):
    settlement_method: PublicationSettlement
    currency: PublicationCurrency
    base_amount_minor: int = pydantic.Field()
    """
    Satoshis for `sat`; US cents for `usd`.
    """

    success_amount_minor: int = pydantic.Field()
    """
    Satoshis for `sat`; US cents for `usd`.
    """

    offer_settlement_method: str = pydantic.Field()
    """
    Exact method bound into the linked signed offer.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
