

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .flat_price import FlatPrice


class RateCard_FlatFee(UniversalBaseModel):
    type: typing.Literal["flat_fee"] = "flat_fee"
    key: str
    price: typing.Optional[FlatPrice] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class RateCard_Usage(UniversalBaseModel):
    type: typing.Literal["usage"] = "usage"
    key: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


RateCard = typing_extensions.Annotated[
    typing.Union[RateCard_FlatFee, RateCard_Usage], pydantic.Field(discriminator="type")
]
