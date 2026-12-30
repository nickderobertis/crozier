

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .candle import Candle


class Candles(UniversalBaseModel):
    candles: typing.Optional[typing.List[Candle]] = None
    more_candles: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="moreCandles"), pydantic.Field(alias="moreCandles")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
