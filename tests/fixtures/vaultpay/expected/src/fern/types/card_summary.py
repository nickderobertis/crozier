

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .card_summary_brand import CardSummaryBrand


class CardSummary(UniversalBaseModel):
    """
    Masked card details (safe to store and display)
    """

    brand: typing.Optional[CardSummaryBrand] = None
    last4: typing.Optional[str] = None
    exp_month: typing.Optional[int] = None
    exp_year: typing.Optional[int] = None
    fingerprint: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique identifier for this card number
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
