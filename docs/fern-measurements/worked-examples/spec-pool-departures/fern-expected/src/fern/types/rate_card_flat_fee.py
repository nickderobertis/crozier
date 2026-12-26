

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .flat_price import FlatPrice


class RateCardFlatFee(UniversalBaseModel):
    key: str
    price: typing.Optional[FlatPrice] = pydantic.Field(default=None)
    """
    The price; null when free.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
