

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .quantitative_value import QuantitativeValue


class RelativeLocation(UniversalBaseModel):
    city: typing.Optional[str] = None
    state: typing.Optional[str] = None
    distance: typing.Optional[QuantitativeValue] = None
    bearing: typing.Optional[QuantitativeValue] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
